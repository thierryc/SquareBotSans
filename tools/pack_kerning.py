"""Lossless kerning packing for the Square Bot Sans native exports.
The IFT layout set keeps frequent variation rows adjacent for Brotli.
"""

from pathlib import Path
from collections import defaultdict
from itertools import groupby
import copy, collections, io, json, re
import uharfbuzz as hb
from fontTools.varLib import varStore  # registers remap_device_varidxes
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables as ot
from fontTools.otlLib import builder


def idval(v):
    d = getattr(v, "XAdvDevice", None)
    return (v.XAdvance, d.StartSize if d else -1, d.EndSize if d else -1)


ZERO = (0, -1, -1)


def expand(f, li):
    """Build the full nonzero matrix, retaining each original variation index."""
    lookup = f["GPOS"].table.LookupList.Lookup[li]
    assert lookup.LookupFlag == 8
    sparse = {}
    groups = {}
    values = {}
    families = {}
    for sts in lookup.SubTable:
        st = sts.ExtSubTable if lookup.LookupType == 9 else sts
        assert st.ValueFormat1 in (4, 68) and st.ValueFormat2 == 0
        if st.Format == 1:
            for l, pairs in zip(st.Coverage.glyphs, st.PairSet):
                assert l not in groups
                for pair in pairs.PairValueRecord:
                    r = pair.SecondGlyph
                    assert (l, r) not in sparse
                    key = idval(pair.Value1)
                    sparse[l, r] = key
                    values[key] = pair.Value1
        else:
            assert st.Format == 2
            idx = collections.defaultdict(list)
            for name in f.getGlyphOrder():
                idx[st.ClassDef2.classDefs.get(name, 0)].append(name)
            rows = {}
            for cl, rec in enumerate(st.Class1Record):
                row = {}
                for c, v in enumerate(rec.Class2Record):
                    key = idval(v.Value1)
                    values[key] = v.Value1
                    if key != ZERO:
                        for r in idx[c]:
                            row[r] = key
                rows[cl] = row
            for l in st.Coverage.glyphs:
                assert l not in groups
                cls = st.ClassDef1.classDefs.get(l, 0)
                groups[l] = rows[cls]
                families[l] = cls
    matrix = {l: dict(row) for l, row in groups.items()}
    for (l, r), v in sparse.items():
        row = matrix.setdefault(l, {})
        if v == ZERO:
            row.pop(r, None)
        else:
            row[r] = v
    matrix = {l: row for l, row in matrix.items() if row}
    return matrix, groups, families, values, sparse


def value_format(values):
    return 68 if any(hasattr(v, "XAdvDevice") for v in values.values()) else 4


def table(rows, values, gm):
    # Each left equivalence class gets the exact same row of adjustments.
    byrow = collections.defaultdict(list)
    for l in sorted(rows, key=gm.get):
        if rows[l]:
            byrow[tuple(sorted(rows[l].items()))].append(l)
    rights = sorted(
        set().union(*(rows[g[0]].keys() for g in byrow.values())), key=gm.get
    )
    classes = collections.defaultdict(list)
    for r in rights:
        classes[tuple(rows[g[0]].get(r, ZERO) for g in byrow.values())].append(r)
    pairs = {}
    for vec, rnames in classes.items():
        for v, lnames in zip(vec, byrow.values()):
            if v != ZERO:
                pairs[tuple(lnames), tuple(rnames)] = (values[v], None)
    return builder.buildPairPosClassesSubtable(pairs, gm, value_format(values), 0)


def wrap(st):
    x = ot.ExtensionPos()
    x.Format = 1
    x.ExtensionLookupType = 2
    x.ExtSubTable = st
    return x


def split(f, li, threshold, chunk, minor, pack):
    lookup = f["GPOS"].table.LookupList.Lookup[li]
    gm = f.getReverseGlyphMap()
    matrix, groups, families, values, explicit = expand(f, li)
    exceptions = collections.defaultdict(dict)
    for (l, r), v in explicit.items():
        if v != groups.get(l, {}).get(r, ZERO):
            exceptions[l][r] = v
    bulk = collections.defaultdict(list)
    for l, row in matrix.items():
        if exceptions.get(l):
            bulk[tuple(sorted(row.items()))].append(l)
    # Isolate dense or repeated left rows in disjoint class subtables.
    moved = set()
    for row, left in bulk.items():
        hits = sum(len(exceptions[g]) for g in left)
        if hits >= threshold and (len(left) > 1 or hits >= minor):
            moved.update(left)
    remainder = {l: row for l, row in groups.items() if l not in moved}
    buckets = collections.defaultdict(list)
    for l in sorted(moved, key=gm.get):
        buckets[tuple(sorted(matrix[l].items()))].append(l)
    clusters = []
    if pack == "freq":
        order = sorted(buckets, key=lambda x: -len(x))
    else:
        order = list(buckets)
    for i in range(0, len(order), chunk):
        clusters.append(
            {l: matrix[l] for row in order[i : i + chunk] for l in buckets[row]}
        )
    # Retain sparse exceptions ahead of the class rule they override.
    subs = []
    pool = {}
    for l in sorted(exceptions, key=gm.get):
        if l in moved:
            continue
        if len(pool) + len(exceptions[l]) > 4800:
            subs.append(
                builder.buildPairPosGlyphsSubtable(pool, gm, value_format(values), 0)
            )
            pool = {}
        for r, v in exceptions[l].items():
            pool[l, r] = (values[v], None)
    if pool:
        subs.append(
            builder.buildPairPosGlyphsSubtable(pool, gm, value_format(values), 0)
        )
    if remainder:
        subs.append(table(remainder, values, gm))
    for rows in clusters:
        subs.append(table(rows, values, gm))
    lookup.LookupType = 9
    lookup.SubTable = [wrap(x) for x in subs]
    lookup.SubTableCount = len(subs)
    return (
        len(moved),
        sum(len(v) for g, v in exceptions.items() if g not in moved),
        len(clusters),
    )


def segment(f, li, style, keep):
    gm = f.getReverseGlyphMap()

    lookup = f["GPOS"].table.LookupList.Lookup[li]
    sparse = collections.defaultdict(dict)
    rest = []
    for x in lookup.SubTable:
        sub = x.ExtSubTable
        if sub.Format == 1:
            for l, ps in zip(sub.Coverage.glyphs, sub.PairSet):
                for pair in ps.PairValueRecord:
                    r = pair.SecondGlyph
                    sparse[l, r] = pair.Value1
        else:
            if "R" in style:
                rows, groups, families, values, explicit = expand(f, li)
                pieces = [
                    {
                        l: groups[l]
                        for l in sub.Coverage.glyphs
                        if (l in keep) == retained
                    }
                    for retained in [True, False]
                ]
                for part in pieces:
                    if part:
                        rest.append(wrap(table(part, values, gm)))
            else:
                rest.append(x)

    def group(key):
        l, r = key
        if "F" in style:
            return int(l not in keep) * 2 + int(r not in keep)
        return int(l not in keep or r not in keep)

    subs = []
    for typ, entries in groupby(
        sorted(sparse, key=lambda pair: (group(pair), gm[pair[0]], gm[pair[1]])), group
    ):
        pairset = {}
        for l, items in groupby(entries, lambda key: key[0]):
            items = list(items)
            if len(pairset) + len(items) > 4800:
                subs.append(
                    wrap(builder.buildPairPosGlyphsSubtable(pairset, gm, 68, 0))
                )
                pairset = {}
            for key in items:
                pairset[key] = (sparse[key], None)
        if pairset:
            subs.append(wrap(builder.buildPairPosGlyphsSubtable(pairset, gm, 68, 0)))
    lookup.SubTable = subs + rest
    lookup.SubTableCount = len(lookup.SubTable)


def sparsewrap(f, lookup, pairs):
    gm = f.getReverseGlyphMap()
    rec = {(l, r): (v, None) for (l, r), v in pairs.items()}
    if rec:
        lookup.append(wrap(builder.buildPairPosGlyphsSubtable(rec, gm, 68, 0)))


def project(f, li, keep, minrows, sep):
    # A column needed only in the extended layout can be moved to a separate
    # lookup. Move its explicit overrides as well to avoid additive adjustments.
    gm = f.getReverseGlyphMap()
    layout = f["GPOS"].table
    lk = layout.LookupList.Lookup[li]
    matrix, groups, _, values, explicit = expand(f, li)
    primary = []
    residual = []
    moved = {}
    held = set()
    for sub in lk.SubTable:
        s = sub.ExtSubTable
        if s.Format == 1:
            continue
        lg = set(s.Coverage.glyphs)

        def lc(l):
            return s.ClassDef1.classDefs.get(l, 0)

        def rc(r):
            return s.ClassDef2.classDefs.get(r, 0)

        represented = {lc(l) for l in lg & keep}
        right = {rc(r) for r in keep}
        if len(represented) < minrows:
            primary.append(sub)
            continue
        if sep:
            main = {l for l in lg if lc(l) in represented}
        else:
            main = lg
        remain = lg - main
        a = {l: {r: v for r, v in groups[l].items() if rc(r) in right} for l in main}
        b = {
            l: {r: v for r, v in groups[l].items() if rc(r) not in right} for l in main
        }
        for l, r in explicit:
            if l in main and rc(r) not in right:
                moved[l, r] = values[explicit[l, r]]
                held.add((l, r))
        if any(a.values()):
            primary.append(wrap(table(a, values, gm)))
        if any(b.values()):
            residual.append(wrap(table(b, values, gm)))
        if remain:
            primary.append(wrap(table({l: groups[l] for l in remain}, values, gm)))
    first = []
    for sub in lk.SubTable:
        s = sub.ExtSubTable
        if s.Format == 1:
            prs = {
                (l, rec.SecondGlyph): rec.Value1
                for l, ps in zip(s.Coverage.glyphs, s.PairSet)
                for rec in ps.PairValueRecord
                if (l, rec.SecondGlyph) not in held
            }
            sparsewrap(f, first, prs)
    lk.SubTable = first + primary
    lk.SubTableCount = len(lk.SubTable)
    if not residual and not moved:
        return
    extra = copy.copy(lk)
    second = []
    sparsewrap(f, second, moved)
    extra.SubTable = second + residual
    extra.SubTableCount = len(extra.SubTable)
    idx = len(layout.LookupList.Lookup)
    layout.LookupList.Lookup.append(extra)
    layout.LookupList.LookupCount += 1
    for fr in layout.FeatureList.FeatureRecord:
        if li not in fr.Feature.LookupListIndex:
            continue
        assert fr.FeatureTag == "kern"
        fr.Feature.LookupListIndex.append(idx)
        fr.Feature.LookupCount += 1


def net(f):
    indices = next(
        x.Feature.LookupListIndex
        for x in f["GPOS"].table.FeatureList.FeatureRecord
        if x.FeatureTag == "kern"
    )
    seen = {}
    for li in indices:
        m = expand(f, li)[0]
        for l, row in m.items():
            for r, v in row.items():
                assert (l, r) not in seen
                seen[l, r] = v
    return seen


def signatures(font):
    store = font["GDEF"].table.VarStore
    regions = [
        tuple((a.StartCoord, a.PeakCoord, a.EndCoord) for a in r.VarRegionAxis)
        for r in store.VarRegionList.Region
    ]
    return {
        i << 16
        | j: tuple((regions[k], v) for k, v in zip(row.VarRegionIndex, vec) if v)
        for i, row in enumerate(store.VarData)
        for j, vec in enumerate(row.Item)
    }


def repack(font, seed):
    store = font["GDEF"].table.VarStore
    sig = signatures(font)
    # Keep all nonzero deltas in their original evaluation order.
    primary = {tuple(sorted(s)) for s in signatures(seed).values()}
    assert primary <= {tuple(sorted(s)) for s in sig.values()}
    remap = {}
    rows = []
    for base in (True, False):
        pools = defaultdict(list)
        for i, old in enumerate(store.VarData):
            mask = tuple(old.VarRegionIndex)
            wide = mask[: old.NumShorts]
            # More zeros can be cheaper than many separate masks in Brotli.
            # Never reorder nonzero regions or alter wide values.
            if not wide and len(mask) >= 4 and tuple(sorted(mask)) == mask:
                mask = tuple(range(len(store.VarRegionList.Region)))
            for j, vec in enumerate(old.Item):
                key = i << 16 | j
                if (tuple(sorted(sig[key])) in primary) != base:
                    continue
                values = dict(zip(old.VarRegionIndex, vec))
                pools[mask, wide].append((key, [values.get(k, 0) for k in mask]))
        for (mask, wide), pairs in pools.items():
            pairs.sort(key=lambda p: p[1])
            row = copy.copy(store.VarData[pairs[0][0] >> 16])
            row.VarRegionIndex = list(mask)
            row.VarRegionCount = len(mask)
            row.Item = [v for key, v in pairs]
            row.ItemCount = len(pairs)
            for j, (key, v) in enumerate(pairs):
                remap[key] = len(rows) << 16 | j
            rows.append(row)
    store.VarData = rows
    store.VarDataCount = len(rows)
    for tag in ("GDEF", "GPOS"):
        font[tag].table.remap_device_varidxes(remap)
    return remap


def pack(path, *, incremental=False):
    """Pack a native variable or static export and check every effective pair."""
    f = TTFont(path, recalcTimestamp=False)
    prior = net(f)
    if incremental:
        raw = Path(__file__).with_name("ift-plan.txtpb").read_text()
        cps = json.loads(
            re.search(r"^initial_codepoints .+?values: (\[.*?\])", raw, re.M)[1]
        )
        inp = hb.SubsetInput()
        inp.unicode_set.update(cps)
        inp.layout_feature_tag_set.clear()
        inp.layout_feature_tag_set.invert()
        face = hb.Face(path.read_bytes())
        keep = {
            f.getGlyphName(i) for i in hb.SubsetPlan(face, inp).old_to_new_glyph_mapping
        }

    for li in (0, 1):
        split(f, li, 65, 5, 110, "freq")
        if incremental:
            segment(f, li, "F", keep)
    if incremental:
        for li in (0, 1):
            project(f, li, keep, 1, 0)
    if prior != net(f):
        raise ValueError("Kerning differs before serialization")
    if incremental:
        intermediate = io.BytesIO()
        f.save(intermediate, reorderTables=False)
        seed = TTFont(
            io.BytesIO(hb.subset(hb.Face(intermediate.getvalue()), inp).blob.data)
        )
        remap = repack(f, seed)
    result = io.BytesIO()
    f.save(result, reorderTables=False)
    check = TTFont(io.BytesIO(result.getvalue()))
    if incremental:
        origin = signatures(TTFont(path))
        revised = signatures(check)
        if any(revised[remap[k]] != v for k, v in origin.items()):
            raise ValueError("Variation data changed")
        inverse = {j: i for i, j in remap.items()}
        for tag in ("GPOS", "GDEF"):
            check[tag].table.remap_device_varidxes(inverse)
    if net(check) != prior:
        raise ValueError("Kerning differs after serialization")
    if incremental or len(result.getvalue()) < path.stat().st_size:
        path.write_bytes(result.getvalue())
