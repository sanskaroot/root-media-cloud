# Batch 3 Remediation — Bundle Noto Sans Devanagari WOFF2

**Status:** Registered before implementation.  
**Registration commit:** `37725fd8e036c920766a88223865aa17e1086b5b`.

## Evidence
The system package installed successfully and fontconfig found Noto Sans Devanagari, but HyperFrames lint failed with `font_family_without_font_face`: cloud rendering requires a captured WOFF2 asset and explicit `@font-face`. No render occurred on run `48818379319`.

## Planned implementation
- Pin `@fontsource/noto-sans-devanagari@5.3.2` in the hosted workflow.
- Copy only the 400-weight Devanagari and Latin WOFF2 subsets into `capture/assets/fonts/` before HyperFrames lint/render.
- Add explicit `@font-face` declarations with local captured font URLs and unicode ranges.
- Include the SIL Open Font License 1.1 notice and source attribution in the repository.
- Keep the SVG text as whole Unicode strings and preserve the motion composition.

## License
Noto Sans Devanagari is distributed under SIL OFL 1.1. The font may be embedded and redistributed with software when the copyright notice and license accompany each copy; the font itself must not be sold separately. The repository will include the full license text and record the exact upstream package/version.

## Acceptance
Hosted lint passes; HyperFrames render completes; QC passes; sample frames show readable Hindi and Latin glyphs; artifact and SHA-256 are recorded. A successful font install alone is not visual acceptance.

## Boundaries
No private media, paid services, secrets, TTS, publishing, changes to accepted production videos, ROOT Media Engine/Worker or BullRoot.
