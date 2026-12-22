# Square Bot Sans publication review

## 2.013 · 22 December 2026

This release repacks the compiled 2.012 native exports without redrawing glyphs. The install ZIP contains 48 desktop OTFs, 48 matching WOFF2s, the three-axis TTF and WOFF2, the 38-page A4 and 39-page US Letter AP.CX font books, credits, license, reports and a SHA-256 manifest. The experimental IFT download is separate.

All 102 repository fonts passed OpenType Sanitizer, small-cap checks and the release suite, including 162 IJ checks. Offline FontBakery 1.1.0 reported zero failures, fatal results and errors in the public OpenType and Universal profiles. The three-axis TTF passed 47 checks. The regular, condensed and expanded OTF groups passed 1,101, 1,103 and 1,097 checks with 18, 19 and 16 warnings respectively.

The full variable font retains 195,090 nonzero kerning pairs. All 978,121 ordered pairs matched the previous release including variation deltas. HarfBuzz checked 14,782 pairs at 225 locations in both the TTF and fully expanded IFT. All 24 browser sequences matched the full font. The complete WOFF2 is 385,852 bytes.

The [Google Fonts candidates](../documentation/GOOGLE_FONTS.md) remain separate. Both native and source builds passed Fontspector with warnings. Each build retains two FontBakery failures for Windows menu names longer than 31 characters, one per style. The application requests guidance on these labels.

## 2.012 · 21 December 2026

The direct download contains 48 static OTFs, their matching WOFF2s and the full three-axis TTF and WOFF2. The ZIP also includes both 27-page PDF specimens, credits, the SIL Open Font License, checks and a SHA-256 manifest. The italic design remains in development.

The release source contains 1,027 glyphs, including 989 exporting glyphs. The exported fonts map 577 code points. The full WOFF2 includes all 87 characters flagged by the Google Fonts subset check. Testing covered combining accents, the Catalan middle dot, Turkish small caps and the alternate K at 27 variable locations.

All 102 repository fonts passed OpenType Sanitizer and the release checks. HarfBuzz exercised the 113 small-cap inputs added in 2.011 and both forms of sharp S in each file. The IJ regression suite checked 162 combinations of files and axis positions.

| Offline FontBakery 1.1.0 profile | Pass | Warn | Fail | Fatal or error |
| --- | ---: | ---: | ---: | ---: |
| Universal, normal width OTF | 1101 | 18 | 0 | 0 |
| Universal, condensed OTF | 1103 | 19 | 0 | 0 |
| Universal, expanded OTF | 1097 | 16 | 0 | 0 |
| OpenType, three-axis public TTF | 47 | 0 | 0 | 0 |
| Google Fonts, separate candidates | 346 | 3 | 2 | 0 |

### Google Fonts candidates

The separate Roman and Italic candidates remain outside the public ZIP. Submission is pending. FontBakery continues to flag Windows menu length for 20 combinations of family and STAT labels in each candidate.

Fontspector 1.7.4 ran offline with the Google Fonts profile and recorded 263 passes, 3 warnings, 15 informational results, 82 skips and no failures, fatal results or errors.

- Two warnings cover the same 87 code points outside the currently declared Google Fonts subsets, one warning per file.
- One Roman alignment warning covers 53 distinct locations across 37 glyphs. The report includes two duplicate entries. The build now applies OpenType rounding to flattened components. All 44 stem points on 22 accented lowercase u forms align at the baseline. Six newly flagged uppercase horn variants match the base Ư and the full variable font.

## 2.011 · 20 December 2026

The ZIP contains 48 desktop OTFs, 48 static WOFF2s, the three-axis TTF and its WOFF2, both PDF specimens, credits, the OFL, checks and a manifest. The italic design remains in development.

All 102 repository fonts passed OpenType Sanitizer and the release checks. HarfBuzz verified 43 lowercase and 70 uppercase small-cap inputs per font. Both sharp S characters use the same small cap. Across 162 file and variation combinations, small-cap ĳ and Ĳ matched the outlines and spacing of I and J together. The static build uses the final rounded advances of the individual letters to avoid one-unit discrepancies.

| Offline FontBakery 1.1.0 profile | Pass | Warn | Fail | Fatal or error |
| --- | ---: | ---: | ---: | ---: |
| Universal, normal width OTF | 1088 | 34 | 0 | 0 |
| Universal, condensed OTF | 1087 | 35 | 0 | 0 |
| Universal, expanded OTF | 1090 | 32 | 0 | 0 |
| OpenType, three-axis public TTF | 47 | 0 | 0 | 0 |
| Google Fonts, paired candidates | 340 | 9 | 2 | 0 |

The static warnings cover long production names, unreachable alternates and math symbol widths. See the individual reports inside the ZIP.

### Google Fonts candidates

The separate Roman and Italic files use **Squarebot Sans**. They remain outside the ZIP and have not been submitted. Fontspector 1.7.4 recorded 243 passes, 34 warnings, 15 informational results, 82 skips and no failures, fatal results or errors offline. The seven previous failures related to small caps, width metadata and the ExtraLight Italic instance are resolved.

FontBakery checks combinations of STAT labels as well as named instances. It flagged 20 combinations per file in `name/family_and_style_max_length`. For example, “Squarebot Sans Condensed ExtraLight” uses 35 characters against a 31-character limit. Review Windows menu compatibility and the width labels with the Google Fonts team before submission. The direct download uses its own naming and axis settings.

| Fontspector warnings | Count | Review |
| --- | ---: | --- |
| Alternate carons | 8 | Inspect the side carons in ď, ľ and ť and related forms. |
| Sidebearings | 5 | Proof the Catalan middle dot, double acute and combining stroke at the reported positions. |
| Separator glyphs | 4 | Review the spacing characters required for web use. |
| Soft dots | 2 | Check accents above i and j for retained dots. |
| Contour counts and alignment | 3 | Inspect I forms and points near alignment zones. |
| Ligature carets | 2 | Test cursor movement through ligatures. |
| WWS flags | 2 | Check family grouping by weight, width and slope. |
| Unreachable glyphs and long names | 4 | Audit access to alternates and legacy production name lengths. |
| Language and subset coverage | 4 | Check auxiliary characters and code points outside declared web subsets. |

## 2.010 · December 2026

The public download contains 48 desktop OTFs, their 48 WOFF2 counterparts and one three-axis TTF/WOFF2 pair. The native variable intermediates and the two Google Fonts candidates stay in the repository. Italic designs remain under development.

Glyphs MCP verified 12 corrected ij.sc layers in a separate release copy and checked the new variable export with HarfBuzz. The font information serialized in a different order on save, with identical parsed values. The static build reconstructs U+2195 from the native variable outlines to avoid a faulty CFF overlap conversion. Legacy names for some wide and narrow styles use abbreviated weights. Full typographic style names remain available.

All 102 binaries passed ots-sanitize, fontTools version and glyph-count checks and HarfBuzz samples. The regression test compared ĳ and Ĳ small-cap outlines and advances with the corresponding I and J across 162 file/location combinations. It also checked arrows, slashed zero, discretionary ligatures, accent shaping, static filenames and PostScript names. The two 27-page specimens reflect 960 glyphs, 922 exporting and six stylistic sets.

| Offline FontBakery 1.1.0 profile | Pass | Warn | Fail, fatal or error |
| --- | ---: | ---: | ---: |
| Universal, normal width OTF | 1088 | 34 | 0 |
| Universal, condensed OTF | 1087 | 35 | 0 |
| Universal, expanded OTF | 1090 | 32 | 0 |
| OpenType, three-axis public TTF | 47 | 0 | 0 |
| Google Fonts, paired candidates | 342 | 9 | 0 |

Static warnings concern long legacy glyph names, unreachable alternates and five math-width outliers. Candidate warnings include interpolation, legacy names, unreachable glyphs, caron construction and subsetting. No network checks were included. These tests cover the specified profiles, not all possible layout environments.

### Google Fonts follow-up

Fontspector 1.7.4 reported seven failures on the separate candidate pair, with 34 warnings and no fatal or tool errors. Four concern incomplete small-cap coverage, two concern width values in STAT and one concerns the ExtraLight Italic instance name length. Resolve those findings and review upstream attribution and metadata before proposing catalog inclusion. No Google submission is part of this release.

## Historical working notes · 2026-05-07

The inventory, test results and release blockers below describe earlier builds only.


## Repository Audit

The starting directory was not a git repository. It contained one current source package, a large `archives/` folder with legacy packages, a flat `export/` folder with OTF/WOFF/WOFF2/TTF builds, stale notes, and `.DS_Store` files.

Public cleanup performed:

- Current source moved to `sources/SquareBotSans.glyphspackage`.
- Static OTF exports moved to `fonts/otf/`.
- Static WOFF2 exports moved to `fonts/webfonts/`.
- Variable TTF/WOFF2 exports moved to `fonts/variable/`.
- Legacy packages, stale docs, legacy WOFF exports, and system files moved to `.private-archive/`, which is ignored by git.
- Public docs and GitHub issue templates added.

## Glyphs MCP Inventory

Glyphs MCP reported one open font before cleanup:

- Family: SquareBot Sans
- Source path: `/Users/thierryc/Documents/fonts/SquareBotSans/sources/SquareBotSans.glyphspackage`
- Release target: 2.008
- Glyphs source version: 2.008 currently reported by Glyphs.
- UPM: 1000
- Masters: 12
- Instances: 49
- Glyphs: 947 total, 909 exporting, 574 encoded
- Axes: Width (`wdth`), Weight (`wght`), Italic (`ital`)
- Features: `aalt`, `ccmp`, `locl`, `numr`, `dnom`, `frac`, `ordn`, `pnum`, `tnum`, `zero`, `c2sc`, `smcp`, `case`, `dlig`, `liga`, `ss01`, `ss02`, `ss03`, `ss04`
- Discretionary ligatures verified in live Glyphs source include `<-`, `->`, `=>`, `=<`, `!=`, `>=`, `<=`, `<>`, `<|`, and `|>`.
- Kerning: about 10,288 to 10,295 pairs per master

Master coverage:

- Condensed ExtraLight, Regular, Black
- Expanded ExtraLight, Regular, Black
- Condensed ExtraLight Italic, Regular Italic, Black Italic
- Expanded ExtraLight Italic, Regular Italic, Black Italic

Note: the live MCP inventory is based on `sources/SquareBotSans.glyphspackage`. Save the source in Glyphs and rebuild release binaries before publishing updated web or PDF specimens.

## License And Name Review

The exported fonts declare SIL Open Font License 1.1 metadata and credit Square Bot Sans as derived from Hubot Sans.

Public license files now preserve:

- Thierry Charbonnel copyright for Square Bot Sans.
- Hubot Sans Project Authors attribution.
- No project Reserved Font Names for the Square Bot Sans public distribution.

Google Fonts posture:

- The repository is prepared for an RFN-free Square Bot Sans submission.
- The local/GitHub distribution may keep a continuous `ital` axis.
- The local/GitHub variable release and Google Fonts candidate both use the family name `Square Bot Sans`.
- The Google Fonts candidate distribution uses split Roman and Italic variable TTFs.

Practical name check:

- No exact `SquareBot Sans` or `Square Bot Sans` match was found in the USPTO-indexed search checked during planning.
- One unrelated stale `SQUAREBOT` appearance was found inside a long educational-material mark, not as a font/typeface mark.
- No exact public typeface match for `Square Bot Sans` was found during planning.
- This is not legal advice. Use legal review before trademark registration or commercial brand enforcement.

## Validation Snapshot

fontTools parse check after cleanup:

```sh
/Library/Frameworks/Python.framework/Versions/3.12/bin/python3 <parse check>
```

Result: 102 public binaries parsed successfully, with 0 errors. This covered OTF, WOFF2, TTF, and variable WOFF2 files in `fonts/`.

README release path check after cleanup:

```sh
fonts/webfonts/SquareBotSans-Regular.woff2
fonts/variable/SquareBotSansVF-Regular.woff2
```

Result: both README example paths exist.

## FontBakery Snapshot

Full public OTF plus variable TTF check after 2.008 prep:

```sh
make test-universal
```

Result: 0 errors, 0 fatal, 48 fail, 70 warn, 85 info, 1159 skip, 1870 pass.

Observed blockers in the mixed public tree:

- `check-universal` is currently checking OTFs, local continuous-italic VFs, legacy source VFs, and GF candidate VFs as one family.
- Inconsistent family names across static, local variable, legacy variable, and GF candidate fonts.
- Family name / full font name mismatches in Condensed and Expanded ExtraLight, SemiBold, and ExtraBold OTFs.
- Variable family axis range mismatch between local `ital,wdth,wght` and GF `wdth,wght` files.
- Continuous `ital` axis is intentionally preserved in the local/GitHub VF and fails the universal Google/Chrome-oriented unsupported-axis check.
- Name-table trailing spaces across all checked OTFs and the variable TTF.
- Source variable font issues may remain in `fonts/variable/SquareBotSansVF-Regular.ttf`; use the local/GitHub and Google Fonts distribution VFs for release QA.
- FontBakery single-directory failure because the checked public release separates OTF, variable, and GF directories.
- Static OTFs and regenerated distribution VFs should be checked for version consistency before tagging.

Google Fonts candidate snapshot after GF blocker cleanup:

```sh
.venv/bin/fontbakery check-googlefonts --skip-network build/googlefonts/squarebotsans/*.ttf
```

Result: 0 fatal, 0 error, 0 fail, 19 warn, 13 info, 89 skip, 334 pass.

Local engineering snapshot with the legacy CamelCase policy check excluded:

```sh
make test-googlefonts-local
```

Result: 0 fatal, 0 error, 0 fail, 19 warn, 13 info, 89 skip, 332 pass.

OTS snapshot for the staged Google Fonts package:

```sh
.venv/bin/gftools ots build/googlefonts/squarebotsans
```

Result: both staged GF TTFs sanitized successfully.

Direct table checks confirmed:

- GF and local variable name ID 1 are `Square Bot Sans`.
- GF and local variable name ID 5 and `head.fontRevision` report the release version.
- The local variable font keeps the continuous `ital` axis.
- GF `wdth` axis range is 75/100/125.
- GF Roman and Italic VFs include `HVAR`.
- GF Roman and Italic VFs have no nested composite glyphs after the distribution build flattening pass.
- All 102 exported font files include U+2195 through U+2199.
- README and the Google Fonts article package include the Square Bot Sans poster exported from the 1600x900 Figma frame. The current connector PNG is 1024x576.
- GF STAT exposes `wdth`, `wght`, and Boolean `ital`; width exposes only elidable `Normal`.
- GF fvar instances are weight-only at default width.
- GF name IDs 16/17 are absent.

Resolved during staging:

- Split Roman and Italic candidate variable TTFs.
- RFN-free OFL and generated binary name metadata.
- STAT Boolean italic style-linking.
- Italic post table angle.
- TTX roundtrip failure from unreadable `ij.sc` gvar data.
- Exact duplicate composite components.
- Name ID 25 restricted-character failure.
- Google metadata parse, license, source URL, description URL, full-name/PostScript targeted checks.
- GF CamelCase family-name failure by using `Square Bot Sans` for the GF candidate; the local/GitHub variable release now uses the same public family name.
- Family plus STAT style-name length failures by exposing only elidable `Normal` width in GF STAT.
- Nested component failures by deduplicating and cleaning composites in the distribution build.
- Smart dropout failure by applying `gftools fix-nonhinting`.
- Width-axis registry failure by using 75/100/125 in the GF candidate.
- Missing HVAR by adding HVAR during the distribution build.
- GF directory-name failure by validating in `build/googlefonts/squarebotsans/`.

Remaining candidate blocker:

- None for the staged Google Fonts package in `check-googlefonts`; only WARN-level items remain.

Observed warnings:

- Interpolation warnings.
- Unreachable glyph warnings across checked fonts.
- Legacy long glyph-name warnings across checked fonts.
- Alternate caron decomposed-outline warning in the variable font.

These failures are documented here as preview-release blockers. Resolve them or explicitly accept them in this document before publishing a non-preview release.

## Best Practices Reviewed

Projects reviewed during planning:

- Google Fonts project template: clear source/build/release separation, OFL files, metadata expectations, and CI validation.
- Hubot Sans: upstream license/attribution source and reserved font name handling.
- Recursive: strong documentation, variable-font axis explanation, and contributor expectations.
- Cormorant: public source plus release assets and clear OFL presentation.
- GitHub issue forms documentation: structured issue templates for reproducible reports.

## Release Readiness Checklist

- Reopen `sources/SquareBotSans.glyphspackage` in Glyphs.
- Re-export the complete intended release set from the current source.
- Confirm that the checked-in italic OTF and WOFF2 exports are intended for this public release.
- Run FontBakery on the full release set.
- Confirm all release fonts parse with fontTools.
- Confirm README file references still match actual release filenames.
- Resolve or document all FontBakery `FAIL` results.
