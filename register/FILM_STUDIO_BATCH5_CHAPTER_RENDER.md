# Film Studio v1.0 — Batch 5: Chapter-wise Render Pipeline

Date: 2026-12-12
Status: REGISTERED — implementation not yet claimed.

## Goal
Turn the canonical approved film revision into independently renderable chapter chunks, then concatenate them deterministically into one final video. A failed chapter must be retried in isolation; accepted chapter outputs are immutable and must never be deleted or overwritten.

## Register-first scope
1. Audit existing render manifests, HyperFrames/GSAP scene pipeline, FFmpeg adapter, Batch 9 30fps workflow and current chapter receipt/checkpoint contracts. Reuse existing code; do not create a second renderer or encoder.
2. Define a deterministic chapter render plan from a frozen film revision and GATE 3-approved still hashes. Each chapter input manifest binds film revision, scene order, still SHA-256, measured voice/audio inputs, style, viewport, 30fps and renderer version.
3. Execute chapters as isolated jobs with max-parallel=1 by default. Workers write only their own output and receipt; they never mutate canonical film.json.
4. Add serial aggregation that validates every chapter receipt/hash, exact ordering, stream profile and A/V duration before concat. FFmpeg remains the sole final encoder/muxer; use stream-copy concat only when all chunk streams are compatible, otherwise fail closed or perform an explicitly specified deterministic re-encode.
5. Add resumability: skip only a chapter whose complete input fingerprint and output SHA/QC receipt still match. Re-render only missing, failed, stale or explicitly invalidated chapter IDs. Never overwrite an accepted output.
6. Test with at least two synthetic chapters; induce a single-chapter failure and prove only that chapter retries; verify final file with ffprobe and SHA-256.
7. Upload synthetic-only short-retention CI evidence; no private script, voice, media or unreleased production asset in public artifacts.

## Acceptance
- Two or more independently rendered chapter chunks from a single frozen synthetic film revision.
- Stable chapter IDs/order and deterministic input fingerprints.
- Failure injection demonstrates only the failed chapter is retried; successful chapter output SHA remains unchanged.
- Resume is idempotent; unchanged accepted outputs are reused.
- Concat validates compatible codec/profile, resolution 1280x720, 30fps, H.264/yuv420p and audio format/duration; final A/V duration is aligned within registered tolerance.
- ffprobe output, QC report, per-chapter receipts, final SHA-256 and exact-head hosted Actions artifact are inspected.
- No production GREEN claim from unit tests or synthetic fixture alone.

## Security and execution boundaries
- CPU-first; max-parallel=1; no GPU, paid runner/API, model downloads, credentials, external storage or new dependencies without approval.
- Public Actions artifacts contain synthetic fixtures only.
- No path traversal, arbitrary output paths, cross-chapter writes or mutable canonical-state writes from workers.
- Do not delete, replace or modify any finished user video. Accepted outputs are immutable.
- No merge, deployment, publishing or auto-upload in this batch.

## Reuse / adaptation decisions
- Reuse Batch 1 canonical film schema, lifecycle and chapter render receipts.
- Reuse existing FFmpeg final encoder and Batch 9 30fps HyperFrames render foundation; do not add Remotion or a second final renderer.
- Adapt existing workflow matrix/checkpoint helpers only after inspecting their actual implementation and tests.
- Keep captions and final loudness/mix processing in Batch 6; Batch 5 owns chapter chunk render, concat and resume.

## Blockers to resolve during implementation
- Verify whether existing render receipt schema captures every render-affecting input, including voice/still hashes and renderer version.
- Verify whether current 30fps branch is cleanly based on current Batch 3 feature head; do not stack an obsolete base or rebase/force-push.
- Confirm actual hosted failure-injection and artifact inspection capability before reporting acceptance.

## Status rule
Batch 5 remains PARTIAL until the hosted two-chapter render, induced single-chapter retry, immutable reuse, final ffprobe/QC and artifact SHA evidence are all observed.