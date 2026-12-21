# Squarebot Sans · 2.012

The proposed Google Fonts menu name is **Squarebot Sans**. Thierry Charbonnel of [AP.CX](https://ap.cx/fonts/squarebot/) designed this family. Version 2.012 is a candidate for design review. The italic is still in development.

[Editable Glyphs source](../sources/SquareBotSans.glyphspackage) · [Candidate files](../fonts/googlefonts/) · [Article](../fonts/googlefonts/article/ARTICLE.en_us.html) · [License](../OFL.txt) · [Credits](../AUTHORS.txt)

![Squarebot Sans in upright and italic settings with small capitals, accented letters and alternate numerals](proofs/squarebot-sans-2.012.png)

## Design

Squarebot Sans is derived from [Hubot Sans](https://github.com/github/hubot-sans). The square sides of the O and the narrower proportions of the Regular capitals are easiest to compare at width 100. At the condensed end the families are closer in proportion. The label and identifier rows below show two additional differences. Squarebot supplies small capitals for both cases, including Vietnamese and sharp S, and independent alternatives for technical I and zero in ss06 and K in ss07.

![Hubot Sans and Squarebot Sans compared in seven matched settings](proofs/hubot-squarebot-2.012.png)

The reference is the [Google Fonts Hubot Sans 2.000 pair](https://github.com/google/fonts/tree/ba5b6e57f9ba58c967fbe54dafb5eaa12fcc77c9/ofl/hubotsans). Each row uses equal CSS sizes, identical text, matching weight and width settings and no added tracking. Both columns request the same features. Hubot Sans lacks the small-cap and ss06/ss07 features in that build. Its 543 mapped code points are all present in the 577-code-point Squarebot pair. The images are review proofs. The catalog article contains text only.

## Files and build

The independent [Square Bot Sans release](https://github.com/thierryc/SquareBotSans/releases/tag/v2.012) uses a continuous italic axis. The catalog pair uses a separate Roman and Italic, each with eight named weights. Both vary from 200 to 900 in weight and 75 to 125 in width, with defaults of 400 and 100. The build pins the italic coordinate before adjusting width. The catalog filenames follow the spelling in the name table. [Upstream mappings](../fonts/googlefonts/upstream.yaml) preserve the repository paths.

Install Python 3.14 and the [requirements](../requirements.txt). From the repository root run the following commands.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
./sources/build.sh
.venv/bin/python tools/check_googlefonts.py --compare-design
```

The default build reads the editable [12-master package](../sources/SquareBotSans.glyphspackage) with fontmake and glyphsLib. It converts the 12-degree italic coordinates to a 0–1 axis in memory before compiling the three-axis intermediate. The build stops if a master is missing or the compiled italic has no outline variation in the test letters. No Glyphs installation or previous font export is needed. The two TTFs, OFL, article and staging metadata go into `build/googlefonts/squarebotsans/`. The script uses a fixed modification time for repeatability. Set `SOURCE_DATE_EPOCH` to override it.

The [GitHub workflow](../.github/workflows/google-fonts.yml) runs on main, pull requests and manual dispatch. It builds twice, compares SHA-256 checksums, tests shaping, metadata, coverage and outlines, runs the OpenType Sanitizer and the offline Fontspector Google Fonts profile, then uploads review files for 14 days. It never publishes releases. To include network checks locally, install [Fontspector](https://github.com/fonttools/fontspector/releases/tag/fontspector-v1.7.4) and run `fontspector -p googlefonts --full-lists build/googlefonts/squarebotsans/*.ttf`.

### Source build compared with the native 2.012 candidates

The source build uses a different curve converter from Glyphs. Across 989 glyphs in each style at the nine combinations of widths 75, 100 and 125 and weights 200, 400 and 900, advance widths matched exactly. The largest differences in outline bounds were four units in Roman and three in Italic at 1,000 units per em. The comparison allows up to four units per edge and checks Unicode mapping and GSUB/GPOS feature tags. It does not establish identical outlines or kerning. The source build also emits MVAR instead of the native build’s BASE table.

Two clean local builds with the pinned compiler versions produced matching checksums. Both files passed the sanitizer, shaping and Latin Core checks. Fontspector 1.7.4 with networking returned 264 passes, four warnings and no failures or errors. Each style has a subset warning and an overlapping-segment warning affecting S and its accents, @ and the dollar sign. Offline FontBakery 1.1.0 returned 343 passes, six warnings and the two Windows name-length failures described below. Its warnings cover overlapping segments, subset coverage and missing article artwork. Review these differences before replacing the native candidates.

### Reproduce the checked-in native candidates

The [repository TTFs](../fonts/googlefonts/) still come from the native Glyphs 4.2 (4209) export. The following commands rebuild that pair into the same staging folder and compare every table except the modification time and checksum adjustment in head.

```sh
./sources/build.sh --source-vf fonts/variable/SquareBotSansVF-Regular.ttf
.venv/bin/python tools/check_googlefonts.py --compare
```

For a fresh native comparison, export the enabled variable instance as plain TrueType with production names, smart-component decomposition, no autohinting and no overlap removal. Supply the export path to `--source-vf`. The AP.CX release process is documented [separately](../docs/RELEASE.md).

## Native candidate review results · 21 December 2026

- Both TTFs passed OpenType Sanitizer, metadata and axis checks, the IJ and small-cap tests and all [GF Latin Core](https://github.com/googlefonts/glyphsets/blob/main/data/results/txt/nice-names/GF_Latin_Core.txt) checks. Each includes 319 required code points and five additional glyphs.
- Fontspector 1.7.4 with the Google Fonts profile and network checks enabled returned 265 passes, 15 informational results, 80 skips, 3 warnings and no failures, fatal results or errors.
- One Roman warning flags 53 distinct locations in 37 glyphs near the baseline or cap height. Two subset warnings flag the same 87 code points outside the declared Latin, Latin Extended and Vietnamese subsets. The full TTFs contain these characters. Subset delivery needs review.
- The offline FontBakery 1.1.0 Google Fonts profile returned 344 passes, five warnings and two failures. It flags 20 combinations of family and STAT labels in each file above the Windows 31-character threshold. Abbreviating the width labels failed Google’s axis registry checks, so both candidates retain the standard names. Windows menu behavior needs review. The five warnings cover the same subset gaps, a possible interpolation kink in c.sc at weight 400 and the absence of artwork in the text-only article for each file.

The proposed family name does not use the upstream reserved name “Hubot”. The [original notice](https://github.com/github/hubot-sans/blob/main/OFL.txt) remains in the project license. The repository metadata is for staging and does not represent acceptance or a catalog listing date.
