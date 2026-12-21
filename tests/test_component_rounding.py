"""Check Google Fonts component flattening without a Glyphs source file."""

import unittest

from fontTools.misc.transform import Transform
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent
from fontTools.ttLib.tables.TupleVariation import TupleVariation

from tools.build_distribution_fonts import _flatten_nested_components


def composite(base, x=0, y=0, flip=False):
    component = GlyphComponent()
    component.glyphName = base
    component.x, component.y, component.flags = x, y, 0
    if flip:
        component.transform = [[-1, 0], [0, -1]]
    glyph = Glyph()
    glyph.numberOfContours = -1
    glyph.components = [component]
    return glyph


class ComponentRoundingTest(unittest.TestCase):
    def test_recentered_uacute(self):
        # The two Regular masters place the inverted n at y=524 and y=525.
        font = TTFont()
        glyf = font["glyf"] = newTable("glyf")
        glyf.glyphs = {
            "n": Glyph(),
            "u": composite("n", 539, 524.5, flip=True),
            "uacute": composite("u"),
        }
        font.setGlyphOrder(list(glyf.glyphs))
        gvar = font["gvar"] = newTable("gvar")
        region = {"wdth": (0, 1, 1)}
        gvar.variations = {
            "n": [],
            "u": [TupleVariation(region, [(-1.5, 2.5)] + [(0, 0)] * 4)],
            "uacute": [],
        }

        _flatten_nested_components(font)

        base, matrix = glyf["uacute"].components[0].getComponentInfo()
        self.assertEqual(base, "n")
        self.assertEqual(Transform(*matrix).transformPoint((55, 525)), (484, 0))
        self.assertEqual(gvar.variations["uacute"][0].coordinates[0], (-1, 3))
