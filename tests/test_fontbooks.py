"""Exercise release book selection without the private AP.CX renderer."""

import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from pypdf import PdfWriter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import fontbooks

sys.path.pop(0)


class FontBookTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.source = self.root / "source"
        self.source.mkdir()
        self.data, self.books = fontbooks.checked_books()
        self.font_hash = fontbooks.digest(fontbooks.LOCAL_TTF.read_bytes())
        self.manifest = {
            "family": fontbooks.FAMILY,
            "edition": "public",
            "version": fontbooks.VERSION,
            "template": {"name": "AP.CX Font Dossier"},
            "inputs": [{"sha256": self.font_hash}],
            "validation": {"ok": True, "errors": []},
            "papers": [],
        }
        for paper, (name, _, _) in fontbooks.PAPERS.items():
            source = f"square-bot-sans-public-{fontbooks.VERSION}-{paper}.pdf"
            (self.source / source).write_bytes(self.data[name])
            self.manifest["papers"].append(
                {
                    "paper": paper,
                    "file": source,
                    "pages": self.books[paper]["pages"],
                }
            )
        root = patch.object(fontbooks, "ROOT", self.root)
        root.start()
        self.addCleanup(root.stop)

    def write_manifest(self):
        (self.source / "fontbook-manifest.json").write_text(json.dumps(self.manifest))

    def test_import_and_offline_reuse(self):
        self.write_manifest()
        with patch.dict(os.environ, APCX_FONTBOOK_DIR=str(self.source)):
            self.assertEqual(fontbooks.release_books(), (self.data, self.books))
        with patch.dict(os.environ, clear=True), patch.object(fontbooks, "render_books") as render:
            self.assertEqual(fontbooks.release_books(), (self.data, self.books))
            render.assert_not_called()

    def test_stale_or_incomplete_build_leaves_both_files_alone(self):
        for change in (
            {"version": "0.000"},
            {"edition": "commercial"},
            {"validation": {"ok": False}},
            {"inputs": [{"sha256": "wrong"}]},
            {"papers": self.manifest["papers"][:1]},
        ):
            with self.subTest(change=change), patch.dict(self.manifest, change):
                self.write_manifest()
                with self.assertRaises(ValueError):
                    fontbooks.import_books(self.source)
        self.manifest["papers"][1]["pages"] += 1
        self.write_manifest()
        with self.assertRaisesRegex(ValueError, "Page count"):
            fontbooks.import_books(self.source)
        self.assertFalse(list(self.root.glob("*.pdf")))

    def test_swapped_paper_or_wrong_font(self):
        a4 = self.data[fontbooks.PAPERS["a4"][0]]
        with self.assertRaisesRegex(ValueError, "letter landscape"):
            fontbooks.inspect_book(a4, "letter", self.font_hash)
        with self.assertRaisesRegex(ValueError, "Wrong variable font"):
            fontbooks.inspect_book(a4, "a4", "0" * 64)

    def test_legacy_length_is_rejected_even_with_current_title(self):
        writer = PdfWriter()
        writer.add_metadata(
            {
                "/Title": f"{fontbooks.FAMILY} public {fontbooks.VERSION} font book",
                "/Creator": "Font Book Generator",
            }
        )
        for _ in range(27):
            writer.add_blank_page(width=842, height=595)
        path = self.root / "short.pdf"
        writer.write(path)
        with self.assertRaisesRegex(ValueError, "too short"):
            fontbooks.inspect_book(path.read_bytes(), "a4", self.font_hash)

    def test_changed_ttf_triggers_rebuild_and_never_reuses_old_pdfs(self):
        self.write_manifest()
        fontbooks.import_books(self.source)
        record = self.root / fontbooks.RECORD
        record.write_text(record.read_text().replace(self.font_hash, "old"))
        with patch.dict(os.environ, clear=True), patch.object(
            fontbooks, "render_books", side_effect=FileNotFoundError
        ):
            with self.assertRaises(FileNotFoundError):
                fontbooks.release_books()
