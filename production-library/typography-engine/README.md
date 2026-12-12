# Typography Engine v1

Validates font metadata and complete Unicode text-block layout constraints for downstream scene renderers.

## Usage
```sh
node production-library/typography-engine/validate-typography.js production-library/typography-engine/fixtures/typography-manifest.v1.json
node production-library/typography-engine/test-typography.js
```

## Hindi safety
- Text is retained as one complete Unicode string.
- No normalization, transliteration, grapheme splitting or rewriting is performed.
- Unicode script properties verify the declared script and font coverage.
- Intl.Segmenter counts grapheme clusters only to enforce a bounded line estimate; it never modifies the text.
- Safe-area and typography bounds are normalized and explicit.

## Ownership
This is a metadata/contract validator, not a renderer. It does not load/download fonts, shape text into pixels, generate captions or produce video. Real rendered frames must be reviewed separately.
