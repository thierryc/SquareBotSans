# Prompt: Update ap.cx Square Bot Sans Website

Update the ap.cx Square Bot Sans page to match the current Square Bot Sans source and specimen.

Use the verified GitHub release assets for the matching version. The original 2.013 source tag predates the font book update.

Key content changes:

- Present the family as `Square Bot Sans`, a squared technical sans derived from Hubot Sans and extended with `wdth`, `wght`, and `ital` axes.
- Read the master, instance and glyph counts from the current source and release font.
- List the active OpenType features from the current release font.
- Update the discretionary ligature showcase to include `<-`, `->`, `=>`, `=<`, `!=`, `>=`, `<=`, `<>`, `<|`, and `|>`.
- Show `!=` as the not-equal symbol design. Show `=>` and `=<` as arrow-form ligatures, matching the existing arrow component style.
- Correct `SS03` everywhere to `Compact r forms`, with a sample such as `rare reactor corridor`.
- Keep `SS04` as the technical `I/J` forms showcase and include the password/code zero alternate with samples such as `O0 I1 l0 O0`.
- Replace any stale `Compact f/t forms` or `fit traffic after sector` references.
- Mirror `specimen-squarebot-sans.pdf` (A4) and `specimen-squarebot-sans-letter.pdf` (US Letter) under their stable and versioned AP.CX URLs. Confirm the ZIP contains the identical books. Use the actual page counts in the download labels and refresh both checksum files.

Implementation notes:

- Use the rebuilt `fonts/variable/SquareBotSans[ital,wdth,wght].woff2` for live browser specimens.
- Enable discretionary ligatures in feature demos with `font-feature-settings: "dlig" 1;`.
- Provide ON/OFF comparison rows for OpenType features instead of static screenshots where possible.
- Keep the page visual language technical and compact: dense specimen rows, axis controls, glyph/operator examples, and direct download links.
- Before publishing, verify in a browser that the `dlig` examples actually substitute from the deployed WOFF2.
