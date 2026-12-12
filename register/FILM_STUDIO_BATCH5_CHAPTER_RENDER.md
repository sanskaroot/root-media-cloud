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

## Implementation snapshot — hosted verification pending
- Added `src/render/chapter-pipeline.js`: deterministic chapter fingerprints bind film ID/revision/content SHA, GATE 3 approval, 1280×720/30fps profile, renderer version, ordered scene IDs, approved still hashes and voice hashes.
- Added `buildChapterPlan`, `classifyChapterWork`, `assertImmutableOutput`, and `aggregateChapterReceipts`. Resume reuses only accepted receipts with matching revision/fingerprint and actual output SHA; a mismatched/missing output schedules only that chapter for render. Aggregation rejects missing, duplicate, stale, hash-invalid and unsafe-path receipts.
- Added 20 Node contract tests covering two chapters, input fingerprint invalidation, gate enforcement, 30fps, retry-only-failed-chapter, idempotent reuse, revision mismatch, immutable outputs, ordered aggregation and path safety.
- Added dedicated least-privilege GitHub Actions workflow, Node 22.19.0, synthetic-only artifact retention 3 days.
- Implementation commits: module `6345056b972b825e7440708586136af2c00f3a2a`; tests `3ef804fd084ffb6bbd4a4d1e16847663bf37b7e1`; workflow `b7f2395f9cd2d49548c9e0093a95f9e42f643fd9`.
- Important limitation: this is the deterministic chapter planning/receipt/resume contract layer. It does **not yet** execute HyperFrames/FFmpeg per chapter, induce a real render failure, concatenate MP4 chunks, or prove ffprobe/A-V alignment. Do not claim full Batch 5 acceptance.


### Hosted contract run — first attempt found one assertion mismatch
- Run `48975097632`, job `150634654375`: 19/20 contract assertions passed. The only failure was test wording: the immutable-output guard correctly rejected an accepted output, but the test expected the error text to contain “immutable”; implementation message said “already exists; reuse it instead of overwriting”.
- No renderer/receipt behavior failure was observed. Register the wording alignment before changing code; rerun exact-head CI after correction. Current status remains PARTIAL.


### Assertion wording correction
- Corrected the accepted-output guard message to explicitly state “accepted chapter output is immutable” (commit `f103f40fb1687ca2d2302438d48bc48956f53bb0`). This aligns the emitted diagnostic with the existing fail-closed behavior and the contract assertion.
- The first run's 19/20 result is retained as history. Exact-head rerun after this fix has not yet appeared in the workflow-run lookup; no corrected CI pass is claimed.


### Hosted exact-head contract verification — correction confirmed
- Latest feature head: `ed11d23c01ffecdc74d2f0df36714efdafa8ebcd`.
- Chapter Render Contracts run `48975233206`, job `150635078383`: SUCCESS. Logs explicitly report **20/20 tests passed**, 0 failed, including immutable-output rejection, stale-only retry classification, exact-hash reuse, ordered aggregation and traversal/duplicate-receipt guards.
- Synthetic-only artifact `16616639480`, 7,213 bytes, SHA-256 `baf11c6b56cd22ea9be167566ddab3f487d378a55e670dbb4b8026c8b2e2d39b`; expires 2026-12-15.
- This verifies the planning/receipt contract only. No chapter MP4 render, real failure injection, concat or ffprobe A/V acceptance is implied. Batch 5 remains PARTIAL.

### Next registered slice — real two-chapter synthetic execution
1. Reuse the existing Batch 9 HyperFrames manifest builder and `manifest-to-hyperframes.js` adapter plus FFmpeg final encoder; no new renderer, no second encoder, no new dependency.
2. Implement a Batch 5 executor that accepts only the frozen approved plan and an injected render adapter; each chapter receives a deterministic isolated output directory and receipt. Workers cannot write `film.json` or another chapter's path.
3. Serialize execution (concurrency=1), calculate output SHA-256 from actual bytes, and preserve accepted outputs as immutable. Failure injection is test-only and must not delete or overwrite a successful chapter.
4. Run at least two tiny synthetic Hindi chapter chunks through HyperFrames/Chromium and FFmpeg in hosted CI; fail chapter 2 once, resume, and prove chapter 1's SHA remains identical and only chapter 2 reruns.
5. Validate concat stream compatibility and final MP4 with ffprobe/QC; upload synthetic-only artifact and inspect exact-head logs/artifact digest.
6. Before implementation, port/reuse audit must verify the Batch 9 renderer source and workflow dependencies against this branch. PR #125 is a separate branch based on an older base; do not merge, rebase or force-push it. Copy only the minimum reviewed renderer files/dependencies into a new isolated Batch 5 feature branch or implement a narrow adapter after checking dependencies.

Security: synthetic-only fixture, max parallel 1, bounded timeouts, safe relative paths, no arbitrary shell input, no secrets, no model/package downloads, no production user videos, no publish/deploy/merge. Batch 5 stays PARTIAL until hosted E2E evidence passes.


### Register-first implementation slice — real two-chapter execution (2026-12-12)
- New feature branch: `feat/film-studio-batch5-execution-register-first-20261212`; exact base: `8f931bdebc449bca8dd287dab9bb0b46ae99dac1` (current clean Batch 3 PR #124 head).
- Objective: close the gap between the existing chapter plan/receipt contracts and actual chapter MP4 execution. Reuse the reviewed Batch 9 HyperFrames/GSAP/FFmpeg implementation; do not add another renderer or final encoder.
- Required implementation: isolated per-chapter render adapter; deterministic manifest/receipt binding; serial execution; safe output roots; immutable accepted chapter outputs; failure-only retry; resume/reuse; ordered concat; ffprobe and A/V QC.
- Port rule: PR #125 is based on an obsolete intermediate Batch 3 commit and is not mergeable as-is. Inspect its exact source/workflow and copy only the minimum required renderer files into this branch; do not rebase, force-push, merge or alter PR #125.
- Test plan: two synthetic Hindi chapters, one injected chapter failure, rerun only the failed chapter, unchanged successful chapter SHA, deterministic final concat, 1280x720/30fps/H.264/yuv420p/AAC, ffprobe, A/V tolerance and artifact SHA.
- Runtime constraints: GitHub-hosted CPU runner, one worker, bounded job timeout, pinned HyperFrames version, no production assets, no TTS/model downloads, no paid services/credentials, no deployment/publishing. No local laptop changes.
- Status before implementation: REGISTERED only. No render or execution acceptance claimed. Batch 5 remains PARTIAL until the complete hosted E2E evidence is inspected.
