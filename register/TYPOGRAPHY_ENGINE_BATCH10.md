# Batch 10 — Typography Engine v1

**Status:** Registered before implementation.  
**Repository:** sanskaroot/root-media-cloud  
**Base:** Character/Background Systems Batch 9 head 965774c24f4ba4472039aeeb1a4aec2cd9b7834f.

## Goal
Validate font metadata and complete Unicode text-block layout constraints for Hindi-safe scene composition. No text rendering occurs in this batch.

## Planned files
- production-library/typography-engine/typography.v1.schema.json
- production-library/typography-engine/validate-typography.js
- production-library/typography-engine/test-typography.js
- production-library/typography-engine/fixtures/typography-manifest.v1.json
- production-library/typography-engine/README.md

## Font manifest
Stable font ID, family, source reference, license identifier, script coverage, supported weights, and rights-review status. Commercial/redistribution flags may be true only when rights status is approved.

## Text block
Stable block ID, complete text string, declared script (Deva/Latn/Mixed/Other), font ID, weight, font size, line height, maximum lines, alignment, fit policy and safe-area geometry. Bounds are explicit and finite.

## Hindi integrity
- Preserve original UTF-8 string exactly.
- Do not normalize Unicode or split/reassemble grapheme clusters.
- Detect script coverage with Unicode property escapes.
- Use Intl.Segmenter only for grapheme count/bounds; never modify the text.
- Reject a Devanagari block when the referenced font lacks Deva coverage.

## Tests
Hindi matras/conjuncts, mixed Hindi/Latin punctuation, exact string round-trip, script mismatch, missing font, missing script coverage, unsupported weight, invalid size/line-height, invalid safe area, max-line bounds, unreviewed rights and unknown properties.

## Safety and ownership
No font downloads or third-party font binaries in this batch; metadata only. Story Engine remains source text owner; Storyboard owns scene order; Caption Engine later owns timed captions. No rendering, animation, TTS/ASR, audio, captions, publishing, private lesson content, paid APIs, credentials, ROOT Media Engine/Worker or BullRoot changes.

## Acceptance
Register-first commit before implementation; deterministic local and hosted contract tests pass. Real render/frame review is required separately before production typography is accepted.
