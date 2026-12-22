# Square Bot Sans

Square Bot Sans is a squared, technical sans serif type family derived from Hubot Sans and extended as a multi-axis Glyphs source. The current source supports width, weight, and italic axes, with static Condensed, Normal, and Expanded families plus a variable font build.

[Download Square Bot Sans 2.013](https://github.com/thierryc/SquareBotSans/releases/download/v2.013/squarebot-2.013.zip) · [Try the family at AP.CX](https://ap.cx/fonts/squarebot/) · [Release checks](docs/PUBLICATION_REVIEW.md)

Version 2.013 reorganizes kerning classes and variation data while preserving the spacing of 2.012. [Try the separate experimental IFT package](https://ap.cx/ift/) for smaller multilingual downloads. The italic remains under active development.

![Square Bot Sans poster](documentation/article/squarebot-sans-poster.png)

## Google Fonts candidate

[Squarebot Sans proofs, comparison with Hubot Sans and build checks](documentation/GOOGLE_FONTS.md) · [Roman and Italic TTFs](fonts/googlefonts/)

After installing the [build requirements](requirements.txt), run `./sources/build.sh` to compile the Roman and Italic directly from the Glyphs package with open-source tools. Run `python tools/check_googlefonts.py --compare-design` in the same Python environment to compare the results with the checked-in native candidates. [GitHub Actions](https://github.com/thierryc/SquareBotSans/actions/workflows/google-fonts.yml) builds and tests the pair on Linux. The AP.CX download keeps its three-axis design.

## Files

- `sources/SquareBotSans.glyphspackage` is the Glyphs source.
- `fonts/otf/` contains static desktop OTF exports.
- `fonts/webfonts/` contains static WOFF2 webfont exports.
- `fonts/variable/` contains the local/GitHub variable TTF and WOFF2 exports, with italic exposed as roman and italic positions.
- `fonts/googlefonts/` contains the Google Fonts candidate TTF exports, split into Roman and Italic variable fonts.
- `docs/` contains publication notes, coverage notes, and release-readiness review material.
- `documentation/` contains Google Fonts-style family description material.
- `documentation/article/` contains the poster asset used by the README.

## Install

For desktop use, install either the static OTFs from `fonts/otf/` or `fonts/variable/SquareBotSans[ital,wdth,wght].ttf`. The `SquareBotSansVF-Regular` files are intermediate build inputs.

For web use, copy the WOFF2 files from `fonts/webfonts/` or `fonts/variable/` into your project and reference them with `@font-face`.

```css
@font-face {
  font-family: "Square Bot Sans";
  src: url("./fonts/webfonts/SquareBotSans-Regular.woff2") format("woff2");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}
```

Variable font example:

```css
@font-face {
  font-family: "Square Bot Sans";
  src: url("./fonts/variable/SquareBotSans[ital,wdth,wght].woff2") format("woff2-variations");
  font-weight: 200 900;
  font-stretch: 80% 120%;
  font-style: normal;
  font-display: swap;
}

.sample {
  font-family: "Square Bot Sans", sans-serif;
  font-variation-settings: "ital" 1, "wdth" 100, "wght" 500;
}
```

The Google Fonts candidates use the shorter family name **Squarebot Sans** to fit the ExtraLight Italic style within the 32-character limit. Use them as a linked pair.

```css
@font-face {
  font-family: "Squarebot Sans";
  src: url("./fonts/googlefonts/SquareBotSans[wdth,wght].ttf") format("truetype-variations");
  font-weight: 200 900;
  font-stretch: 75% 125%;
  font-style: normal;
}

@font-face {
  font-family: "Squarebot Sans";
  src: url("./fonts/googlefonts/SquareBotSans-Italic[wdth,wght].ttf") format("truetype-variations");
  font-weight: 200 900;
  font-stretch: 75% 125%;
  font-style: italic;
}
```

## Current Release Fonts

The checked-in static release assets currently include upright and italic OTF and WOFF2 exports:

- `SquareBotSans`: ExtraLight, Light, Regular, Medium, SemiBold, Bold, ExtraBold, Black, plus matching Italics
- `SquareBotSansCondensed`: ExtraLight, Light, Regular, Medium, SemiBold, Bold, ExtraBold, Black, plus matching Italics
- `SquareBotSansExpanded`: ExtraLight, Light, Regular, Medium, SemiBold, Bold, ExtraBold, Black, plus matching Italics

The local/GitHub variable release keeps width and weight interpolation, with a continuous `ital` axis from 0 to 1. The Google Fonts candidate build follows Google Fonts practice by splitting Roman and Italic variable TTFs and using `ital` only for STAT/style linking.

## Source

Open `sources/SquareBotSans.glyphspackage` in Glyphs. Do not edit package files by hand. Make outline, spacing, kerning, feature, and instance changes in Glyphs so generated package data stays consistent.

Current live source inventory:

- Release target: 2.013
- Glyphs source version: 2.013.
- UPM: 1000
- Axes: `wdth`, `wght`, `ital`
- Masters: 12
- Instances: 49
- Glyphs: 1,027 total, 989 exporting, 593 encoded
- OpenType features: `aalt`, `ccmp`, `locl`, `numr`, `dnom`, `frac`, `ordn`, `pnum`, `tnum`, `zero`, `c2sc`, `smcp`, `case`, `dlig`, `liga`, `ss01`, `ss02`, `ss03`, `ss04`, `ss05`, `ss06`, `ss07`, `kern`, `mark`, `mkmk`
- Discretionary ligatures include technical/code operators such as `<-`, `->`, `=>`, `=<`, `!=`, `>=`, `<=`, `<>`, `<|`, and `|>`.

## Build and validation

See [release instructions](docs/RELEASE.md) for native exports, static preparation, variable builds and QA. Run `make test` after preparing the release exports. It checks each width family separately, the public three-axis variable font, and the staged Google Fonts pair. Google Fonts onboarding is a separate review.

## AP.CX font books

The ZIP includes the [A4 landscape book](specimen-squarebot-sans.pdf) and
[US Letter landscape book](specimen-squarebot-sans-letter.pdf). Version 2.013
has 38 A4 pages and 39 US Letter pages. The separate CMYK copies are for print.

Run `make check-fontbooks` to verify both books offline. `make package` runs the
distribution checks and uses those same PDFs in the ZIP and standalone downloads.
A new font version or changed variable TTF triggers an AP.CX rebuild. See
[the release guide](docs/RELEASE.md#apcx-font-books) for the local renderer
and the option to import an existing AP.CX build.

The [legacy HTML specimens](specimen-src/README.md) remain available for design
experiments. Their PDF exporter writes only to `build/legacy-specimens/`.

## License

Square Bot Sans is licensed under the SIL Open Font License, Version 1.1. See `OFL.txt`.

Square Bot Sans is derived from Hubot Sans. The public Square Bot Sans distribution does not reserve Square Bot Sans as a Reserved Font Name.
