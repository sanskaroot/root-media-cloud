# Batch 6 — Story Engine v1

**Status:** Registered before implementation.  
**Repository:** `sanskaroot/root-media-cloud`  
**Branch:** `register/story-engine-batch6`  
**Base:** Batch 5 contract branch `feat/production-library-engine-contracts-batch5` at `2f742c76d5556496df88ab4f73d1d5fc0ccae451`.

## Goal
Create a small deterministic Story Engine boundary that validates and serializes structured chapter scripts for a future Storyboard Engine. It is not a script generator, storyboard generator, renderer, TTS system, or publishing workflow.

## Planned files
- `production-library/story-engine/story.v1.schema.json`
- `production-library/story-engine/validate-story.js`
- `production-library/story-engine/test-story.js`
- `production-library/story-engine/fixtures/valid-hindi-story.json`
- `production-library/story-engine/README.md`
- `.github/workflows/story-engine-batch6.yml`

## Contract intent
- Top-level: schema version, kind, story ID, project ID, language, title, source provenance and ordered chapters.
- Chapter: stable chapter ID, positive sequence, title and narration paragraphs.
- Preserve original Unicode text exactly; do not normalize matras, punctuation, or grapheme clusters.
- Structural validation only; deterministic JSON output; no network or runtime dependencies.

## Validation cases
Valid Hindi story with multiple chapters; punctuation and matras; duplicate chapter IDs; duplicate or non-contiguous sequence; missing source provenance; empty narration; malformed IDs; oversized fields; unknown properties; unsupported schema version.

## Execution
Node.js on GitHub-hosted Ubuntu, CPU-only, concurrency one, no install step, no secrets, no external API, short-lived evidence artifact. No workflow dispatch until the user explicitly asks for a runtime test if the workflow is manual-only.

## Safety and scope
Synthetic public-safe fixtures only. No JAIIB source content, private scripts, Suraj Voice WAV, TTS, transcription, asset generation, rendering, upload or publishing. No ROOT Media Engine/Windows Worker or BullRoot changes. No paid services, billing, new credentials, destructive actions, or accepted-output replacement.

## Acceptance
Register-first commit exists before code. Local syntax/contract tests pass. Hosted Actions pass before runtime status is called PASS. This is contract-level verification only; production adoption requires a separately approved real-content review.
