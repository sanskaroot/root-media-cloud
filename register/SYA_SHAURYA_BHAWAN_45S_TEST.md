# SYA First Vertical Slice — Shaurya Bhawan (45 seconds)

**Register-first brief — 2026-12-21**  
**Repository:** `sanskaroot/root-media-cloud`  
**Job ID:** `sya-shaurya-bhawan-45s-01`  
**Status:** TOPIC SELECTED / AUTO-BUILD AUTHORIZED / FINAL VIDEO APPROVAL REQUIRED

## 1. Topic and target
- Topic: **Shaurya Bhawan — Indian Army's new headquarters**
- Language: Hindi
- Target duration: 45 seconds (acceptable 30–60 seconds)
- Frame: 1280×720, 24fps, H.264/AAC, CPU-only, one worker.
- Publishing: YouTube **Private only** after final QC and human approval.
- Creative direction: concise Hindi mini-documentary, premium 2D motion graphics, factual and respectful.

## 2. Existing user-owned narration constraint
- Preferred source: GitHub Release `Shaurya`, asset `shaurya.audio.mp3`.
- Exact source size: 6,494,385 bytes.
- SHA-256: `384ffb1ff5a24b1ae629c9abd18da1c7e188ecb8028b51fdfd806ac4dd4d5469`.
- Full source duration previously verified: 268.458667 seconds.
- Preserve the original release asset byte-for-byte. Any trim, denoise, normalize or excerpt must be a separate derived file with its own SHA-256.
- The first 45-second selection must be based on actual Hindi transcript and complete sentence boundaries; never hard-cut at 45.000s if it cuts a word/sentence. If no coherent 30–60s excerpt exists, stop and request a new narration decision rather than silently replacing the voice.
- The old Bear–Elephant recording and its assets are out of scope and must not be touched.
- Piper/edge-tts adapter remains available for a future topic where no user narration is supplied; do not replace the selected Shaurya voice in this test.

## 3. Research facts (approved source set for draft)
Use only facts confirmed by the Indian Army's 1 Dec 2026 announcement as relayed in PTI reporting:
- Dedicated to the Indian Army by COAS General Dhiraj Seth on 1 December 2026.
- Eight-storey complex spread across 40 acres, near Manekshaw Centre in Delhi Cantonment.
- Interconnected East and West Wings around a central circular structure inspired by the Ashoka Chakra.
- Smart and GRIHA-compliant green building; energy efficiency, renewable energy, rainwater harvesting and modern waste/sewage management.
- Office space for approximately 5,500 personnel; multiple directorates brought under one roof.
- Avoid unsupported operational/security details, exact architectural reconstruction, invented building interiors, costs, or claims about military capability.

Sources:
- Indian Army announcement quoted by PTI/The Tribune: https://www.tribuneindia.com/news/shaurya-bhawan-indian-armys-new-40-acre-headquarters-dedicated-to-the-force/
- ThePrint PTI report: https://theprint.in/india/shaurya-bhawan-new-sprawling-complex-of-army-hq-dedicated-to-the-force/3115728/

## 4. Draft 45-second outline (not yet approved)
| Time | Story beat | Visual treatment |
|---|---|---|
| 0–5s | Hook: Indian Army headquarters enters a new chapter | Fast map-to-title reveal; moving gold line; kinetic Hindi title |
| 5–12s | Shaurya Bhawan dedicated on 1 Dec 2026 | Date lockup; original symbolic building silhouette; no real-building claim |
| 12–20s | 40 acres, eight storeys, Delhi Cantonment | Animated 40-acre footprint motif and eight-layer stack; camera push |
| 20–29s | East and West Wings around Ashoka-Chakra-inspired centre | Two 2D wings animate inward around a circular radial motif |
| 29–37s | Green, smart, future-ready design | Energy, rainwater and green-building icons animate with concise labels |
| 37–45s | Approx. 5,500 personnel; directorates under one roof | Network nodes converge into one hub; strong patriotic close |

## 5. Visual and audio implementation
- Use original SVG/vector assets and HyperFrames + GSAP for visible 2D movement; FFmpeg for finishing, audio mux and QC.
- AI-generated stills may be smoke-tested only in private-test mode. Pollinations wordmark and commercial model rights are unresolved, so those images are not approved for the uploaded master. The default master uses original vector visuals until image rights are resolved.
- No Blender, no heavy 3D, no paid image/TTS API.
- Use the selected original user narration, transcript-driven timing and sentence-safe excerpt. Piper/edge-tts are not substituted in this job.
- Human review gates: approve narration excerpt/transcript, script/story outline, and visual plan before final render/upload.

## 6. Execution gates
1. Download exact source asset and verify size/SHA.
2. Run the existing registered Hindi transcription/word-timing lane; choose a coherent 30–60 second sentence-safe excerpt.
3. Prepare the Hindi script/caption draft against the actual transcript; verify every factual claim against the source set.
4. Obtain human approval for script/outline and visual plan.
5. Render CPU-only 2D motion video; no still-image slideshow.
6. FFprobe QC: duration, 1280×720, 24fps, H.264/AAC, audio presence, A/V sync, black/freeze scan, loudness/peak, output SHA-256.
7. Obtain final video approval.
8. Reuse existing idempotent uploader with `privacyStatus=private`; verify returned YouTube video ID and processing status. Never public/unlisted.

## 7. Current blockers
- Need an actual Hindi transcript/word-timing run to select the right 30–60 second excerpt; do not guess the voice segment.
- Outline and visual plan are drafts, not user-approved.
- Live OmniRoute generation cannot use the local `127.0.0.1:20128` address from GitHub-hosted Actions; no unapproved tunnel is permitted.
- AI image rights/watermark are unresolved; use original vectors in the master.
- YouTube OAuth secret presence cannot be inspected through the connected GitHub API.
- The GitHub connector does not expose workflow_dispatch; the hosted job must be launched from GitHub Actions UI.

**Acceptance status:** NOT RUN. This file registers the first topic and gates; it does not claim a rendered or uploaded video.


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

Record run #12: CTranslate2 import now succeeds after runner-local patchelf workaround; all 4 Shaurya excerpt tests pass; immutable audio download and SHA-256 verification pass. New failure is `ModuleNotFoundError: No module named 'requests'` while importing faster_whisper.utils. No transcript, excerpt, render, QC artifact, or YouTube upload. Next fix: explicitly install and pin requests in hosted dependency set, add import smoke test for requests/faster_whisper, then rerun. Run URL: https://github.com/sanskaroot/root-media-cloud/actions/runs/50719510651.


## SYA Shaurya run #14 — PyAV compatibility diagnosis — 2026-12-21
- Run `50724065360` checked out main commit `b832c34126f66264c70e3b21cf10ec648c4bcd99`. The earlier missing-`requests` defect was already fixed in that commit: requests and faster-whisper import smoke checks passed, source audio download/SHA passed, and execution reached real transcription.
- Exact new failure: `TypeError: open() got an unexpected keyword argument 'metadata_errors'` from `faster_whisper/audio.py` calling `av.open(..., metadata_errors="ignore")`.
- Root cause: resolver installed PyAV `av==19.1.0`; PyAV 19 removed the `metadata_errors` argument, while released faster-whisper 1.1.1 still passes it. Upstream faster-whisper issue #1589 and related issue #1738 document the incompatibility and the `av<19` workaround.
- Next correction: explicitly pin PyAV to `av==18.1.1` (below 19) and add an actual audio-decode smoke test before invoking Whisper. Keep CTranslate2 4.5.0 + runner-local patchelf and requests pin. Do not claim transcription/render until a fresh run proves it.
- Run #14 URL: https://github.com/sanskaroot/root-media-cloud/actions/runs/50724065360. No transcript, excerpt, MP4, QC artifact, or YouTube upload was produced.


## SYA Shaurya run #16 — excerpt selection blocker — 2026-12-21
- Run `50833695314` verified PyAV 18.1.1 audio decoding and progressed through real Hindi Whisper transcription. The earlier CTranslate2, requests, and PyAV dependency failures are now passed in this run.
- Exact terminal exception: `RuntimeError: No complete-sentence Hindi narration excerpt between 30 and 60 seconds. No audio was altered.` Raised by `choose_excerpt(segments)` in `tools/sya/build_shaurya_45s.py:48`.
- This is now a transcript/selection logic blocker, not an environment/package failure. Current selector requires Whisper segment text to end with explicit Hindi/ASCII sentence punctuation and requires an exact topic keyword in the same 30–60 second joined window. We do not yet have the emitted transcript artifact from the failed run, so we must not guess whether the cause is punctuation segmentation, transcript wording/topic evidence, or both.
- Next diagnostic correction: preserve/upload `output/transcript.json` and source probe even when render fails; set the artifact step to `if: always()` and non-fatal missing files. Then inspect actual transcript and repair sentence grouping/topic evidence against evidence. Do not weaken the complete-sentence or topic-evidence safety gate by blindly taking the first 45 seconds.
- Run #16: https://github.com/sanskaroot/root-media-cloud/actions/runs/50833695314. No excerpt WAV, MP4, final QC, or YouTube upload was produced.
