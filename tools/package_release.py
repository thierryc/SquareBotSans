"""Assemble the portable end-user release from verified build outputs."""
from hashlib import sha256
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED

from build_distribution_fonts import ROOT, VERSION, FAMILY, LOCAL_TTF, LOCAL_WOFF2
from fontbooks import release_books

RELEASE_DATE = "2026-12-22"
OUT = ROOT / "dist"


def main():
    if not __debug__:
        raise SystemExit("Release checks require Python assertions")
    OUT.mkdir(exist_ok=True)
    fonts = [*sorted((ROOT / "fonts/otf").glob("*.otf")),
             *sorted((ROOT / "fonts/webfonts").glob("*.woff2")), LOCAL_TTF, LOCAL_WOFF2]
    assert len(fonts) == 98
    data = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in fonts}
    for path in ["OFL.txt", "AUTHORS.txt", "CONTRIBUTORS.txt", "CHANGELOG.md"]:
        data[path] = (ROOT / path).read_bytes()
    papers, books = release_books()
    data.update(papers)
    data["README.txt"] = f"""{FAMILY} {VERSION} | AP.CX | {RELEASE_DATE}

Install the variable TTF in fonts/variable OR the static OTFs in fonts/otf.
Use the WOFF2 files for self-hosted websites. Choose the variable WOFF2
for weight 200–900, width 80–120 and upright/italic positions 0 and 1.
Italic styles are still under development.

AP.CX font books for {FAMILY} {VERSION}
  A4 landscape, {books['a4']['pages']} pages         specimen-squarebot-sans.pdf
  US Letter landscape, {books['letter']['pages']} pages  specimen-squarebot-sans-letter.pdf

Designed by Thierry Charbonnel. Derived from Hubot Sans.
See OFL.txt for the SIL Open Font License 1.1 and AUTHORS.txt for credits.
Specimen and updates: https://ap.cx/fonts/squarebot/
Source and CSS: https://github.com/thierryc/SquareBotSans/tree/v{VERSION}
""".encode()
    for key in ["universal", "universalCondensed", "universalExpanded", "opentype", "validate-final"]:
        text = (ROOT / "build" / (key + ".txt")).read_text()
        if key == "validate-final":
            assert "PASS 102 fonts, 48 static pairs, 162 IJ location checks" in text
            assert "PASS 113 small-cap inputs per font" in text
        else:
            # FontBakery may put each counter on its own line.
            assert "ERROR: 0 FATAL: 0 FAIL: 0 " in " ".join(text.split()) + " ", key
            assert "DONE!" in text and not re.search(r"Result: (ERROR|FATAL|FAIL)", text), key
        assert not re.search(r"/Users/|/private/tmp", text)
        data["checks/" + key + ".txt"] = text.encode()
    hashes = {k: sha256(v).hexdigest() for k, v in sorted(data.items())}
    manifest = dict(family=FAMILY, version=VERSION, releaseDate=RELEASE_DATE,
                    license="OFL-1.1", sha256=hashes)
    data["MANIFEST.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    archive = OUT / f"squarebot-{VERSION}.zip"
    with ZipFile(archive, "w", ZIP_DEFLATED) as z:
        for path in sorted(data):
            z.writestr(path, data[path])
    with ZipFile(archive) as z:
        assert z.testzip() is None and set(z.namelist()) == set(data)
        assert all(sha256(z.read(k)).hexdigest() == v for k, v in hashes.items())
    for paper in papers:
        (OUT / paper).write_bytes(data[paper])
    assets = [archive, *[OUT / p for p in papers]]
    sums = "".join(f"{sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in assets)
    (OUT / "SHA256SUMS.txt").write_text(sums)
    print(sums)


if __name__ == "__main__":
    main()
