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

## Build the Google Fonts pair from source

Run `./sources/build.sh` and `python tools/check_googlefonts.py --compare-design` in the project environment. This is the open-source build used by GitHub Actions. See the [comparison and QA notes](../documentation/GOOGLE_FONTS.md) before promoting any source-built files.

## Test both native variable builds in isolation

Start with the full native export from the saved 12-master source. The GitHub build retains all three axes and 48 named instances. The Google Fonts build creates two files from the same original export by fixing `ital` at 0 and 1 before restricting width. Each file has eight named weights and five width labels. The Google Fonts family name is **Squarebot Sans**. Repository filenames keep their original capitalization, and the staging directory uses the catalog filenames from `METADATA.pb`.

Use a new output directory for each run. These commands leave the checked-in fonts unchanged.

```sh
python3 tools/build_distribution_fonts.py \
  --source-vf fonts/variable/SquareBotSansVF-Regular.ttf \
  --output-dir build/preview

fontspector -p googlefonts --skip-network --full-lists \
  --json build/preview/fontspector.json \
  build/preview/googlefonts/squarebotsans/*.ttf
```

Only the three-axis variable pair and the static styles go into the public download. Publishing a GitHub release, updating AP.CX and submitting the pair to Google Fonts are separate steps.

## Experimental Incremental Font Transfer

For 2.013 build 5 use the [W3C encoder](https://github.com/w3c/ift-encoder/tree/e2f1378baaea471f85baf0277166bf5e345ddf61) and the tagged public TTF. The script checks the exact input and plan hashes to avoid mixing incompatible patches. Review both hashes and repeat all comparisons for future releases.

```sh
python3 tools/build_ift.py 'fonts/variable/SquareBotSans[ital,wdth,wght].ttf' tools/ift-plan.txtpb /path/to/font2ift new-ift
```

Keep the base and all 19 patches together. Bundle the public WOFF2 fallback, CSS, license, segmentation plan, verification report and checksums separately from the desktop download. See the [IFT guide](https://ap.cx/ift/) for test sequences and the [experimental ZIP](https://github.com/thierryc/SquareBotSans/releases/download/v2.013/SquareBotSans-2.013-IFT-experimental.5.zip) for the complete payload.
