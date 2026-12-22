"""Select the two public AP.CX books for the exact release TTF."""

import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from pypdf import PdfReader

from build_distribution_fonts import FAMILY, LOCAL_TTF, ROOT, VERSION

PAPERS = {
    "a4": ("specimen-squarebot-sans.pdf", 842, 595),
    "letter": ("specimen-squarebot-sans-letter.pdf", 792, 612),
}
RECORD = "fontbooks.json"


def digest(data):
    return sha256(data).hexdigest()


def inspect_book(data, paper, font_hash):
    """Check the PDF itself, including the binary fingerprint on its data card."""
    name, width, height = PAPERS[paper]
    pdf = PdfReader(BytesIO(data))
    meta = pdf.metadata
    if (
        not meta
        or meta.title != f"{FAMILY} public {VERSION} font book"
        or meta.creator != "Font Book Generator"
    ):
        raise ValueError(f"{name} is not a public AP.CX {VERSION} font book")
    if len(pdf.pages) <= 27:
        raise ValueError(f"{name} is too short for the full AP.CX edition")
    for page in pdf.pages:
        box = page.mediabox
        if (
            page.rotation % 180
            or abs(float(box.width) - width) > 1
            or abs(float(box.height) - height) > 1
        ):
            raise ValueError(f"Expected {paper} landscape throughout {name}")
    if font_hash[:16] not in pdf.pages[2].extract_text():
        raise ValueError(f"Wrong variable font on the release data card in {name}")
    if "QA summary PASS" not in " ".join(pdf.pages[-2].extract_text().split()):
        raise ValueError(f"Missing passing QA summary in {name}")
    return {"pages": len(pdf.pages), "sha256": digest(data)}


def checked_books():
    """A clean public checkout can verify and package the reviewed books offline."""
    record = json.loads((ROOT / RECORD).read_text())
    font_hash = digest(LOCAL_TTF.read_bytes())
    if record["version"] != VERSION or record["ttfSHA256"] != font_hash:
        raise ValueError("The checked-in font books are for another release TTF")
    data = {}
    for paper, (name, _, _) in PAPERS.items():
        data[name] = (ROOT / name).read_bytes()
        if inspect_book(data[name], paper, font_hash) != record["books"][paper]:
            raise ValueError(f"{name} does not match {RECORD}")
    return data, record["books"]


def import_books(directory):
    """Validate both papers and the generator manifest before updating either PDF."""
    manifest = json.loads((directory / "fontbook-manifest.json").read_text())
    font_hash = digest(LOCAL_TTF.read_bytes())
    if (
        manifest["family"] != FAMILY
        or manifest["edition"] != "public"
        or manifest["version"] != VERSION
        or manifest["template"]["name"] != "AP.CX Font Dossier"
        or manifest["validation"]["ok"] is not True
        or manifest["validation"]["errors"]
        or [item["sha256"] for item in manifest["inputs"]] != [font_hash]
    ):
        raise ValueError(
            f"Expected validated AP.CX public books for {FAMILY} {VERSION} and TTF {font_hash}"
        )
    papers = {item["paper"]: item for item in manifest["papers"]}
    if set(papers) != set(PAPERS) or len(manifest["papers"]) != len(PAPERS):
        raise ValueError("The AP.CX build must include both A4 and US Letter")
    data, books = {}, {}
    for paper, (name, _, _) in PAPERS.items():
        source = f"square-bot-sans-public-{VERSION}-{paper}.pdf"
        if papers[paper]["file"] != source:
            raise ValueError(f"Expected {source} in the AP.CX manifest")
        data[name] = (directory / source).read_bytes()
        books[paper] = inspect_book(data[name], paper, font_hash)
        if books[paper]["pages"] != papers[paper]["pages"]:
            raise ValueError(f"Page count mismatch for {source}")
    record = {"version": VERSION, "ttfSHA256": font_hash, "books": books}
    for name, content in data.items():
        (ROOT / name).write_bytes(content)
    (ROOT / RECORD).write_text(json.dumps(record, indent=2) + "\n")
    return data, books


def render_books(apcx):
    if not (apcx / "fontbooks/squarebot/fontbook.config.ts").is_file():
        raise FileNotFoundError(
            "Set APCX_ROOT to the prepared AP.CX checkout or APCX_FONTBOOK_DIR to its public build"
        )
    staged = apcx / "fonts/squarebot" / LOCAL_TTF.name
    if not staged.is_file() or staged.read_bytes() != LOCAL_TTF.read_bytes():
        raise ValueError("Stage the current release TTF in AP.CX fonts/squarebot before rendering")
    # Use a fresh output root. Never overwrite the AP.CX review directory.
    with TemporaryDirectory() as out:
        subprocess.run(
            [
                "pnpm",
                "fontbook:build",
                "--slug",
                "squarebot",
                "--edition",
                "public",
                "--paper",
                "all",
                "--output",
                out,
            ],
            cwd=apcx,
            check=True,
        )
        return import_books(Path(out) / "square-bot-sans/public")


def release_books(refresh=False):
    if directory := os.environ.get("APCX_FONTBOOK_DIR"):
        return import_books(Path(directory))
    if not refresh:
        try:
            return checked_books()
        except (FileNotFoundError, ValueError) as exc:
            print(f"Refreshing AP.CX books: {exc}")
    return render_books(Path(os.environ.get("APCX_ROOT", ROOT.parent / "ap.cx")).resolve())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check", action="store_true", help="Verify committed books without writing any files"
    )
    mode.add_argument(
        "--refresh", action="store_true", help="Render or import both papers even for the same TTF"
    )
    args = parser.parse_args()
    _, books = checked_books() if args.check else release_books(args.refresh)
    for paper, item in books.items():
        print(f"{PAPERS[paper][0]}: {item['pages']} pages, SHA-256 {item['sha256']}")
