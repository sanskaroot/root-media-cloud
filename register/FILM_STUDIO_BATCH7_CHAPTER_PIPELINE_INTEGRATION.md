# Film Studio Batch 7 — Chapter Pipeline and Production Integration

**Status:** REGISTERED ONLY — implementation has not started  
**Date:** 2026-12-12  
**Repository:** sanskaroot/root-media-cloud  
**Working branch:** feat/film-studio-batch6-audio-captions-qc-20261212  
**PR:** #129 (Draft; do not merge)  
**Register-first commit:** 439af340cce4d930213adbee89456a2f5259f542

## Goal
Integrate the verified Batch 5 chapter pipeline with Batch 6 audio/caption finishing and fail-closed release validation. Produce one deterministic film-level manifest binding ordered chapter outputs to hashes/durations, finishing receipts, approval receipts and promotion state.

## Reused components and ownership
- Batch 5 owns chapter planning, chapter rendering, retry-only-failed behavior, ordered concat and chapter receipts. No second chapter renderer.
- Batch 6 owns mix/caption/release validation, media QC and FFmpeg finishing. FFmpeg remains the sole final encoder/muxer.
- Batch 1 owns approval receipt semantics. Exactly three human gates remain: Outline, Script, Stills.
- Reuse pinned CI dependencies, one serial CPU worker and existing Ubuntu apt-source isolation.

## Planned implementation
1. Inspect current planner/renderer schemas, chapter receipts, Batch 6 mix/caption/QC receipts and tests.
2. Define a versioned film-level integration manifest referencing ordered chapter IDs, immutable output SHA-256, durations, media profile, mix/caption/final QC receipt IDs, approval receipt IDs and promotion state.
3. Validate missing/duplicate/out-of-order chapters, duration drift, stale/mismatched hashes, profile mismatch, missing finishing receipts and stale/missing approvals.
4. Preserve resumability: reuse only verified unchanged chapter outputs; rerender only failed/invalidated chapters; invalidate downstream concat/mix/QC receipts when upstream hashes change.
5. Concatenate in manifest order, run shared finishing once, validate final MP4 and release manifest; never promote partial output.
6. Add positive/negative tests for manifest integrity, ordering, retry reuse, upstream invalidation and approval gates.
7. Add exact-head hosted CI using synthetic-only fixtures; upload machine-readable receipts and synthetic MP4 evidence.

## Security and execution boundaries
- Synthetic fixtures only in CI; no production voice, private scripts/assets, voice samples, licensed music/SFX or customer data.
- No paid APIs/services, billing, new credentials, GPU-heavy workload, external storage, deployment, publishing or automatic release.
- One serial CPU worker; 1280x720/30fps synthetic CI profile; pinned dependencies.
- FFmpeg sole final encoder/muxer. No competing renderer.
- Never overwrite/delete accepted outputs; use content-addressed immutable outputs and receipts.
- No changes outside this repository; no ROOT Media Engine, BullRoot or local-device changes.
- All media stays in GitHub Actions artifacts. Chat remains text-only; never display review frames.
- No merge, main push or destructive Git operation without explicit approval.

## Acceptance criteria
- [x] Inspect and document existing schemas and ownership before implementation.
- [x] Versioned integration manifest validates chapter identity/order/hash/duration and finishing receipt references.
- [x] Positive/negative tests cover malformed manifests, duplicate/out-of-order chapters, stale hashes and duration/profile mismatch.
- [x] Controlled single-chapter failure proves verified chapters are reused and only the failed chapter rerenders.
- [x] Upstream hash change invalidates downstream concat/mix/caption/QC receipts (covered by deterministic contract tests and hosted Batch 7 contract workflow).
- [x] Final MP4 is concatenated in exact manifest order and finished through existing Batch 6 FFmpeg path (synthetic integration fixture).
- [x] ffprobe/QC/release receipts are generated; manifest, sidecar and artifact hashes agree (independently verified).
- [x] Promotion remains blocked without all three current human approvals and real production asset/rights evidence.
- [x] Exact-head hosted CI passes and artifact evidence is independently inspected.

## Test evidence plan
- Contract tests: Node syntax and deterministic positive/negative fixtures.
- Failure injection: fail one selected chapter after another chapter succeeds; resume and verify reuse ledger.
- Integrity tests: mutate an upstream hash and prove downstream receipts are rejected.
- Media tests: ffprobe duration/profile/streams, final SHA-256, audio/caption/QC receipts and artifact SHA-256.
- Workflow tests: exact PR head SHA, all job steps, artifact existence/expiry and least permissions.
- Synthetic CI passing does not constitute human creative approval or production acceptance.

## Blockers and non-goals
- Production Hindi narration and real listening acceptance are not supplied by synthetic fixtures.
- Rights-cleared production music/SFX and approved production visuals are not supplied by synthetic fixtures.
- Human Outline, Script and Stills approvals remain required; CI cannot fabricate them.
- This batch does not deploy, publish, connect external storage or authorize production release.

## Register-first state
This scope was appended to REGISTER.md before Batch 7 implementation. Current state is REGISTERED ONLY. Batch 5 two-chapter E2E and Batch 6 180-second synthetic media E2E passed at source head c82b7c68abc4c2d67909988d59fe16014c171a77; those results do not imply Batch 7 implementation.

## Implementation slice 1 — film-level manifest contract (2026-12-12)
- Added `production-library/film-integration/validate.js`: versioned film manifest validation for ordered unique accepted chapters, immutable SHA-256 references, chapter duration sum, 720p/30fps H.264/yuv420p + AAC profile, four downstream receipts bound to a chapter-input fingerprint, and promotion gates.
- Added `downstreamInvalidation(previous,next)`: any chapter ID/order/hash/duration change invalidates concat, mix, captions and final QC receipts; unchanged chapter inputs preserve them.
- Promotion is fail-closed: all three current revision-bound approvals (Outline, Script, Stills), rights-cleared production assets and human A/V review are required. A synthetic fixture cannot mark itself promoted.
- Added `test.js` with 16 positive/negative assertions, including duplicate/order/hash/duration/profile errors, missing/stale downstream receipts, invalidation, stale approvals and rights/A/V review gates.
- Added least-privilege Node 22.19.0 GitHub Actions workflow `.github/workflows/film-studio-batch7-integration.yml`, which runs Batch 7 tests plus reused Batch 5 executor and Batch 6 audio-caption contract suites; uploads text-only evidence.
- Commits: validator `8c5f9986c72ee6d16e1143c1dd25bb93a395f514`; tests `046cd1ec0b5634f35cfc3e1e7e5102741af9b5fd`; workflow `7e81d30c379bbfff176c03b72d6ccd2f03b94fca`.
- Runtime status: hosted exact-head verification pending. This slice does not yet invoke Batch 5 chapter rendering or Batch 6 FFmpeg finishing as one integrated multi-chapter execution; no full Batch 7 acceptance claim.

## Implementation slice 2 — integrated execution workflow added (2026-12-12)
- Added `.github/workflows/film-studio-batch7-integrated-e2e.yml` to execute the existing Batch 5 chapter runner with a controlled Chapter 2 failure, resume/reuse Chapter 1, verify ordered concat, then pass the resulting chapter film through Batch 6 synthetic audio generation, Hindi caption burn-in, FFmpeg final mux and media QC.
- The two-chapter source fixture is shorter than Batch 6's fixed 180-second contract; for this synthetic integration test only, the ordered chapter concat is looped to 180 seconds before Hindi captions are burned in and the Batch 6 final audio/QC path is run. This is explicitly a pipeline integration fixture, not a claim that the real film's chapter timeline is 180 seconds.
- Film-level manifest binds each immutable chapter receipt/hash/duration to concat, mix, caption and final-QC receipts using a chapter-input fingerprint. All three human approvals remain pending and production rights/human A/V review remain false; promotion is required to remain BLOCKED.
- Workflow commit: `01c3451bde284a7b112777fda7bd207bf37f48f0`; Hindi caption burn-in correction commit: `fb0d813196a3d36064f9abce7289f4d5f81686ed`.
- Exact-head hosted run for the integrated workflow: `48993484251`; queued at last poll. No integrated runtime acceptance claimed until job, MP4/QC receipts and artifact hashes are inspected.


## Integrated E2E failure finding — 2026-12-12 (register before remediation)
- Exact PR head tested: `65d7383c37b7097ebcea94656e07c57a1645e7da`; integrated workflow run `48993536241`, job `150693507453`.
- Upstream contract suites passed; controlled Chapter 2 failure injection passed; resume reused Chapter 1 with unchanged SHA; ordered concat passed.
- Batch 6 prepare passed (3 synthetic tracks, 60 Hindi cues). Final media QC correctly failed closed: `frozen_events=36`, `no_frozen_frames=false`; remaining 16 QC checks true.
- Root cause: the short 15-second two-chapter fixture is looped to 180 seconds; static intervals in that repeated visual fixture trigger the freeze detector. This is a synthetic fixture adaptation issue, not evidence of a production film defect.
- Register-first remediation plan: make the integration fixture's video motion continuously observable across the full 180-second test duration (without weakening freeze detection); retain real freeze detection and fail-closed release. Add a regression assertion that freeze events remain zero. Re-run exact-head CI and inspect output/QC/artifact hashes.
- Status remains PARTIAL; no final integrated pass, no production approval, no promotion, no merge/deploy/publish.


## Remediation implementation — continuous synthetic camera drift (2026-12-12)
- Workflow change commit: `94aa7a73ff1ab17732c41bb380a93b348135f377`.
- Updated only the synthetic integration fixture's FFmpeg video filter: upscale to 1408x792, apply bounded sinusoidal crop drift over time, then burn captions at the final 1280x720 frame. This preserves safe-area geometry and adds continuous visual change during the 180-second loop.
- Freeze detector remains unchanged at `freezedetect=n=-45dB:d=4`; no QC threshold relaxation or bypass.
- Regression acceptance remains `frozen_events=0` and all existing 17 media QC checks true. Runtime is pending exact-head CI; no pass claimed until report and output SHA are inspected.


## Remediation follow-up — filtergraph quoting defect (register before fix)
- Exact-head integrated run `48994232860`, job `150695867676`, failed in FFmpeg before media QC. Log showed crop expressions contained literal `\\u0027` text, which FFmpeg parsed as an unknown function. This was introduced by JSON-safe quoting in the workflow edit; camera-drift logic itself was not evaluated.
- Upstream Batch 5 retry/concat passed again; Batch 6 contract tests passed. Artifact uploaded despite the failure for diagnostic evidence (artifact `16624697738`, ZIP digest `aba3e0430c64fcf51cd8c838589da52a481c1c5050f9eb391573f1f699e2d4e4`).
- Register-first fix: remove unnecessary quote characters from crop expressions (no commas in either expression), preserve sinusoidal drift and unchanged freeze detector. Re-run integrated workflow; acceptance still requires zero freeze events and all 17 QC checks.


## Filtergraph correction implemented — runtime pending (2026-12-12)
- Workflow commit: `bd242d3905d78d67bc29b2628bb0e66581fd48dd`.
- Removed the unnecessary literal quote escapes from the two crop expressions. Sinusoidal x/y camera drift remains; FFmpeg freeze detector remains `n=-45dB:d=4` with zero-freeze acceptance.
- Exact-head CI and media QC have not yet completed. No Batch 7 integration PASS claimed.


## Exact-head integrated execution and independent artifact verification — 2026-12-12
- Tested PR head: `80096156e5f2ffbb6180929cca27bd3f8e76a2d8`. Batch 7 contract workflow run `48994698853`, Batch 7 integrated E2E run `48994698813`, Batch 5 two-chapter E2E `48994698965`, Batch 6 media E2E `48994698803`, and Batch 6 audio-caption contracts `48994698858` all completed SUCCESS. Integrated job `150697244803`: all 14 execution/setup/cleanup steps succeeded.
- Integrated artifact `16625318213`, `film-studio-batch7-integrated-chapter-finish-e2e`, 35,593,475 bytes; GitHub digest `sha256:20b744e9eb2e297efcff40a440f96d72774a588d86cd7377807cc9b74a73f8f6`. Downloaded ZIP SHA-256 independently recomputed and matched exactly.
- Batch 6 media artifact `16625800282`, `film-studio-batch6-180s-synthetic-media-e2e`, 13,257,280 bytes; GitHub digest `sha256:0dd1a60e38efa15652213faa9154f568410cde1844d8b30e9968e98c03e5338d`. Downloaded ZIP SHA-256 independently recomputed and matched exactly.
- Integrated two-chapter receipt evidence: Chapter 1 SHA `b547dd4db9aedb8a7e5197dded8b25d7be19d20311ff6ee1130d6801749216a9` preserved between first pass and resume; Chapter 2 one-time failure injection recorded; Chapter 2 subsequently accepted with SHA `f601a04a3803650daca8f699dae6d672a8f294d51402af0220ba402a35bda872`. Final ordered 15-second fixture SHA `b1c7c7fcc7cce8100570b84f46b1ea7145d8f990d4de87024e78e1b816aa268f`; independent SHA and ffprobe confirm H.264 1280x720 30fps yuv420p + AAC, 15.000s video / 15.021333s container duration.
- Batch 6 finishing output `final-synthetic-film.mp4`: 16,684,370 bytes, 180.000s, H.264 1280x720 30fps yuv420p + AAC 48kHz stereo. SHA-256 `cade48d4d5161767635f15f4342ae467cb543d1d7ff507da5283c1086d0be08c` independently recomputed and matches media QC and release manifest.
- Media QC independently inspected: 17/17 checks true; integrated loudness -17.96 LUFS; true peak -12.41 dBTP; A/V sync 0ms; black events 0; frozen events 0; Hindi captions timing/safe-area/readability checks true; inputs unchanged and output SHA valid.
- Film integration manifest validates true; two ordered chapter receipts total 15s; concat/mix/caption/final-QC receipts share the expected chapter-input fingerprint. Release manifest and film manifest correctly remain BLOCKED: Outline, Script and Stills approvals pending; production rights-cleared assets=false; human A/V review=false. No self-approval or promotion.
- Artifact contents and JSON receipts inspected locally; no image/video previews surfaced in chat. This is a synthetic integration acceptance only, not a production film acceptance.
- Batch 7 implementation and synthetic hosted integration slice: VERIFIED PASS. Production release readiness: BLOCKED pending all three human approvals, rights-cleared production assets and human watch/listen review. No merge, deployment or publishing.


## Batch 7 technical closure — synthetic integration verified (2026-12-12)
- Technical acceptance checklist above is complete for the synthetic pipeline. See exact run IDs, artifact digests, MP4 hashes, ffprobe and QC results in the independent verification section immediately above.
- Batch 7 production readiness is intentionally NOT GREEN: human Outline/Script/Stills approvals, rights-cleared production assets and human watch/listen acceptance are still outstanding. The synthetic 15s chapter fixture looped to the 180s Batch 6 finishing contract is a test harness adaptation only.
- PR #129 remains Draft and unmerged; no deployment or publishing.
