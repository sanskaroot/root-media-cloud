# SYA v1 Vertical Slice — Register First

**Date:** 2026-12-20  
**Repository of record:** `sanskaroot/root-media-cloud`  
**Scope:** Topic → research/script → Hindi voice → original visuals → 2D motion render → QC → YouTube Private Upload  
**Status at registration:** REGISTERED; implementation and runtime verification pending.

## 1. Locked v1 decisions

1. **CPU-only visuals:** AI-generated still images where a compliant, free and reachable image provider is verified; animate them with 2D camera motion, parallax, kinetic typography, captions and transitions. HyperFrames + GSAP is the default authoring/motion lane; FFmpeg is the finishing, mux and QC lane.
2. **No heavy 3D in v1:** Blender/full 3D scene rendering is disabled. No GPU assumption. A future 3D lane requires a separate resource benchmark and approval.
3. **Voice:** Piper Hindi is the first candidate; optional `edge-tts` Hindi neural voices are a second candidate. Neither is considered production-selected until an actual hosted audio sample passes technical QC, human Hindi listening review and a current terms/licensing check. Piper's existing candidate metadata is not proof of a working TTS adapter. Edge TTS is a network-backed service wrapper, not a guaranteed hosted API/SLA; keep it optional and fail closed if unavailable.
4. **First end-to-end milestone:** one topic creates one original 30–60 second Hindi video, runs technical QC, and uploads to YouTube with `private` visibility. No public/unlisted publishing.
5. **Free-first:** GitHub-hosted CPU runner, one worker, short bounded runtime, artifact retention, no paid APIs, no billing changes, no new credentials without approval.
6. **Existing systems only:** reuse existing Film/Research/Script contracts, storyboard schema/engine, asset/character/background registries, HyperFrames/GSAP benchmark compositions, FFmpeg effects/QC, voice QC/receipt helpers and the existing resumable YouTube uploader/idempotency ledger. No duplicate renderer/uploader.
7. **RME boundary:** do not edit the separate private Root Media Engine repository or workers. The current connected GitHub inspection is limited to public `root-media-cloud`; private RME source-level invocation cannot be claimed verified from this audit. The first implementation must use a narrow RME adapter boundary and mark it BLOCKED until private RME interface evidence is available. A cloud-side HyperFrames benchmark is reusable, but is not itself proof of private RME integration.

## 2. Existing reuse audit (main branch read-only)

| Capability | Existing evidence | Reuse decision |
|---|---|---|
| Research and script | `src/research/**`, Film Studio Batch 2 contracts and `.github/workflows/film-studio-research-adapters.yml` | Reuse contracts/providers; extend only missing topic-to-script orchestration |
| Story/scene plan | `production-library/storyboard-engine/**`, `films/*/film.json`, Film schema/state machine | Reuse; do not introduce another canonical film manifest |
| Visual asset rights | Asset Library Batch 8 and Character/Background Batch 9 registries | Reuse provenance/license checks |
| HyperFrames motion | `motion-graphics/hyperframes-benchmark-v2/**`, `motion-graphics/hyperframes-pilot/**`, workflows `hyperframes-motion-graphics-benchmark-v2.yml` and `hyperframes-motion-graphics-pilot.yml` | Reuse pinned HyperFrames 0.10.18, GSAP 3.14.2, one worker, 1280x720 24fps CPU benchmark profile |
| Visual scene treatment | `motion-film/build.py`, `motion-film/DESIGN.md`, GSAP components and existing vector scene pipelines | Reuse 2D motion patterns; this existing Shaurya lane is narration/transcript-driven, not a generic AI-image generator |
| FFmpeg finishing | `FFMPEG_BUILTIN_EFFECTS_BENCHMARK.md`, `synthetic-60s-render.yml`, `scene-render.yml` | Reuse FFmpeg/FFprobe, zoompan/xfade/drawtext/overlay, Hindi font diagnostics and strict QC |
| Voice | `src/voice/engine-registry.js`, `audio-qc.js`, alignment/line receipts and Batch 3 tests | Reuse contracts/QC. Piper remains candidate metadata; no complete generic Piper adapter is evidenced. Add optional edge-tts only behind an adapter and test gate |
| YouTube upload | `tools/youtube-uploader/upload.py`, `youtube-release-uploader.yml`, `sya-lean-private-upload.yml` | Reuse resumable uploader, private-only call policy and idempotency ledger |

## 3. Explicit gaps / blockers

- No verified generic AI-image generation adapter was found in the public repository. Do not silently claim AI images are already implemented. Provider selection requires a no-cost, reachable endpoint, permitted usage/rights, timeout/size limits and a live smoke test.
- No verified generic Piper or edge-tts production adapter was found. Existing registry/QC helpers are reusable; actual TTS synthesis and listening evidence remain to be built.
- Private RME source and its callable contract were not accessible in this read-only audit. No private RME changes are authorized. Do not label a cloud-side HyperFrames render as an RME render.
- GitHub Actions workflow dispatch is not exposed by the currently connected GitHub tool. Hosted end-to-end run requires manual Actions launch unless a supported dispatch capability becomes available.
- YouTube OAuth secret presence cannot be inspected by the available public GitHub read API. Require the names `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN` in Actions Secrets; never request or print values.

## 4. Ordered execution plan

### Batch 1 — register and reconcile
- Record this vertical-slice scope and the exact reuse map in `REGISTER.md`.
- Confirm all implementation files against current main before edits.
- No RME private repo writes.

### Batch 2 — voice and visual adapters
- Implement provider-neutral interfaces with strict timeouts, bounded retries and deterministic output paths.
- Piper and edge-tts are selectable candidates; keep engine metadata, voice/model/version, terms review, audio duration, SHA-256 and QC receipt.
- Add AI-image adapter only after a free provider passes availability/terms smoke test. If blocked, use original registered vector/SVG scene assets as a clearly labeled fallback, not a claim of AI-generated images.
- Validate every visual asset against existing Asset Library provenance/rights rules.

### Batch 3 — vertical-slice orchestrator
- Input: topic, Hindi language, target duration 30–60 seconds, channel allowlist ID and unique request ID.
- Reuse research/script/film/storyboard contracts; produce one canonical `film.json`.
- Generate per-line voice; derive scene timing from measured audio duration.
- Build 2D HyperFrames scene composition with images/vector layers, captions, transitions and camera motion.
- FFmpeg final encode/mux and strict FFprobe/audio/video/black/freeze/A-V sync QC.
- Fail closed on missing image provider, voice, RME contract, emergency stop, invalid rights, QC failure or missing YouTube credentials.

### Batch 4 — private upload and recovery
- Reuse existing uploader and GitHub ledger; upload only QC-passing output as `private`.
- Verify YouTube processing and returned video ID; reconcile retry against ledger.
- Save only compact logs/reports and a short-retention render artifact. Never commit MP4s or model weights.
- No public publish, scheduling or unattended cron in v1.

## 5. Acceptance evidence

The first end-to-end milestone is GREEN only when all are true:
- Actual topic research and Hindi script are generated from the run input.
- Actual Hindi audio is generated by a reviewed TTS candidate and passes WAV/audio QC plus human listening review.
- Visual assets are generated or sourced with recorded provenance and rights; scene motion is visible and not merely a still slideshow.
- Actual 30–60s MP4 is rendered on a CPU GitHub runner; FFprobe, A/V sync, black/freeze, audio peak and SHA checks pass.
- If private RME is required, the run uses its verified interface; otherwise report the RME gate as BLOCKED and do not mislabel the render.
- Actual YouTube upload returns a video ID with `privacyStatus=private`; processing status succeeds; ledger prevents duplicate retry.
- Actions run URL, artifact ID/retention, output SHA-256, uploader ledger evidence, commit SHA and blockers are recorded.
- User can inspect the final artifact/output before any later public-publishing proposal.

**Current status:** REGISTERED / NOT IMPLEMENTED / NOT RUN. This document records scope and reuse, not a runtime result.


## 6. Audit addendum — private RME and provider constraints (2026-12-20)

- The connected private repository `sanskaroot/root-media-engine` was located and its README read. It states that the repository is initialized and existing media automation source has **not** yet been migrated. Therefore there is currently no private RME renderer implementation to call from SYA. The usable render implementations evidenced today are in `root-media-cloud`: HyperFrames/GSAP benchmark and motion-film workflows plus FFmpeg/FFprobe pipelines. v1 must call this existing cloud render lane through a narrow adapter and must not label it a private RME execution.
- Pollinations Classic image documentation describes a no-key/no-payment image route at 768×768 max-area, one image per 45 seconds per IP, served by Sana. Current provider terms say model licences vary and must be checked before commercial use; the classic route also includes a visible Pollinations wordmark. Therefore the adapter is private-test-only, rights status pending, and is not approved for public monetized videos. Public use remains blocked until the exact model/output rights and watermark treatment are resolved.
- `edge-tts` PyPI documentation confirms a Python/CLI wrapper for Microsoft's online Edge text-to-speech service and Hindi neural voices can be discovered through its voice list. It is an online service wrapper, not an offline TTS engine or a guaranteed SLA. Keep it optional; do not send confidential narration to it; require a hosted audio smoke test and human Hindi review before selection.
- Existing Film Studio's human approval gates remain in force: outline, script and stills/visual selection must be approved before final rendering/upload. The vertical slice is automated between those approval gates; no bypass is authorized.

**Revised RME status:** private RME implementation unavailable/not migrated; reuse the existing Root Media Cloud HyperFrames/FFmpeg render lane for v1, and register a separate RME migration/integration batch only if the user later approves it.


## 7. Implementation snapshot — adapter foundation (2026-12-20)

### IMPLEMENTED
- Updated `config/sya/production.yaml` to lock CPU-only 1280×720/24fps, one worker, HyperFrames 0.10.18 + GSAP 3.14.2 + FFmpeg, Blender/heavy 3D disabled, Piper primary, edge-tts optional, and AI image provider private-test-only with rights pending.
- Added `tools/sya/voice_synth.py`: Piper synthesis, opt-in edge-tts fallback, canonical 22050 Hz mono PCM WAV, FFprobe checks, audio SHA-256, Piper model SHA-256 and receipt. It does not claim a real TTS run.
- Added `tools/sya/image_fetch.py`: rate-limited Pollinations Classic fetch, prompt/response bounds, MIME/signature checks, SHA-256 and provenance receipt. It hard-requires private-test-only mode and marks model rights pending. It does not claim a real image generation run.
- Added `src/llm/openai-compatible.js`: OmniRoute-compatible structured JSON adapter, environment-only key/model config, HTTPS enforcement in GitHub Actions, timeout and fail-closed response parsing.
- Added `.github/workflows/sya-v1-contracts.yml` and contract tests.

### TEST EVIDENCE
- GitHub Actions run **50654094345**: SUCCESS — https://github.com/sanskaroot/root-media-cloud/actions/runs/50654094345
- Node 22.19: 6/6 OmniRoute adapter contract tests PASS.
- Python 3.12.3: 8/8 SYA voice/image adapter contract tests PASS.
- Python bytecode compile PASS for both adapters.
- Policy assertions PASS for CPU/2D/voice/private-image constraints.
- This run used mocked provider responses for the OmniRoute contract; it did not call a live OmniRoute server, TTS service, image service, renderer or YouTube API.

### NOT YET VERIFIED / BLOCKERS
- No actual TTS audio generated or human-reviewed.
- No actual AI image generated; Pollinations route has a visible wordmark and commercial model rights remain pending. Private test only.
- No actual 30–60 second video render or upload.
- Private `root-media-engine` repository README says media automation source has not yet been migrated. Use Root Media Cloud's existing HyperFrames/FFmpeg lane for the first test; do not claim private RME invocation.
- Local OmniRoute `127.0.0.1:20128` is unreachable from GitHub-hosted runners. The adapter needs an already-approved reachable HTTPS endpoint and configured Actions secret; do not create a tunnel or paid deployment without authorization.
- YouTube OAuth secret presence is not readable through the connected GitHub API; required names remain `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`.
- Outline, script and stills approvals remain required before final render/upload.

**Status:** Adapter foundation IMPLEMENTED and contract-tested; full vertical slice remains PARTIAL/BLOCKED, not GREEN.


## User authorization update — render autonomy and final-video gate — 2026-12-21

**Supersedes any earlier intermediate human-approval gates for this SYA job.**
- Automation is authorized to perform research, transcript analysis, script preparation, visual generation, asset assembly, rendering, internal iterations, technical QC, and re-rendering without asking the user for per-step permission.
- Do not pause for approval of the outline, script, stills, visual plan, or render start. Keep internal checkpoints and fail-closed safety checks, but they are not user approval gates.
- After the complete final video has been rendered and passed automated QC, present the finished video and QC report to the user for the **single creative/final-video approval**.
- Only after that approval may the system upload to YouTube. Upload visibility is hard-locked to **Private**; never Public or Unlisted. No scheduled/public publishing.
- If automated QC fails, continue bounded automatic repair/re-render cycles; stop and report only if a real blocker prevents safe completion (e.g. source audio cannot be fetched/verified, no sentence-safe excerpt, unavailable renderer/dependency, or required credential missing for upload). Never silently replace the user's narration.
- Preserve original Shaurya audio byte-for-byte and keep the Bear–Elephant source untouched. Render remains CPU-only 2D, 1280x720/24fps for this SYA v1 job; no Blender/heavy 3D, paid service, new credentials, tunnels, or private RME modifications.

**Approval model:** AUTO_BUILD_AND_RENDER=true; AUTO_INTERNAL_QC_AND_RETRY=true; USER_FINAL_VIDEO_APPROVAL_REQUIRED=true; YOUTUBE_UPLOAD_APPROVAL_REQUIRED=true; YOUTUBE_VISIBILITY=private.


## Shaurya 45s autonomous builder — implementation snapshot — 2026-12-21

### IMPLEMENTED in repository
- Added tools/sya/build_shaurya_45s.py: verifies the immutable 6,494,385-byte narration by SHA-256; runs Hindi Whisper CPU transcription; selects only a complete-sentence 30–60s excerpt containing Shaurya Bhawan topic evidence; preserves source audio; generates six original vector scenes with continuous 2D zoom motion; creates transcript-timed Hindi captions; renders 1280×720/24fps H.264/AAC; writes excerpt and final QC receipts.
- Added .github/workflows/sya-shaurya-45s-auto.yml: GitHub-hosted CPU runner; free dependencies; pinned Whisper/CTranslate2/Pillow versions; source verification; Python syntax + unit tests; automatic render/QC; 14-day final-review artifact. Triggered on push to the registered builder/workflow paths and supports manual workflow_dispatch.
- Added tests/sya/test_shaurya45.py for sentence-safe excerpt selection, topic-evidence requirement, incomplete-sentence rejection and SRT timestamp formatting.
- Workflow intentionally does not upload to YouTube. Final video approval remains required before the separate Private-only upload stage.

### REUSE / boundaries
- Reuses the registered Shaurya Release narration and SHA; original MP3 is read-only.
- Reuses FFmpeg/FFprobe and Noto Devanagari; 2D vector motion only. Does not invoke the existing 27-block 1920×1080/30fps Blender-capable workflow, does not modify private RME, and does not call paid APIs or OmniRoute.

### Commit evidence
- Approval policy/register updates: ab01a9ab997874375f1b1e7ce107d888ef1850f5; cb3f778b57e86737a615fe244eb604b93e1434d4; c60dd81465de4ebc15e5a6865c6cbd22f90962c0.
- Builder and workflow commits include a580e73a4c6e3feaa096f3a0703161b59b021e37, d41d811eb86f3beea908bdcf7eddf18d03667c05, 26e5c998a1ff3ef36b016aebb5fc777b34e05331, 0ee6a6036d781aea0cf293fc89d071a18deeace7, 8c908035743039c1c48631fafabda51816dc516e, c6d1fd07939f78283e1c911c10f34e5d680f364c, c8c4056987f5e0c346d72cee8ddea0f6d2b2ef19, a3567c6e923bfd1f1179323716ddb10ea56bbbd9, 82e5fbd2e73f99a6e0292df25886d10cb1842ebf, 4b87e82bf8724de21c9cc04eca2cf0a7ffe7feeb.

### TEST EVIDENCE / current status
- The script, unit tests and workflow are committed and read back from GitHub.
- No GitHub Actions run is visible for the latest push commits through the connected GitHub run lookup. The connector does not expose workflow_dispatch. Therefore Python tests, real transcription, rendering, and final QC have **NOT RUN**; no MP4 has been created and no upload has occurred.
- Next execution: manually open https://github.com/sanskaroot/root-media-cloud/actions/workflows/sya-shaurya-45s-auto.yml and select Run workflow. This is an execution-launch limitation, not a creative approval gate. The workflow then builds automatically; the user is asked only after the final QC-passing video is ready.

**Status:** IMPLEMENTATION COMMITTED / RUNTIME BLOCKED PENDING WORKFLOW LAUNCH / VIDEO NOT YET RENDERED / YOUTUBE UPLOAD NOT RUN.


## Failure diagnosis and repair — 2026-12-21

### Observed failures (from actual GitHub Actions logs)
- First autonomous run 50709378947: immutable Shaurya audio download, size check and SHA-256 verification passed. Python deps/fonts installed. Render step failed at faster-whisper import: CTranslate2 4.4.0 shared library requested executable stack and was rejected by the Ubuntu hosted runner (glibc/kernel hardening). No transcript or MP4 was produced.
- Contract test run 50709522242: 8 existing adapter tests passed; new test module failed to import because the builder imported Pillow at module import time, while this independent contract-test job does not install Pillow.

### FIXES IMPLEMENTED
- Upgraded pinned CTranslate2 to 4.5.0 (fix line for the executable-stack regression); faster-whisper remains pinned 1.1.1.
- Made Pillow imports lazy inside image/render functions so pure excerpt-selection unit tests can import the builder without installing visual dependencies.
- Removed the stale escaped GitHub expression for WHISPER_MODEL; render command now deterministically uses base.
- Contract suite rerun 50719344814: SUCCESS after lazy-import change.

### Current verification
- Autonomous render run 50719344822 is IN_PROGRESS. Checkout/Python setup succeeded; dependency installation is currently running. No success claim until transcript, render, QC, and artifact upload all finish.
- A duplicate push-triggered run 50719350212 was queued while successive workflow edits were committed; do not treat it as the primary evidence.
- Final output remains blocked pending successful run and artifact/QC inspection. YouTube upload remains disabled pending user's final-video approval.


## Follow-up render attempt — 2026-12-21
- Run 50719344822 (run #10) failed because that run checked out the earlier workflow revision that still installed CTranslate2 4.4.0; the log confirms the same executable-stack import failure. This does not test the 4.5.0 correction.
- Updated workflow revision b21a8303ecae1600e08e158d657b14b5cf2ae8c7 pins CTranslate2 4.5.0 and uses --model base. Its autonomous run 50719350212 (run #11) is now IN_PROGRESS at dependency installation. Awaiting its actual logs before declaring the native-library fix verified.
- The contract-test suite run 50719344814 passed after the Pillow lazy-import fix.
- The stale escaped WHISPER_MODEL env entry was removed in subsequent commit d6c50b176b9a5a2e9cce51f9e0201bd6f18af54a; run #11 was already started from the prior workflow revision, but the command itself explicitly passes --model base so the env value is unused.


## CTranslate2 hardened-runner workaround — 2026-12-21
- Run 50719350212 (run #11) confirmed CTranslate2 4.5.0 still requests an executable stack on this hosted runner; render stopped at faster-whisper import. Audio download and SHA check passed; no transcript or MP4 produced.
- Implemented a more direct runner-local workaround in workflow commit c827267598291735f774f8cdb275d8006b7bff37: install patchelf, locate the CTranslate2 shared library under the ephemeral Python site-packages directory, run patchelf --clear-execstack on that library, then perform an explicit `import ctranslate2` smoke check before continuing. This modifies only the disposable GitHub-hosted runner, not the repo or user's machine.
- Removed stale WHISPER_MODEL env expression; model is explicitly passed as base.
- Contract test run 50719344814 is SUCCESS (all adapter contract tests, including Shaurya excerpt tests).
- The patchelf workaround is committed but NOT YET VERIFIED by a new Actions run. Next run must show the CTranslate2 import smoke check passing before the Whisper transcription/render step proceeds. No final MP4 or upload yet.

### Run #12 dependency diagnosis — 2026-12-21
- Actual run 50719510651: patchelf workaround verified; `ctranslate2==4.5.0` import succeeds; all 4 Shaurya excerpt tests pass; original audio download and SHA-256 pass.
- Failure moved forward to `ModuleNotFoundError: No module named 'requests'` from `faster_whisper.utils`; transcription never started, so no MP4/QC/upload.
- Next patch explicitly pins `requests` and adds import smoke tests before execution. Status remains PARTIAL/BLOCKED, not GREEN.
