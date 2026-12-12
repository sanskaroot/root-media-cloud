# Film Studio v1.0 — Batch 6: Audio Mix, Captions, Mandatory QC and Release Gate

**Status:** REGISTERED ONLY — implementation not started.
**Feature branch:** `feat/film-studio-batch6-audio-captions-qc-20261212`
**Base:** Batch 5 exact-head technical verification commit `577ec0a5aaf8367dbffd49ae89d9c7e564402a98`
**Register-first commit:** `5565e9edb4360228eb3046621b1026022ddf301e`

## Goal
Complete the post-chapter finishing line for a bounded 3-minute synthetic Hindi-titled film: mix supplied/fixture audio, create and burn/render readable captions, run mandatory audio/video/caption QC, and create a fail-closed immutable release manifest.

## Pipeline and implementation scope
1. Load frozen film revision, GATE 1/2/3 receipts, chapter receipts, source hashes and rights metadata. Reject stale or missing approvals.
2. Assemble ordered chapter video/audio using the Batch 5 receipt/concat contract; never rewrite accepted chapter outputs.
3. Mix narration, music and SFX using explicit per-track gain, fade and ducking metadata. For this technical pilot use deterministic synthetic narration proxy (non-linguistic test signal) and synthetic music/SFX only; do not claim real Hindi narration.
4. Generate caption cues from a deterministic synthetic Hindi text fixture with explicit start/end times and source references; validate monotonic timing, duration bounds, line length, safe areas, font fallback and no overlap. Render captions through the existing Chromium/HyperFrames path; FFmpeg remains the sole final encoder.
5. Produce exactly 180 seconds, 1280×720, 30fps H.264/yuv420p MP4 with AAC audio. Record all inputs, tool versions, mix settings, caption cue hash, chapter hashes, output hash and QC report.
6. Run fail-closed QC: required video/audio streams; expected codec/profile/resolution/FPS/duration; A/V start and duration tolerance; integrated loudness and true-peak within explicitly registered tolerances; clipping/silence checks; black/frozen-frame scan; caption timing/readability/safe-area checks; non-empty artifact and SHA-256.
7. Create immutable release manifest only when all required gates and approvals pass. Negative fixtures must prove release is blocked for missing audio, out-of-range loudness/true peak, A/V drift, black/frozen frames, invalid caption timing, unsafe caption placement, stale approvals and changed inputs.

## Reuse — no duplicate engines
- Batch 1 canonical film schema, lifecycle, revision/hash-bound approvals and deterministic exports.
- Batch 3 voice/audio QC and receipt contracts; this batch does not select a TTS engine or prove a real voice.
- Batch 4 style packs, scene components and typography primitives.
- Batch 5 chapter executor, serial retry/resume, concat and immutable chapter receipts.
- Batch 9 HyperFrames/GSAP composition path and FFmpeg sole final mux/encoder.
- Existing hosted CI conventions, Node built-in tests and artifact SHA inspection.

## Acceptance evidence
- Exact-head hosted workflow SUCCESS, with all implementation and negative-gate tests.
- One 180-second synthetic MP4; independently inspected ffprobe streams/profile/duration; frame inspection for captions and visible motion.
- Machine-readable audio mix report, caption cue/manifest, QC report, release manifest, hashes and artifact inventory.
- Loudness/true-peak/A-V limits are explicit in code and report; do not silently skip checks or swallow FFmpeg failures.
- Download artifact and independently verify archive hash, MP4 hash and key metadata before technical acceptance.
- Status can be GREEN only for this synthetic Batch 6 technical slice. Production film remains PARTIAL until real approved Hindi narration, rights-cleared music/SFX, human A/V review and real content pass.

## Security and execution boundaries
- Public repository artifacts contain synthetic-only material; no private scripts, audio, voice samples, credentials or proprietary assets.
- CPU-only GitHub-hosted runner, one worker, bounded duration and serial rendering; no GPU-heavy model.
- No paid APIs/services, billing, new credentials, model downloads, private storage, public deployment, auto-publishing or external upload.
- Never overwrite/delete accepted outputs. Use content-addressed paths and immutable manifests.
- No changes to ROOT Media Engine, BullRoot, local devices or other repositories.
- Existing human approval count remains exactly three: Outline, Script, Stills. No approval is fabricated.

## Blockers / explicit limitations
- Real Hindi TTS engine remains unselected; Batch 3 is still PARTIAL pending real WAV bakeoff, license/provenance and human listening.
- Real licensed music/SFX and production media are not available in this synthetic scope.
- Synthetic proxy audio/captions test the finishing system only; they do not constitute a production film or user acceptance.

## Change-control record
- Register first → implementation → exact-head hosted verification → artifact inspection → report.
- No merge, deployment, publishing or destructive actions without explicit user approval.
- **Current result: REGISTERED ONLY.**


## Implementation snapshot — contract validators only (2026-12-12)
- Added `production-library/audio-caption-qc/validate.js`: mix track schema/bounds/hash/rights validation; Hindi caption cue timing, overlap, length and safe-area validation; fail-closed release validator requiring 180s 1280x720 30fps, 16 mandatory QC flags, LUFS -24..-14, true peak <= -1 dBTP, A/V sync <=80ms and output SHA-256.
- Added `production-library/audio-caption-qc/test.js`: 19 deterministic positive/negative tests.
- Added pinned Node 22.19.0 hosted workflow `.github/workflows/film-studio-batch6-audio-caption-qc.yml` with contents:read and synthetic contract artifact.
- Commits: validator `bd70538a36efee4a656b74e73f5fb1c9c87ec6a2`; tests `1cfd3f999d4f334bb34739810e920005211b82fa`; workflow `0f0176f4fbba0493c8d7d940774d30f0d976d04d`.
- **NOT YET IMPLEMENTED/VERIFIED:** actual 180s render, audio mixing, Chromium captions, FFmpeg loudness/true-peak/black/frozen scans, final MP4 and artifact inspection. Do not mark Batch 6 E2E GREEN based on contract tests.
- Status: PARTIAL pending exact-head hosted contract verification and subsequent render E2E slice.


## Hosted test finding and register-first correction (2026-12-12)
- Run `48982551566`, job `150658559396`, exact head `aae0c9eac40b255fb4d2bf679a074865854f7040`: first 7 tests passed; overlap negative test failed before reaching overlap validation.
- Root cause confirmed from trace: the test fixture created only two cues, while validator requires at least three. Corrective action is to retain the third fixture cue and shift second cue start from 4s to 2s; validator minimum remains unchanged.
- No implementation defect is asserted from this test. Rerun must pass all 19 assertions and exact-head hosted CI before contract slice can be marked verified.
- **Status: PARTIAL; remediation registered before code change.**


## Hosted contract verification — PASS (2026-12-12)
- Exact tested head `5148bb23ed82122bc814addbfd45a6181dcd84e3`; run `48982622323`, job `150658819200`: SUCCESS.
- Node 22.19.0; syntax check passed; **19/19 tests passed**, including 12 negative-path release/caption/mix cases; artifact upload completed.
- Artifact `16619768510`, 6,695 bytes, 3 files; SHA-256 `f3423d8aff0cd6cacdc20abed0f947eab33180561df2495141d2fecf8b134fed`. Downloaded and independently hashed; archive digest matches; archive contains validator, tests and register.
- **Contract-validator slice GREEN only.** No 180s render, real audio mix, Chromium caption rendering, media-level FFmpeg QC or production acceptance claimed. Those remain next implementation slice.


## Post-remediation exact-head rerun — PASS (2026-12-12)
- Register-updated tested head `4e5360f2826c2557ca811f7da772e11c8fb72818`; workflow `48982701242`: completed SUCCESS; syntax check and **19/19 assertions PASS**; artifact upload success.
- Artifact `16619823622`, 7,016 bytes, 3 files; SHA-256 `95fc92d20ea8569f138e4ab634991ae46a03f45c5f12be178cfa9218a13d0f40`. Downloaded, independently hashed and archive listing inspected; digest matches GitHub receipt.
- Dedicated contract acceptance GREEN only. Full media render/mix/caption burn-in/FFmpeg QC remains unimplemented and unverified.


## Registered next slice — actual 180-second synthetic media E2E (2026-12-12)

### Scope (registered before implementation)
- Generate deterministic synthetic narration/music/SFX proxy WAVs and timed Hindi Devanagari caption cues for a 180-second fixture; no TTS, voice cloning, licensed/production audio or private media.
- Reuse Batch 5 chapter render/concat + Ubuntu apt source isolation, existing render-adapter/manifest-to-hyperframes.js, existing Batch 6 validators, Chromium/HyperFrames where supported by the pinned repo tooling, and FFmpeg as the only final encoder/muxer.
- Single serial CPU worker; exactly 180 seconds; 1280x720, 30fps, H.264/yuv420p + AAC. No GPU, paid APIs, new credentials or extra renderer.
- Execute media-level QC on the resulting MP4: ffprobe duration/streams/profile, integrated loudness, true peak, clipping, A/V sync, black/frozen-frame scans, caption timing/safe-area evidence, SHA-256 and immutable release manifest. Fail closed on missing or failed evidence.
- Add negative tests proving invalid mix/caption/release data blocks promotion. Upload synthetic artifact only; download and independently verify archive/MP4 hashes and ffprobe metadata.
- Existing human approval gates remain exactly Outline, Script, Stills. CI synthetic fixtures do not count as human approval or production acceptance.
- If the current HyperFrames adapter cannot safely render the caption overlay, stop and register the minimal ownership-preserving change before adding code. Do not substitute a second renderer or silently shorten the 180s acceptance.
- No deployment, publishing, production media, paid services, secrets, destructive overwrite/deletion or edits outside this repository.

### Acceptance and status
A hosted exact-head run must produce a 180-second synthetic MP4 and mix/caption/QC/release receipts, then pass independent artifact SHA-256 and ffprobe inspection. If runner time/resource bounds fail, preserve the failure and register a revised phased approach. STATUS: REGISTERED ONLY; no media E2E PASS claimed.


## Media E2E first hosted finding and register-first correction — 2026-12-12
- Exact head `d202349b056fef6638b9b684e017d164c0b42155`; run `48984625882`, job `150665142830`: failed at HyperFrames lint; render and final media QC were skipped.
- Passed before failure: `node --check` on E2E runner; **19/19** Batch 6 contract tests; 3 synthetic 180s WAV tracks, 60 Hindi caption cues and composition generation.
- Lint finding: HyperFrames cloud capture requires explicit `@font-face` declarations with captured WOFF2 files; an OS-installed Noto font alone is not accepted. Root cause is cloud font packaging, not caption validation.
- Correction registered before patch: reuse pinned `@fontsource/noto-sans-devanagari@5.3.2`; copy Devanagari and Latin 400 WOFF2 into `capture/assets/fonts`; declare explicit `@font-face` rules in generated composition; preserve OFL notice and verify font file hashes. Re-run lint before any full render.
- Failed run and uploaded synthetic preparation artifact are retained. Status PARTIAL; no MP4/media QC PASS claimed.


### Font remediation source review — CSS placement correction (2026-12-12)
- Review of the first bundled-font implementation found `@font-face` rules inserted inside the `html,body` CSS declaration. This is invalid CSS placement and is an implementation defect, separate from the earlier cloud-font finding.
- Register-first correction: put both font-face declarations at stylesheet top level and keep the html/body font-family rule independent. Rerun exact-head syntax, HyperFrames lint and media E2E; the queued run at head `528642...` is not acceptance evidence.
- Status remains PARTIAL; no MP4 render/QC claim.


## 180-second media E2E findings and remediation (register-first, 2026-12-12)
- Exact head `26d31c120ec14f796b6b58f5036934e2942bb265`; workflow `48984950252`; artifact `16621202134`, 19 files / 13,257,289 bytes, ZIP SHA-256 `183389d9b13149ca66eb15cc7d45b11343b2826d578a3b81acd8ac66efb07c94`.
- HyperFrames completed 5400 frames / 180s / 1280x720 / 30fps; FFmpeg completed final H.264/yuv420p + AAC mux. MP4 6,265,370 bytes; SHA-256 `70829cd4e2f7e15e2a07a48edb5d1173ecbacfa3240c41cc8148e2651156a911`.
- Media metrics: 180s video and audio, 0ms A/V sync, -17.96 LUFS, -12.41 dBTP, zero black events. Profile, stream, caption timing, safe-area, readability and input immutability passed. Freeze detector returned 60 events because 2s threshold is shorter than designed 2.7s caption holds; visual frame review at 1s/90s/179s shows changing Hindi captions and moving background elements.
- Release-gate test failed because `no_frozen_frames:false` is encountered before `approvals_current:false`; the test incorrectly assumed the approval error would be first. Correct the test by setting all checks true except approvals_current, then require the approvals_current failure explicitly.
- Register-first remediation: increase freeze detector threshold to 4s (above intentional 2.7s caption holds), preserve >4s freeze detection, isolate approval-negative test as described, then rerun full media E2E. `approvals_current` remains false; synthetic run can never self-approve production.
- Status PARTIAL; no production assets, publishing, deployment or merge.


## Corrected exact-head 180-second media E2E — VERIFIED PASS (2026-12-12)
- Register evidence commit for project-wide register: `0f65c5e14e069a1b067759e2118b2986a5e3b14b`.
- Exact tested code head: `c17684c5f580639164839b3d9bad0bf481cbb015`; workflow [run 48987817958](https://github.com/sanskaroot/root-media-cloud/actions/runs/48987817958) completed SUCCESS; job `150676319472`; every job step succeeded, including HyperFrames lint, full 180s render, FFmpeg mux, QC and artifact upload.
- Artifact `16623030020`; 19 files; 13,257,280 bytes; ZIP SHA-256 `d1c4f12da17d1867f1af316997c04628206e6720ded8ee6b6cc6f5010d5509ff`, independently recomputed and matched GitHub's artifact digest.
- MP4 is exactly 180.000s; H.264 1280x720 30fps yuv420p + AAC 48kHz stereo; 6,265,370 bytes. MP4 SHA-256 `70829cd4e2f7e15e2a07a48edb5d1173ecbacfa3240c41cc8148e2651156a911` matches the embedded sidecar, QC report and independent local recomputation. ffprobe independently confirmed streams, profile, dimensions, frame rate, duration and size.
- Actual media QC report: status `media-qc-passed`; 17/17 checks true; video/audio 180s; -17.96 LUFS integrated; -12.41 dBTP true peak; A/V sync 0ms; zero black events; zero frozen events; caption timing/safe-area/readability; inputs unchanged; SHA valid. The 4s freeze threshold correctly avoids treating designed 2.7s caption holds as frozen frames.
- Release manifest remains fail-closed: `approvals_current:false`; `promotion_status: BLOCKED_HUMAN_APPROVALS_NOT_PROVIDED`. This is expected and correct. Human Outline, Script and Stills approvals are not fabricated. No production voice, rights-cleared music, human watch/listen review, public release, deployment or publishing is claimed.
- **Status:** contract-validator slice GREEN; corrected synthetic 180s media E2E slice GREEN; overall Batch 6 production readiness PARTIAL/BLOCKED pending human approvals and real, rights-cleared assets plus human A/V review. PR #129 stays Draft; do not merge.
