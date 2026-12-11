# Batch 7 — Storyboard Engine v1

**Status:** Registered before implementation.  
**Repository:** `sanskaroot/root-media-cloud`  
**Registration branch:** `register/storyboard-engine-batch7`  
**Base:** Story Engine Batch 6 head `e4808ab3c2214a60ce24f1965fe429a48ad3b769`.

## Goal
Consume a validated Story v1 document and produce a deterministic Storyboard v1 plan. This is structured scene planning only.

## Planned files
- `production-library/storyboard-engine/storyboard.v1.schema.json`
- `production-library/storyboard-engine/plan-storyboard.js`
- `production-library/storyboard-engine/test-storyboard.js`
- `production-library/storyboard-engine/fixtures/valid-hindi-storyboard.json`
- `production-library/storyboard-engine/README.md`
- `.github/workflows/storyboard-engine-batch7.yml`

## Output contract
- Storyboard ID, source story ID, schema version and explicit total duration.
- Ordered scenes with stable IDs, sequence, chapter ID, narration paragraph indices, bounded duration, visual intent and on-screen text as complete strings.
- Scene plan references source narration; it does not copy/alter/rewrite narration content.
- Stable deterministic output, strict field validation and bounded runtime.

## Validation
Cover valid multi-chapter story, source mismatch, missing chapter/paragraph refs, duplicate scene IDs, non-contiguous sequence, invalid duration, excessive scenes/runtime, blank visual intent, unknown properties and Hindi Unicode preservation.

## Execution
Node.js on GitHub-hosted Ubuntu, CPU-only, concurrency one, no external services, no dependencies. Upload short-lived source/test evidence. Pull-request workflow only; no manual production run needed.

## Safety and boundaries
No real JAIIB source material, private scripts, voice WAVs, TTS/ASR, generated assets, animation, audio sync, captions, FFmpeg rendering, publishing or external storage. No ROOT Media Engine/Windows Worker or BullRoot changes. No paid APIs/assets, credentials, billing or destructive actions.

## Acceptance
Register-first commit before implementation; local syntax/contract tests; hosted Actions PASS before claiming runtime verification. Production adoption requires a separate human review.
