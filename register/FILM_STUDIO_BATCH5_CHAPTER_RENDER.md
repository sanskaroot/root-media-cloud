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


### Implementation snapshot — real two-chapter executor submitted; hosted E2E pending (2026-12-12)
- Ported the reviewed Story Engine / Storyboard Engine dependencies already present on the clean base, plus the minimum Batch 9 manifest builder, synthetic execution fixture, manifest schema/tests and HyperFrames adapter/tests from PR #125. No obsolete branch merge/rebase/force-push was performed.
- Added `production-library/chapter-render/execute-chapters.js`: builds a GATE-3-bound synthetic chapter plan; renders each chapter in an isolated workspace using the existing HyperFrames/GSAP adapter; FFmpeg encodes each chunk as 1280×720/30fps H.264/yuv420p + AAC; writes immutable SHA-256 receipts; injects a one-time chapter-two failure; resumes by reusing chapter one and rendering only chapter two; concatenates in order; checks ffprobe profile, A/V duration and black-frame events; writes an E2E report.
- Added executor contract tests for path traversal, profile validation, A/V drift and two-chapter plan binding. Added least-privilege hosted workflow using one CPU worker and short-retention synthetic artifacts.
- Commits: executor `87a65eeff4f623dc817139c033cd15ff05c87c62`; hardening `11eb8d4cb9cb8ec6171de3e12d7bbd37f573195f`; tests `9b476392c1c3954ac9246a16d736a40d471248f8`; workflow `85ba7d60d34aa6998239a2af441262006094c27e`.
- **NOT YET VERIFIED:** no Actions run has executed this workflow; no chapter MP4, retry evidence, final concat, ffprobe result or artifact SHA is claimed. Exact-head CI is required. This is synthetic fixture execution only, not a real approved film or production GREEN.
- Safety: no private/production media, TTS/model weights, paid API, credentials, local device, deployment, publishing, merge or accepted user video was touched.


### Hosted two-chapter render / retry / concat — exact-head evidence (2026-12-12)
- Exact tested head: `5dd1ddfe6bbf250ac35aab94a6798388c49ce503`; PR #126 workflow run `48979071568`, job `150647279469`: SUCCESS; all 9 steps completed successfully.
- Contract suites passed: chapter planner/receipt tests, executor contract tests, Story Engine, Storyboard Engine, manifest integration and HyperFrames adapter tests.
- Actual synthetic chapter renders: chapter one 10.000s, chapter two 5.000s; each independently encoded as 1280×720, 30/1 fps, H.264/yuv420p + AAC.
- Failure/retry proof: chapter two failed once by controlled injection after chapter one was accepted; resume reported `chapterOneReused=true`, `chapterOneShaPreserved=true`, `chapterTwoFailureInjected=true`. Chapter-one SHA remained `c57e696e4e1f7a2c3010b0cec5e2b1f65893dddde9b28d2ac9d74132ab522990`; chapter-two SHA `f601a04a3803650daca8f699dae6d672a8f294d51402af0220ba402a35bda872`.
- Final concat: 2 chapters; 15.000s video / 15.021333s audio (21.333ms difference); H.264, 1280×720, 30/1 fps, yuv420p, AAC; all 9 ffprobe checks PASS; black-frame events 0; file size 871,832 bytes; final MP4 SHA-256 `4621c6825b2d74564425a50b6bcd5f173e98912b7950a14a0373467f98248041`.
- Artifact ID `16618244400`, 7,132,821 bytes; ZIP SHA-256 `307f636316d500bf92775245e76d0199568347468073caa8851308112700edea`. Downloaded/unpacked; ZIP digest independently matched; chapter/final MP4 SHA values independently matched; final and chapter files independently ffprobed; two captured Devanagari frames visually inspected for readable glyphs/layout.
- **Technical Batch 5 acceptance: GREEN for the synthetic two-chapter execution/retry/concat path only.** This is not a real approved film, real stills/voice, or production release certification.
- Follow-up hygiene: the first artifact included temporary node_modules (385 files). Workflow was narrowed to upload only chapter/final MP4s, receipts and QC evidence; corrected concurrency expression. That workflow-only follow-up needs its own exact-head rerun before closure of the revised PR head.
- Security: GitHub-hosted CPU worker, concurrency 1, synthetic-only media and 3-day artifact retention; no private assets, model downloads, credentials, paid APIs, local device, deployment or publishing.


### Revised workflow exact-head rerun — minimal artifact independently inspected (2026-12-12)
- Exact tested head: `68a73202d49f357efd57a40c0160516e44151762`; PR #126 run `48979344007`, job `150648196906`: SUCCESS; all steps completed, including contract tests, injected failure, resume, concat, verification and artifact upload.
- Retry evidence again passed: chapter two failed once; chapter one was reused with its first-pass SHA unchanged; only chapter two rendered on resume.
- Chapter one SHA-256 `48d9f88b8737fcac2468f652a26ca501b4436b07632d7825e37c0d5f3471c51f`; chapter two SHA-256 `f601a04a3803650daca8f699dae6d672a8f294d51402af0220ba402a35bda872`.
- Final MP4 SHA-256 `a97d0a0f406514c8ea60a2ade05655ef0beb0f21725e2eec0a89ba57a41e8370`; 874,005 bytes; 15.000s video / 15.021333s audio; 1280×720, 30/1 fps, H.264/yuv420p + AAC; A/V difference 21.333ms; all ffprobe checks PASS; black-frame events 0.
- Minimized artifact ID `16619201821`, 1,679,253 bytes, exactly 9 files; ZIP SHA-256 `840d5d532aa443b71c7ed237ff131b7f0d488c7678ab8b7a613fd9324c85f862`. Downloaded/unpacked; artifact ZIP hash and all three MP4 hashes independently matched; final MP4 independently ffprobed.
- Workflow hygiene verified: artifact excludes temporary node_modules/project workspaces; concurrency expression corrected. Node 20 deprecation warnings from pinned GitHub actions remain maintenance-only; run passed.
- **Batch 5 technical acceptance GREEN for the synthetic two-chapter execution/retry/concat path.** Real film still remains outside this synthetic test.


### CI package-source failure and register-first remediation (2026-12-12)
- Run `48980410735`, job `150651698621` failed before the test stage: `sudo apt-get update` hit HTTP 403 from `https://packages.microsoft.com/ubuntu/24.04/prod`; Ubuntu noble main/updates/security indexes themselves downloaded successfully.
- This is an unrelated third-party apt source failure, not a chapter renderer/test failure. The artifact step found no files because no render/tests had started.
- Registered remediation on `feat/batch5-apt-source-isolation-20261212`: constrain apt metadata refresh to `/etc/apt/sources.list.d/ubuntu.sources`; install the same required packages and keep every test/QC step unchanged.
- **Status: REGISTERED ONLY; exact-head hosted rerun required.** Do not promote prior synthetic technical acceptance evidence to this new head until it passes.


### APT source isolation remediation — exact-head hosted E2E PASS (2026-12-12)
- Feature branch: `feat/batch5-apt-source-isolation-20261212`; tested head `89335e3a80741e13b84d35d196f7ceb26fc0c070`.
- Workflow [run `48981327152`](https://github.com/sanskaroot/root-media-cloud/actions/runs/48981327152), job `150654656272`: SUCCESS; all steps successful, including Ubuntu-only apt update, contract tests, controlled Chapter 2 failure, resume/retry, concat, QC and artifact upload.
- Retry proof: `chapterOneReused=true`, `chapterOneShaPreserved=true`, `chapterTwoFailureInjected=true`; Chapter 1 SHA `48d9f88b8737fcac2468f652a26ca501b4436b07632d7825e37c0d5f3471c51f`; Chapter 2 SHA `f601a04a3803650daca8f699dae6d672a8f294d51402af0220ba402a35bda872`.
- Final MP4 SHA `a97d0a0f406514c8ea60a2ade05655ef0beb0f21725e2eec0a89ba57a41e8370`; 874,005 bytes; 15.000s video / 15.021333s audio; 1280×720, 30/1 fps, H.264/yuv420p + AAC; all 9 ffprobe QC checks true; black-frame events 0.
- Artifact `16619424250`, 1,679,253 bytes, 9 files; archive SHA-256 `5d637a4ac10f5f75b5a1aaee7f68d6029ed226404b615b3c3571acec801c8d6d`. Downloaded, archive hash independently matched, file list inspected, and chapter/final MP4 SHA values plus ffprobe streams/profile independently verified.
- **Synthetic Batch 5 technical acceptance GREEN for this exact head.** Real film production and creative review remain outside this test; no production GREEN claimed.
- APT fix scopes apt metadata refresh to Ubuntu noble source list only; third-party Microsoft source remains untouched. Existing package set and all downstream test/QC gates unchanged.
- No private media, credentials, paid services, deployment, publishing, merge or force-push. PR #128 remains Draft.
