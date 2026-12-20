# Square Bot Sans release

Use an isolated clean checkout. Leave unrelated Glyphs edits and autosaves outside the release.

1. Confirm the version in Glyphs, the distribution script, both specimen formats, README and changelog. Review attribution and the OFL.
2. Export all 48 desktop styles as OTF into `fonts/otf/`. Export the matching native variable TTF to `fonts/variable/SquareBotSansVF-Regular.ttf`. Keep production glyph names. Use the saved release copy in Glyphs.
3. With the Python requirements installed, run `python3 tools/prepare_release_exports.py`, then `make build`. The first command prepares the static fonts and their web counterparts and checks that the native variable source contains both IJ components. The second generates the intermediate WOFF2, desktop/web variable pair and Google candidates.
4. Run `make test` with ots-sanitize on PATH. The three static width families are checked separately. The three-axis release uses the OpenType profile. The Google Fonts profile checks only the staged split pair. The Python test sanitizes and shapes all binaries. Review warnings and resolve failures before publishing. Keep the intermediate variable pair out of the install ZIP.
5. Run `tools/build_specimen_print.sh` with Chrome and Ghostscript available. Review the 27 pages in each format. Check line breaks, glyph boards, version, feature examples and embedded webfont.
6. Update the publication report and prepare the ZIP containing 48 OTFs, 48 static WOFF2s, the public variable pair, OFL, credits, instructions, checks, both PDFs and SHA-256 manifest. Verify the extracted payload. Keep the Google candidates in the repository pending Google-specific QA.
7. Publish the checked commit and annotated version tag together. Attach the ZIP, A4 and Letter PDF specimens and checksums to the GitHub release. Verify downloads against the local checksums and update the AP.CX package and feed.

For later Google submission, run the current Fontspector Google Fonts profile, resolve its findings and follow the current Google Fonts contribution guide.
