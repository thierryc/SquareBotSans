"""Validate the complete Square Bot Sans binary set and small-cap IJ."""
from io import BytesIO
from pathlib import Path
import subprocess
from shutil import which
from tempfile import TemporaryDirectory

import uharfbuzz as hb
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from build_distribution_fonts import ROOT, VERSION, FAMILY, GF_FAMILY


def shape(face, string, features):
    buf = hb.Buffer()
    buf.add_str(string)
    buf.guess_segment_properties()
    hb.shape(face, buf, features)
    gids = [g.codepoint for g in buf.glyph_infos]
    assert 0 not in gids, string
    return gids, sum(p.x_advance for p in buf.glyph_positions)


# Inputs that lacked small-cap substitutions in 2.010.
SMALL_CAPS = {
    "smcp": "æďđðęħĸľŀłŉŋŏøœþßŧťģấầẩẫắằẳẵếềểễốồổỗﬁﬂμπƒℓµ",
    "c2sc": "ÆĎĐÐĘĦİĽĿŁŊŎØŒÞẞŦŤĢĶĻŅŖŢȘȚẠẢẤẦẨẪẬẮẰẲẴẶẸẺẼẾỀỂỄỆỈỊỌỎỐỒỔỖỘỚỜỞỠỢỤỦỨỪỬỮỰỴỶỸ",
}


def check_small_caps(face):
    for tag, characters in SMALL_CAPS.items():
        for char in characters:
            plain = shape(face, char, {tag: False})[0]
            small = shape(face, char, {tag: True})[0]
            assert plain != small, (tag, char)
    assert shape(face, "ß", {"smcp": True}) == shape(face, "ẞ", {"c2sc": True})


def check_ij(font, face, location):
    gs = font.getGlyphSet(location=location)
    face.set_variations(location)
    actual = DecomposingRecordingPen(gs)
    expected = DecomposingRecordingPen(gs)
    gs["ij.sc"].draw(actual)
    gs["i.sc"].draw(expected)
    gs["j.sc"].draw(TransformPen(expected, (1, 0, 0, 1, face.get_glyph_h_advance(font.getGlyphID("i.sc")), 0)))
    assert len(actual.value) == len(expected.value), location
    for (op, points), (ref_op, ref_points) in zip(actual.value, expected.value):
        assert op == ref_op and len(points) == len(ref_points)
        for p, ref in zip(points, ref_points):
            assert p == ref or max(abs(a - b) for a, b in zip(p, ref)) <= 1.1, (p, ref, location)
    for code, letters, feature in [("ĳ", "ij", "smcp"), ("Ĳ", "IJ", "c2sc")]:
        opts = {feature: True, "kern": False}
        gids, width = shape(face, code, opts)
        assert gids == [font.getGlyphID("ij.sc")]
        assert abs(width - shape(face, letters, opts)[1]) <= 1, location


def validate(path, output, *, googlefonts=False):
    gf = googlefonts or path.parent.name == "googlefonts"
    assert path.stat().st_size
    sanitizer = which("ots-sanitize")
    if sanitizer is None:
        from ots import OTS_SANITIZE
        sanitizer = OTS_SANITIZE
    subprocess.run([sanitizer, str(path), str(output)], check=True, stdout=subprocess.PIPE)
    font = TTFont(path)
    names = font["name"]
    assert names.getDebugName(5).startswith("Version " + VERSION)
    assert abs(font["head"].fontRevision - float(VERSION)) < 0.0001
    assert names.getDebugName(6) and len(font.getGlyphOrder()) == 989
    assert font.getGlyphOrder()[0] == ".notdef"
    if "VF-Regular" not in path.name:
        expected = GF_FAMILY if gf else FAMILY
        assert names.getDebugName(1).startswith(expected)
    arrow = DecomposingRecordingPen(font.getGlyphSet())
    font.getGlyphSet()[font.getBestCmap()[0x2195]].draw(arrow)
    assert len(arrow.value) >= 10
    data = BytesIO()
    font.flavor = None
    font.save(data)
    face = hb.Font(hb.Face(data.getvalue()))
    shape(face, "AVATAR Țară Tiếng Việt A\u0301", {})
    for string, tag in [("->", "dlig"), ("0", "zero"), ("abc", "smcp")]:
        assert shape(face, string, {tag: False}) != shape(face, string, {tag: True}), tag
    check_small_caps(face)
    assert shape(face, "K", {"ss07": 0}) != shape(face, "K", {"ss07": 1})
    assert {0x2028, 0x2029}.issubset(font.getBestCmap())
    locations = [{}]
    if "fvar" in font:
        axes = {a.axisTag: a for a in font["fvar"].axes}
        assert set(axes) == ({"wdth", "wght"} if gf else {"wdth", "wght", "ital"})
        assert (axes["wght"].minValue, axes["wght"].maxValue) == (200, 900)
        wd = axes["wdth"]
        assert (wd.minValue, wd.maxValue) == ((75, 125) if gf else (80, 120))
        if gf:
            italic = "Italic" in path.name
            if not italic:
                # At the width midpoint the rotated n must share the u baseline.
                glyf = font["glyf"]
                cmap = font.getBestCmap()
                accented_u = [cmap[ord(c)] for c in "úŭǔûüùưűūụủứừửữựųůũ"]
                accented_u.extend(cmap[ord(c)] + ".ss01" for c in "üụự")
                base, _, base_flags = glyf["u"].getCoordinates(glyf)
                foot = {p for p, flag in zip(base, base_flags) if flag & 1 and p[1] == 0}
                assert len(foot) == 2
                for name in accented_u:
                    points, _, flags = glyf[name].getCoordinates(glyf)
                    on_curve = {pt for pt, flag in zip(points, flags) if flag & 1}
                    assert foot <= on_curve, name
            assert bool(font["OS/2"].fsSelection & 1) == italic
            instances = font["fvar"].instances
            assert len(instances) == 8
            styles = [names.getDebugName(i.subfamilyNameID) for i in instances]
            assert ("ExtraLight Italic" if italic else "ExtraLight") in styles
            assert all(len(f"{GF_FAMILY} {style}") <= 32 for style in styles)
            stat = font["STAT"].table
            tags = [a.AxisTag for a in stat.DesignAxisRecord.Axis]
            widths = {v.Value for v in stat.AxisValueArray.AxisValue if tags[v.AxisIndex] == "wdth"}
            assert widths == {75, 87.5, 100, 112.5, 125}
        elif "VF-Regular" not in path.name:
            assert len(font["fvar"].instances) == 48
            assert (axes["ital"].minValue, axes["ital"].maxValue) == (0, 1)
        for weight, width in [(200, wd.minValue), (900, wd.minValue), (200, wd.maxValue),
                              (900, wd.maxValue), (550, 107), (400, 100)]:
            for italic in ([None] if gf else [0, 1]):
                loc = {"wdth": width, "wght": weight}
                if italic is not None:
                    loc["ital"] = italic
                locations.append(loc)
    for loc in locations:
        check_ij(font, face, loc)
    return names.getDebugName(6), len(locations)


def main():
    files = sorted(p for p in (ROOT / "fonts").rglob("*") if p.suffix in {".ttf", ".otf", ".woff2"})
    assert len(files) == 102
    pairs = {}
    total = 0
    with TemporaryDirectory() as temp:
        for path in files:
            print("Checking", path.relative_to(ROOT), flush=True)
            name, count = validate(path, Path(temp) / "sanitized.font")
            if path.suffix == ".otf":
                assert path.stem == name
                pairs[path.stem] = name
            if path.parent.name == "webfonts":
                assert pairs[path.stem] == name
            total += count
    assert len(pairs) == 48
    print(f"PASS {sum(map(len, SMALL_CAPS.values()))} small-cap inputs per font")
    print(f"PASS {len(files)} fonts, {len(pairs)} static pairs, {total} IJ location checks")


if __name__ == "__main__":
    main()
