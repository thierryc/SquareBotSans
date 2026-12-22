# Changelog

## Unreleased

## 2.013 - 2026-12-22

- Grouped shared kerning adjustments and repacked the variable font's positioning data without changing advances or kerning.
- Updated all desktop and web styles, the Google Fonts Roman and Italic candidates and the two specimen formats.
- Published the experimental IFT package separately. Smaller layout patches cover precomposed Vietnamese and extended European text.

## 2.012 - 2026-12-21

- Added 17 Latin and auxiliary characters plus the Unicode line and paragraph separators. The source contains 1,027 glyphs, of which 989 export.
- Improved combining accents on i and j, overlay placement, and Catalan L·L spacing. Joined the outlines of barred I forms and refined the ampersand and empty-set alignment.
- Restored the alternate uppercase K as stylistic set `ss07`.
- Corrected component rounding in the separate Google Fonts build so accented u forms sit on the baseline.
- Updated all 48 static styles, the three-axis variable font, webfonts and both specimen sizes. The italic design remains in development.

## 2.011 - 2026-12-20

- Added small-cap coverage for 43 lowercase and 70 uppercase inputs, including Vietnamese tone marks, accented letters, ligatures and sharp S. Both ß and ẞ use the small-cap sharp S.
- Reused the localized dotted I for Turkish small caps and kept the two-part IJ across all twelve masters.
- Kept the Square Bot Sans three-axis variable font for direct downloads. The two Google Fonts candidates use Squarebot Sans with separate Roman and Italic files, standard style names and five width labels.
- Refreshed 48 desktop styles, their WOFF2 counterparts and both specimen sizes. The source now contains 1,000 glyphs, of which 960 export.

## 2.010 - 2026-12-19

- Adjusted Latin spacing across all 12 masters using Spacecraft 2, preserving the H, O, n and o controls.
- Reviewed kerning on the respaced masters and added exceptions for outline collisions, including accented letters and alternates.
- Corrected small-cap IJ in all 12 source masters and verified both Ĳ and ĳ substitutions.
- Restored ↕ in static exports using the variable outlines. Standardized desktop family names and style linking.
- Updated both specimen sizes with all six stylistic sets and the 960-glyph source inventory.

## 2.009 - 2026-05-30

- Split stylistic sets so rounded dots, alternate lowercase forms, and the alternate Q tail are independent features.
- Renumbered existing alternate lowercase l, alternate r, and serifless uppercase I sets to keep the public stylistic-set logic clean.
- Bumped the Glyphs source and repository release metadata to 2.009.

## 2.008 - 2026-05-24

- Bumped the Glyphs source and distribution build version to 2.008.
- Refreshed the specimen metadata for the 2.008 release target.

## 2.004 - 2026-05-17

- Incorporated the revised `y` design and refreshed dependent accented glyphs.
- Fixed duplicate overlapping Euro bar path segments in the variable font source.
- Normalized variable font `avar` tables for OTS compatibility.
- Updated the README and Google Fonts article poster from the Figma export frame.
- Bumped the Glyphs source and distribution build version to 2.004.
- Refreshed static, variable, Google Fonts candidate, and specimen release outputs.

## 2.003 - 2026-05-10

- Added U+2195 through U+2199 arrow glyphs: up/down, northwest, northeast, southeast, and southwest.
- Added slashed-zero support through the `zero` feature and the `ss04` password/code zero alternate.
- Added the Figma poster image to the README and Google Fonts article package.
- Installed the 2.003 local variable font for user-level macOS testing before regenerating PDF specimens.
- Refreshed static OTF/WOFF2 exports, local variable exports, Google Fonts candidate exports, and specimen documentation from the current Glyphs source.

## 2.001 - 2026-05-07

- Unified the public family name as `Square Bot Sans` for both the local/GitHub variable release and Google Fonts candidate.
- Added a Google Fonts candidate workflow with split Roman/Italic variable TTF targets.
- Rebuilt the Google Fonts candidate path with GF-specific STAT cleanup, nonhinting, HVAR preservation, and `squarebotsans` QA staging.
- Added a local/GitHub continuous italic-axis variable font target.
- Added build scaffolding, Google Fonts notes, requirements, and description metadata.
- Updated public license posture to remove SquareBot Sans Reserved Font Names.
- Reorganized repository for public GitHub publication.
- Added public documentation, contribution guide, issue guide, OFL license text, and issue templates.
- Moved current source to `sources/SquareBotSans.glyphspackage`.
- Moved public release fonts to `fonts/otf/`, `fonts/webfonts/`, and `fonts/variable/`.
- Moved legacy source packages, stale docs, and legacy WOFF files into an ignored private archive.

## 2.000

- Current source version reported by Glyphs.
