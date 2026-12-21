"""Verify the staged Google Fonts pair, its upstream map and GF Latin Core."""
import argparse
from importlib.resources import files
from pathlib import Path
from tempfile import TemporaryDirectory

import yaml
from fontTools.ttLib import TTFont
from gftools.fonts_public_pb2 import FamilyProto
from glyphsLib.glyphdata import get_glyph
from google.protobuf import text_format

from build_distribution_fonts import GF_FAMILY, GF_STAGING_DIR, ROOT
from check_release import validate


def require(ok, message):
    if not ok:
        raise ValueError(message)


def compare_tables(original, rebuilt):
    # FontTools updates the modified timestamp and checksum on serialization.
    with TTFont(original) as ref:
        require(set(ref.reader.keys()) == set(rebuilt.reader.keys()), "Table inventory changed")
        for tag in ref.reader.keys():
            a, b = ref.reader[tag], rebuilt.reader[tag]
            if tag == "head":
                a = a[:8] + a[12:28] + a[36:]
                b = b[:8] + b[12:28] + b[36:]
            require(a == b, f"{original.name} differs in {tag}")


def check_core(font):
    data = files("glyphsets").joinpath("results")
    encoded = data.joinpath("nam/GF_Latin_Core.nam").read_text().splitlines()
    codes = {int(line.split()[0], 16) for line in encoded if line.startswith("0x")}
    names = data.joinpath("txt/nice-names/GF_Latin_Core.txt").read_text().splitlines()
    unencoded = {
        get_glyph(n).production_name for n in names
        if n and not n.startswith("#") and get_glyph(n).unicode is None
    }
    cmap = font.getBestCmap()
    missing = sorted(f"U+{c:04X}" for c in codes if cmap.get(c, ".notdef") == ".notdef")
    missing.extend(sorted(unencoded.difference(font.getGlyphOrder())))
    require(codes and unencoded and not missing, f"Latin Core coverage incomplete {missing}")
    print(f"GF Latin Core passed for {len(codes)} code points and {len(unencoded)} unencoded glyphs")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", action="store_true", help="Match the checked-in release TTFs")
    args = parser.parse_args()
    directory = GF_STAGING_DIR
    family = text_format.Parse((directory / "METADATA.pb").read_text(), FamilyProto())
    upstream = yaml.safe_load((directory / "upstream.yaml").read_text())
    require(family.name == GF_FAMILY and family.license == "OFL", "Family or license mismatch")
    require(upstream["repository_url"] == family.source.repository_url, "Repository mismatch")
    require(upstream["branch"] == family.source.branch, "Branch mismatch")
    declared = {item.source_file: item.dest_file for item in family.source.files}
    declared["fonts/googlefonts/METADATA.pb"] = "METADATA.pb"
    require(declared == upstream["files"], "Source file mappings disagree")
    for src, dst in declared.items():
        require((ROOT / src).is_file() and (directory / dst).is_file(), f"Missing {src} or {dst}")
        if not dst.endswith(".ttf"):
            require((ROOT / src).read_bytes() == (directory / dst).read_bytes(), f"Stale {dst}")
    require((ROOT / "OFL.txt").read_bytes() == (ROOT / "fonts/googlefonts/OFL.txt").read_bytes(),
            "Candidate license differs from root OFL")
    paths = {dst: ROOT / src for src, dst in declared.items() if dst.endswith(".ttf")}
    require(len(family.fonts) == 2 and {f.style for f in family.fonts} == {"normal", "italic"},
            "Expected one Roman and one Italic")
    require({f.filename for f in family.fonts} == set(paths) == {p.name for p in directory.glob("*.ttf")},
            "Unexpected or missing catalog files")
    with TemporaryDirectory() as tmp:
        for record in family.fonts:
            path = directory / record.filename
            print(path.name)
            with TTFont(path) as font:
                if args.compare:
                    compare_tables(paths[path.name], font)
                for i, value in [(0, record.copyright), (1, record.name), (4, record.full_name),
                                 (6, record.post_script_name)]:
                    require(font["name"].getDebugName(i) == value, f"Metadata mismatch at name {i}")
                require(record.name == GF_FAMILY, "Family name mismatch")
                require(bool(font["OS/2"].fsSelection & 1) == (record.style == "italic"),
                        "Italic flag mismatch")
                require({a.axisTag: (a.minValue, a.maxValue) for a in font["fvar"].axes}
                        == {a.tag: (a.min_value, a.max_value) for a in family.axes}, "Axis mismatch")
                check_core(font)
            validate(path, Path(tmp) / "sanitized.ttf", googlefonts=True)
    print("PASS Google Fonts staging, coverage, sanitizer and release checks")


if __name__ == "__main__":
    main()
