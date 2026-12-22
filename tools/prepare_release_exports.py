"""Prepare static releases from Glyphs OTFs and the matching native VF export."""
from fontTools.otlLib.builder import buildStatTable
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from build_distribution_fonts import (
    ROOT, LOCAL_SOURCE_VF, VERSION, FAMILY, _save_woff2, _set_head_version,
    _stat_axes,
)

IJ = "ij.sc"
I = "i.sc"
J = "j.sc"


def prepare_static(path, vf):
    font = TTFont(path)
    widths = font["hmtx"]
    wi, left = widths[I]
    advance = wi + widths[J][0]
    top = font["CFF "].cff.topDictIndex[0]
    # Glyphs rounds the interpolated composite and its parts independently.
    # Build the CFF outline from the final letters at their rounded advances.
    if abs(widths[IJ][0] - advance) > 1:
        raise ValueError(f"Review IJ metrics in {path}")
    chars = top.CharStrings
    old = chars[IJ]
    pen = T2CharStringPen(advance - old.private.nominalWidthX, None)
    gs = font.getGlyphSet()
    gs[I].draw(pen)
    gs[J].draw(TransformPen(pen, (1, 0, 0, 1, wi, 0)))
    chars[IJ] = pen.getCharString(old.private, old.globalSubrs)
    widths[IJ] = (advance, left)
    # Glyphs overlap removal sometimes drops the shaft or encodes a seac
    # composite. Resolve the native VF's two rotated arrows at this style.
    weight = font["OS/2"].usWeightClass
    italic = int(path.stem.endswith("Italic"))
    width = 80 if "Condensed" in path.stem else 120 if "Expanded" in path.stem else 100
    loc = dict(wght=weight, wdth=width, ital=italic)
    source = vf.getGlyphSet(location=loc)
    name = font.getBestCmap()[0x2195]
    outline = DecomposingRecordingPen(source)
    source[name].draw(outline)
    old = top.CharStrings[name]
    pen = T2CharStringPen(widths[name][0] - old.private.nominalWidthX, None)
    outline.replay(pen)
    top.CharStrings[name] = pen.getCharString(old.private, old.globalSubrs)

    # Keep complete typographic style names in 16/17. Use shorter legacy
    # family labels for the longest width/weight combinations (31 chars).
    family = font["name"].getDebugName(16).replace("SquareBot Sans", FAMILY)
    style = font["name"].getDebugName(17)
    suffix = {200: "ExLt", 300: "Light", 500: "Med", 600: "SmBd",
              800: "ExBd", 900: "Black"}.get(weight, "")
    if width == 100:
        suffix = style.split()[0] if suffix else ""
    legacy = (family + " " + suffix).strip()
    full = legacy if suffix else (family + " " + style)
    if suffix and italic:
        full += " Italic"
    for record in font["name"].names:
        value = record.toUnicode().strip()
        if record.nameID in (1, 4, 16, 18, 21):
            value = value.replace("SquareBot Sans", FAMILY)
        if record.nameID == 1:
            value = legacy
        if record.nameID == 4:
            value = full
        if record.nameID == 0:
            value = (ROOT / "OFL.txt").read_text().splitlines()[0]
        record.string = value.encode(record.getEncoding())
    for attr in ("FullName", "FamilyName"):
        if hasattr(top, attr):
            setattr(top, attr, getattr(top, attr).replace("SquareBot Sans", FAMILY))
    axes = _stat_axes(True, italic, width_values=[(width, "Normal" if width == 100 else family.split()[-1], 2)])
    axes[1]["values"] = [v for v in axes[1]["values"] if v["value"] == weight]
    buildStatTable(font, axes, macNames=False)
    _set_head_version(font)
    font.save(path)
    from pack_kerning import pack
    pack(path)
    _save_woff2(path, ROOT / "fonts/webfonts" / (path.stem + ".woff2"))


def main():
    vf = TTFont(LOCAL_SOURCE_VF)
    files = sorted((ROOT / "fonts/otf").glob("SquareBotSans*.otf"))
    if len(files) != 48:
        raise ValueError("Expected 48 static exports")
    if not all(TTFont(p)["name"].getDebugName(5).startswith("Version " + VERSION)
               for p in [LOCAL_SOURCE_VF, *files]):
        raise ValueError("Mixed export versions")
    if [c.glyphName for c in vf["glyf"][IJ].components] != [I, J]:
        raise ValueError("Export the corrected IJ from Glyphs before building.")
    for p in files:
        prepare_static(p, vf)
    print("Prepared static pairs and variable build input. Run make build next.")


if __name__ == "__main__":
    main()
