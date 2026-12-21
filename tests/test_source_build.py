"""Exercise the Glyphs-to-designspace axis correction on synthetic masters."""

import unittest
from itertools import product

from fontTools.designspaceLib import DesignSpaceDocument

from tools.compile_googlefonts import normalize_italic_axis


class SourceBuildTests(unittest.TestCase):
    def setUp(self):
        self.ds = DesignSpaceDocument()
        self.ds.addAxisDescriptor(name="Width", tag="wdth", minimum=75, default=75, maximum=125)
        self.ds.addAxisDescriptor(name="Weight", tag="wght", minimum=200, default=400, maximum=900)
        self.italic = self.ds.addAxisDescriptor(
            name="Italic", tag="ital", minimum=0, default=0, maximum=12, map=[(0, 0), (12, 1)]
        )
        for width, weight, italic in product((75, 125), (200, 400, 900), (0, 12)):
            self.ds.addSourceDescriptor(location={"Width": width, "Weight": weight, "Italic": italic})
        self.ds.addInstanceDescriptor(location={"Width": 100, "Weight": 400, "Italic": 12})

    def test_both_styles_survive_normalization(self):
        normalize_italic_axis(self.ds)
        normalize_italic_axis(self.ds)
        self.assertEqual(self.italic.maximum, 1)
        self.assertEqual(self.italic.map, [])
        self.assertEqual(self.ds.instances[0].location["Italic"], 1)
        self.assertEqual(sum(s.location["Italic"] for s in self.ds.sources), 6)

    def test_missing_italic_master_stops_build(self):
        self.ds.sources.pop()
        with self.assertRaisesRegex(ValueError, "six Roman"):
            normalize_italic_axis(self.ds)

    def test_unknown_mapping_stops_build(self):
        self.ds.sources[-1].location["Italic"] = 9
        with self.assertRaisesRegex(ValueError, "Unexpected italic"):
            normalize_italic_axis(self.ds)
