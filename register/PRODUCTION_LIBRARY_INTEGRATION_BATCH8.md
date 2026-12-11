# Batch 8 — Production Library Integration Pipeline

## Goal
Build the first executable integration seam for ROOT Media Cloud's Production Library. This is a synthetic-only, deterministic contract pipeline, not yet a full production renderer.

## Inputs and outputs
- Input: Story v1 JSON validated by `production-library/story-engine/validate-story.js`.
- Input: Storyboard v1 JSON generated/validated by `production-library/storyboard-engine/plan-storyboard.js` and its validator.
- Output: deterministic render manifest that binds each scene to its source chapter/paragraph, duration, visual intent and narration text reference without duplicating or mutating source content.
- Output: explicit gate report for assets, provenance/license, approval, output destination, resource profile and checkpoint state.

## Integration responsibilities
1. Validate both upstream documents with their existing owners.
2. Verify story ID equality and exact one-to-one coverage of all source narration paragraphs by ordered storyboard scenes.
3. Reject duplicate, missing, extra, out-of-order or dangling references.
4. Create stable scene/render IDs and deterministic manifest serialization.
5. Enforce `concurrency=1`, bounded retry count, idempotency key and resumable checkpoint metadata.
6. Require explicit human approval before final render; require a separate approval before any private YouTube handoff.
7. Preserve immutable accepted outputs: a replacement must be a new version and cannot overwrite an accepted artifact.
8. Treat external audio as an optional supplied asset reference with metadata/timing only. No TTS or voice cloning.

## Non-goals
- No actual private lesson/JAIIB content or Suraj Voice WAV in the public repository.
- No model inference/downloads, paid APIs/assets, new credentials, external storage, auto-publishing, laptop rendering or new background worker/queue.
- No Lottie runtime adoption until its player/HyperFrames render is independently tested.
- No changes to ROOT Media Engine/Windows Worker or BullRoot.
- This batch does not claim a final MP4 render. Actual HyperFrames + FFmpeg end-to-end output remains a later hosted visual acceptance gate.

## Proposed files
- `production-library/integration/manifest.v1.schema.json`
- `production-library/integration/build-manifest.js`
- `production-library/integration/test-integration.js`
- `production-library/integration/fixtures/valid-hindi-story.json`
- `production-library/integration/fixtures/valid-hindi-storyboard.json`
- `.github/workflows/production-library-integration-batch8.yml`

## Acceptance tests
- Valid synthetic Hindi story + storyboard produces expected scene count and stable references.
- Every narration paragraph is mapped exactly once, in source order.
- Reject story/storyboard ID mismatch, dangling refs, duplicate/missing/extra scene refs, incomplete paragraph coverage, invalid duration, malformed schema version.
- Reject missing asset provenance/license, unsafe output path, absent final-render approval, absent separate publish approval, concurrency other than one, retry count outside bounded policy, invalid idempotency key and overwrite of accepted output.
- Deterministic repeated output: byte-identical manifest and SHA-256.
- Node syntax checks and deterministic contract tests pass on hosted Ubuntu CPU runner; evidence artifact uploaded even when tests fail.
- No private media, credentials, paid service, publishing, or laptop rendering.

## Status and reporting
Registration is committed before implementation. Report implementation, tests, security/execution boundaries, hosted run/artifact, commit SHA and blockers separately. GREEN is prohibited until all acceptance gates relevant to this batch are verified. Contract pass does not imply visual/render production acceptance.


## Implementation and hosted evidence — 2026-12-11
- Implementation: `production-library/integration/build-manifest.js`, `manifest.v1.schema.json`, `test-integration.js`, execution fixture, README and GitHub Actions workflow.
- Hosted run **48823487140 SUCCESS**, Node 22.19.0, Ubuntu 24.04. Story Engine 13/13; Storyboard Engine 15/15; integration suite **20/20**; manifest generation and artifact upload PASS.
- Manifest SHA-256: `500ab21192f660d8314dba96d6a21e74aa3f7f056208af236ee332e22158a5ac`; 3 scenes / 15 seconds.
- Artifact ID `16542723067`; archive SHA-256 `851b296d5b5287e974875a5a5cbee2595454a4b0f78723f752101267ce3736c9`.
- PR #86 is open/unmerged. No merge approval was requested or acted on.
- Contract integration is verified. Actual HyperFrames render, FFmpeg MP4, audio sync, captions, rendered-file QC and visual acceptance remain not verified.
