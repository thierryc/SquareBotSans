"""Build the three-axis input for the catalog from the public Glyphs package."""

from itertools import product
from pathlib import Path

from fontmake.font_project import FontProject
from fontTools.ttLib import TTFont


def normalize_italic_axis(designspace):
    """Resolve Glyphs' 12-degree italic coordinates in memory, before VF selection."""
    axis = designspace.getAxisByTag("ital")
    if axis is None:
        raise ValueError("Expected an italic axis")
    # glyphsLib 6.13.1 maps 12 to 1 but leaves the italic masters at 12.
    # That puts six sources outside the design range used by fontmake.
    if axis.map == [(0, 0), (12, 1)] and axis.maximum == 12:
        for item in designspace.sources + designspace.instances:
            value = item.location[axis.name]
            if value not in (0, 12):
                raise ValueError(f"Unexpected italic coordinate {value} in {item.name}")
            item.location[axis.name] = value / 12
        axis.maximum = 1
        axis.map = []

    axes = [designspace.getAxisByTag(tag) for tag in ("wdth", "wght", "ital")]
    locations = [tuple(s.location[a.name] for a in axes) for s in designspace.sources]
    expected = set(product((75, 125), (200, 400, 900), (0, 1)))
    if len(locations) != len(expected) or set(locations) != expected:
        raise ValueError(f"Expected six Roman and six Italic masters, found {locations}")


def compile_source(package: Path, output: Path):
    project = FontProject()
    designspace = project.build_master_ufos(
        str(package), master_dir=str(output.parent), save_ufos=False
    )
    normalize_italic_axis(designspace)
    # Half a unit at 1000 UPM for the cubic to quadratic conversion.
    project.run_from_designspace(
        designspace, output=("variable",), output_path=str(output),
        use_production_names=True, conversion_error=0.0005,
    )
    with TTFont(output) as font:
        axes = {a.axisTag: (a.minValue, a.defaultValue, a.maxValue)
                for a in font["fvar"].axes}
        if axes != {"wdth": (75, 75, 125), "wght": (200, 400, 900), "ital": (0, 0, 1)}:
            raise ValueError(f"Unexpected compiled axes {axes}")
        for name in ("A", "H", "a", "n"):
            if not any("ital" in v.axes for v in font["gvar"].variations[name]):
                raise ValueError(f"No italic outline variation for {name}")
    print("Compiled 12 Glyphs masters with fontmake")
