# Square Bot Sans release

Use an isolated clean checkout. Leave unrelated Glyphs edits and autosaves outside the release.

1. Update the version in Glyphs and the distribution script, the release date in `tools/package_release.py`, README and changelog. Review attribution and the OFL.
2. Export all 48 desktop styles as OTF into `fonts/otf/`. Export the matching native variable TTF to `fonts/variable/SquareBotSansVF-Regular.ttf`. Keep production glyph names. Use the saved release copy in Glyphs.
3. With the Python requirements installed, run `python3 tools/prepare_release_exports.py`, then `make build`. The first command prepares the static fonts and their web counterparts and checks that the native variable source contains both IJ components. The second generates the intermediate WOFF2, desktop/web variable pair and Google candidates.
4. Prepare the AP.CX inputs below. Run `tools/build_specimen_print.sh` with Ghostscript and the required ICC profiles to refresh the public PDFs and both print copies. Review every page in A4 and US Letter. Check the version, release data card, glyph boards, line breaks and QA summary. Commit both public PDFs, the print copies and `fontbooks.json` with the matching fonts.
5. Run `make package` with OpenType Sanitizer on PATH. It records the Universal results for all three static width families, OpenType results for the public TTF and the complete binary checks under `build/`. It then creates the ZIP, both standalone books and `SHA256SUMS.txt` under `dist/`. Review the reports. Run `make test-googlefonts` separately for the staged split pair and document unresolved issues before publication. The Google candidates and intermediate variable pair stay outside the ZIP.
6. Check the extracted ZIP manifest, compare the two archived PDFs against the standalone PDFs and run `(cd dist && shasum -a 256 -c SHA256SUMS.txt)`. If an experimental IFT archive accompanies this release, add its checksum to that file before verification. Update the publication report.
7. Publish the checked commit and annotated version tag together. Attach the ZIP, both PDFs and checksums from `dist/`. Download the published assets, verify them against the local checksums and mirror the same files on AP.CX.

## AP.CX font books

Install `requirements.txt` before running the Python tools. The public repository
includes both reviewed books. `make check-fontbooks` verifies them without
network access or a private checkout. The record binds the release version,
SHA-256 of the public three-axis TTF, page counts and both PDF hashes.
The checks also inspect each paper size, the book title, the font fingerprint
on the release data card and the passing QA summary.

Both `tools/build_specimen_print.sh` and `tools/package_release.py` reuse these
files while current. If the version or TTF changes, or either book is missing
or stale, they invoke the AP.CX public generator for both papers. If a matching
pair cannot be obtained, the build stops. The legacy HTML exporter cannot
supply release PDFs.

### Render a new edition

The private AP.CX project supplies the template, text, QA evidence and renderer.
The default location is `../ap.cx` relative to this repository. Set `APCX_ROOT`
for another checkout. Install its dependencies and Chromium and make sure
`pnpm` and `pdfinfo` are on PATH. Stage the exact release TTF in
`fonts/squarebot/` there. Update `content/fonts/squarebot.json`,
`fontbooks/squarebot/fontbook.config.ts` and `fontbooks/squarebot/qa.json`
for the new release, including the date, samples and actual QA results.
The renderer uses a temporary output directory and leaves the site's published files alone.

```sh
export APCX_ROOT=/path/to/ap.cx
cp 'fonts/variable/SquareBotSans[ital,wdth,wght].ttf' "$APCX_ROOT/fonts/squarebot/"
make fontbooks
make check-fontbooks
```

`make fontbooks` forces a refresh, including after editorial changes with the
same TTF. To import already reviewed files instead, run

```sh
APCX_FONTBOOK_DIR=/path/to/ap.cx/output/fontbook/square-bot-sans/public make fontbooks
```

The directory must contain the generator's `fontbook-manifest.json` and both
versioned PDFs. Import verifies both papers before replacing either release
file. The page counts can change as content grows. The release filenames stay
`specimen-squarebot-sans.pdf` and `specimen-squarebot-sans-letter.pdf`.
Run the print script after import to regenerate CMYK copies. Use the same
reviewed PDF bytes on AP.CX, in the ZIP and on GitHub.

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
