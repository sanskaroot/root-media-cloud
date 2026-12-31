# Wang Deshun Hindi Short — End-to-End Process History & Mistake-Prevention Register

**Project:** Root Media Cloud / Sanskaroot Kids  
**Production branch:** `feat/wang-deshun-short-20261231`  
**Dispatch workflow:** `.github/workflows/wang-deshun-preview.yml` on `main`  
**Canonical asset Release:** [Wang sung / wang-deshun-complete-assets](https://github.com/sanskaroot/root-media-cloud/releases/tag/wang-deshun-complete-assets)  
**Current state:** PARTIAL — source fixes and dependency pins committed/read back; fresh workflow execution, preview render, QC and publication still pending.

This is the durable chronological record from the initial brief to the current state. It deliberately separates source-level/static evidence from actual runtime evidence. Do not rewrite history to make an unverified step appear successful.

---

## 1. User brief and locked requirements

- Create a Hindi short biography of Wang Deshun.
- Use the user's existing Hindi Voice Clone Benchmark v3 / Modal LoRA identity `suraj_v1`; do not substitute Edge TTS or another voice.
- Motion graphics and on-screen emphasis must follow the spoken sentence/word, not generic unrelated overlays.
- Use original Wang Deshun footage as primary coverage where available and legally usable. Pexels footage is secondary illustrative B-roll only and must not be represented as Wang.
- Use only free-first existing infrastructure and already available assets. No new paid API, credits, subscriptions, credentials or surprise billing.
- Keep voice and asset provenance; do not read or expose secret values.
- Keep final video in GitHub Release, not Actions Artifact. Do not delete source Release assets. No public YouTube upload.
- Preview is a review output; full production should follow only after preview quality approval.
- Output profile in the current short workflow is portrait 720×1280, 30 fps, H.264, yuv420p, AAC; preview QC currently checks 20–30 seconds. Do not silently change this profile.

## 2. Chronological history and lessons

### A. Initial research and production registration
- Initial research corrected key biography claims: runway debut was in 2015 at age 79; pilot licence was in 2021 at age 85. The Reebok claim was excluded while unverified.
- The production was registered before implementation. Initial registration commit: `979a5c09edb912ecd8470658085459e9e37be46e`.
- Storyboard/voice/render/MP4 were not yet made at that registration point.
- **Lesson:** factual claims must be checked before script lock. Do not include viral claims merely because they are widely repeated.

### B. Asset workflow and Release discovery correction
- An earlier workflow/file name `wang-deshun-assets.yml` was referred to, but read-back showed that workflow did not exist. The prior claim/link was wrong. Do not rely on remembered filenames or assumed workflow existence.
- The user explicitly required assets to be downloaded and verified before voice/render, and permanent video delivery through GitHub Release rather than Actions Artifacts.
- A separate expected tag `wang-deshun-assets` returned 404. This was the wrong tag, not proof that assets were absent.
- The correct existing Release is tag `wang-deshun-complete-assets`, title `Wang sung`. Read-only Release metadata confirmed these seven uploaded MP4s:
  1. `12361683_720_1280_30fps.mp4`
  2. `5087844-sd_960_540_25fps.mp4`
  3. `6023225-sd_640_360_25fps.mp4`
  4. `9511841-sd_960_506_25fps.mp4`
  5. `9512139-sd_960_540_25fps.mp4`
  6. `9568970-sd_426_226_25fps.mp4`
  7. Primary Wang source: `videoplayback.2.mp4`
- The preview workflow was corrected to download six Pexels clips from this exact Release, map them to semantic names (study/gym/horse/motorcycle/runway/plane_takeoff), ffprobe them, write provenance inventory, and separately retrieve the raw Wang source. No second upload is needed.
- **Lesson:** before any download or render, verify exact Release tag, asset names, sizes, and provenance from GitHub API. Never infer a tag from a title or prior conversation. A 404 for one guessed tag must not be reported as missing assets until all known Release tags are checked.

### C. Initial workflow and source integration
- The preview workflow was made manual-dispatch on `main` and checks out the production feature branch. It reuses existing Release assets, creates 21 raw-footage cuts, installs motion dependencies, builds narration/alignment, renders with HyperFrames, muxes audio with FFmpeg, performs strict QC, and publishes MP4/QC/SHA to a GitHub Release.
- The intended render route is existing 2D motion/HyperFrames + FFmpeg; do not replace with a slideshow or add a heavy local Blender render.
- An inventory-writer newline issue was corrected (JSON file must end with a real newline, not literal backslash-n): main workflow commit `1bc55d51a60da662122c422bfdd79835906d6da1`.
- **Lesson:** workflow source must be read back from the exact branch and exact file path after each write. Check generated JSON with a parser, not visual inspection alone.

### D. Voice HTTP 500 — root cause and correction
- First preview attempt reached the Modal endpoint but narration failed with HTTP 500. The Release footage was retrieved and 21 cuts were prepared before this failure.
- Source contract inspection showed the server loads the `suraj_v1` LoRA separately from `/voices/lora/suraj_v1`; the API `voice_name` parameter selects a reference WAV under `/voices/<voice_name>.wav`. Setup documentation registers the reference at `/voices/default.wav`.
- The builder had incorrectly used `voice_name="suraj_v1"`, conflating the LoRA identity with the reference WAV selector.
- Corrected builder to use `voice_name="default"` while preserving the loaded `suraj_v1` LoRA identity and all Benchmark v3 parameters. This was a source-contract inference; existence of the deployed `/voices/default.wav` was not directly inspected. The subsequent Actions run later proved endpoint synthesis succeeded with this correction.
- Removed the unspoken scene highlight `कंडक्टर` from `s04_early_work`.
- Static integrity check: normalized `script.md` narration equals concatenated `film.json` narration across all 21 scenes; 996 characters on each side; all 21 scenes non-empty.
- Builder commit `68ce2b6267781ea44bbaa8404676465658d3d207`; scene correction commit `d510fbdc89c11cfd68c2428c25443244d0d6a235`; builder blob `6a49a140ebc6d336bf5477afcfa0d56043444abd`; film blob `b602ec5728e5e323df19ce90b57ba25d36aee457`.
- **Lesson:** keep the LoRA adapter identifier and reference WAV selector as distinct fields. Confirm both against the server implementation and deployment contract. Do not assume a successful source change means the referenced server file exists; require a live synthesis test. Narration, scene text, highlights and motion cues must reconcile word-for-word.

### E. Preview workflow run #11 — first failure and retry
- Workflow run ID: `52859920446`; URL: https://github.com/sanskaroot/root-media-cloud/actions/runs/52859920446
- Run attempt 1 failed during Modal voice generation with HTTP 500.
- Failed job was retried. Attempt 2 used the corrected builder and completed asset retrieval and voice synthesis.
- Runtime evidence from attempt 2 / job `163642600786`:
  - Six Pexels Release MP4s downloaded and cuts prepared.
  - Primary `videoplayback.2.mp4` downloaded and 21 cuts created.
  - Voice Clone v3 returned `voice_raw.wav` duration 36.32 seconds, 24 kHz mono.
  - Existing mastering chain created `voice_mastered.wav`, duration 30.90 seconds.
  - Whisper word-level timestamp extraction then failed before HyperFrames render.
- Exact exception:
  `TypeError: open() got an unexpected keyword argument 'metadata_errors'`
  at faster-whisper calling `av.open(..., metadata_errors="ignore")`.
- No HyperFrames render, mux, final MP4, strict decode or output QC occurred in this run.
- **Lesson:** a retry is not a fix. Read complete logs, isolate the first failing stage, identify package versions/API contracts, patch the cause, and only then start a new run. Never report video rendering as started when failure occurred in alignment.

### F. Whisper/PyAV compatibility correction — current fix
- Root cause: CI used unpinned `faster-whisper`; resolver installed PyAV 19.x, which removed the `metadata_errors` argument still passed by faster-whisper 1.2.1.
- Registered and implemented exact pins: `faster-whisper==1.2.1` and `av==18.1.1`.
- Updated the real manual-dispatch workflow on `main` and the production feature branch workflow. Existing model, Hindi language, word timestamps, VAD, voice generation, asset flow, HyperFrames, FFmpeg and QC logic were not changed.
- Main workflow commit: `c35a6670125e9b2a2de5e7218317f5a403b9eb05`; main workflow blob: `0863cb8b0deb944e89df57ed84bb390b7944f437`.
- Feature workflow commit: `d3c23edfe183f1f6361c2665a48c23b456a4f045`; feature workflow blob: `6ddb494473e7e71a885ac954ed4a7c9c97766723`.
- Both files were read back from GitHub and exact pins confirmed.
- This is source-level verification only. No fresh hosted install/transcription run has yet confirmed the pin in Actions.
- **Critical dispatch detail:** the existing failed run was created from an earlier main commit and its old workflow definition. Retrying it may reuse that old workflow revision. A fresh manual dispatch from the updated `main` workflow is required. The connected GitHub tool can rerun failed jobs but does not expose workflow dispatch. Do not rerun run `52859920446` as a substitute for fresh dispatch.

## 3. Voice and narration lock

- Use the existing Modal Voice Clone Benchmark v3 client and `suraj_v1` LoRA.
- API reference selector: `voice_name="default"`; this is not the LoRA identity.
- Locked generation settings: Hindi `language_id="hi"`, seed 42, exaggeration 0.45, cfg_weight 0.55, temperature 0.65, speed 1.08.
- Use the exact `master_broadcast_voice` chain from `explainer-engine-v6/voice-clone-modal/clone_client.py`, target -14.5 LUFS, LRA 4, TP -2.
- Existing secret names only: `MODAL_VOICE_URL`, `MODAL_VOICE_API_KEY`. Never print, read, copy or change secret values. No Edge TTS fallback.
- Full script and all 21 scene texts must remain aligned. Preview mode intentionally synthesizes the first 10 scenes only; full run must not use `--preview`.

## 4. Asset and render lock

- Reuse the seven files already in Release tag `wang-deshun-complete-assets`; six Pexels clips are secondary illustrative B-roll; raw Wang source is primary.
- Verify every expected file exists, has non-trivial size, and ffprobe reports a video stream before synthesis/render.
- Keep provenance inventory and attribution. Never label stock footage as Wang Deshun.
- Build 21 cuts from the raw source; scene-to-cut editorial suitability must be checked, not inferred solely from cut count.
- Preview workflow uses portrait 720×1280, 30 fps, H.264, yuv420p and AAC 192 kbps; preview duration gate 20–30 seconds.
- HyperFrames lint and render, FFmpeg audio mux, FFprobe profile checks, full FFmpeg decode, motion checks, SHA-256, then GitHub Release publication.
- Publish only the preview MP4 plus QC JSON and SHA file to the preview Release. Do not use Actions Artifacts as the final delivery destination.

## 5. Mandatory mistake-prevention checklist — before every future run

1. **REGISTER FIRST:** add the intended change, exact file, reason, risk, and acceptance gate to both `REGISTER.md` and this production register before implementation.
2. **Branch/commit gate:** read the workflow from `main`; read the builder/assets/film files from the exact production branch. Record their current blob SHAs. Confirm the workflow checks out the intended branch.
3. **Release gate:** verify the exact Release tag `wang-deshun-complete-assets` and all seven exact MP4 asset names. Never create a duplicate Release or ask the user to upload the existing assets again.
4. **Dependency gate:** no unpinned ML/media packages in CI. Pin mutually compatible versions. Record `pip freeze` or `pip show` versions in Actions logs before inference. Specifically retain faster-whisper 1.2.1 with PyAV 18.1.1 until a newer tested compatible pair is deliberately registered.
5. **Voice contract gate:** verify API selector `default` vs LoRA identity `suraj_v1`; preserve locked v3 parameters and broadcast mastering. Do not access secret values.
6. **Text integrity gate:** compare the full script with all scene narration; ensure every highlight word actually occurs in that scene's narration. Validate JSON with a parser.
7. **Runtime stage gates:** log and verify, in order: assets downloaded/ffprobed → raw cuts prepared → Voice Clone raw audio → mastered audio → Whisper word timestamps → HyperFrames lint → HyperFrames render → FFmpeg mux → FFprobe profile → full decode → motion QC → SHA-256 → Release upload.
8. **No blind retry:** after failure, inspect logs for the first failing stage and exact exception. A retry is permitted only after a relevant code/dependency/config fix has been committed and read back.
9. **Fresh workflow rule:** if the workflow definition on `main` changed, use a fresh manual dispatch. Do not assume a rerun of an old workflow run consumes the latest workflow file.
10. **Evidence rule:** label checks as STATIC / SOURCE READ-BACK / RUNTIME. Do not claim endpoint, audio, render, QC or publication passed without corresponding Actions logs or Release read-back.
11. **No scope creep:** no new paid API, credits, subscription, credentials, Modal deployment, public YouTube upload or destructive Release mutation without explicit user approval.
12. **After every stage:** update this log and `REGISTER.md` with exact commit, blob SHA, run/job ID, stage result and blocker. Preserve failures as lessons; never delete or silently overwrite them.

## 6. Current status and next action

- **IMPLEMENTED:** Voice reference selector correction; scene highlight correction; PyAV compatibility pins in main and feature workflow.
- **INTEGRATED:** Existing Modal v3 voice, Release assets, raw source cuts, Whisper alignment, HyperFrames/FFmpeg render and QC workflow.
- **REUSED:** Six Pexels clips and primary Wang source already present in the Wang sung Release.
- **TEST EVIDENCE:** Attempt 2 proved Release downloads, 21 cuts, Voice Clone raw audio and mastering. It did not prove Whisper alignment or rendering. GitHub read-back proves exact dependency pins are in both workflow files.
- **SECURITY & EXECUTION-BOUNDARY:** No secret values accessed/changed; no new credentials, paid service, Modal deployment, asset deletion or YouTube upload.
- **BLOCKER:** Fresh manual dispatch of updated `main` workflow is needed. After user starts it, inspect all stages and continue fixing only the first evidenced failure.
- **STATUS: PARTIAL** — not a finished video yet.

## 7. Important commit trail

- Initial production registration: `979a5c09edb912ecd8470658085459e9e37be46e`
- Correct voice reference selector: `68ce2b6267781ea44bbaa8404676465658d3d207`
- Scene 04 highlight correction: `d510fbdc89c11cfd68c2428c25443244d0d6a235`
- Production register evidence update: `9d02e86ea80f4ef023b5c6c3ec17bbd93f7a2801`
- Master register evidence update: `c4a86cc3f71cda24cf173b4180143c456390ab19`
- Pexels inventory newline correction: `1bc55d51a60da662122c422bfdd79835906d6da1`
- Main workflow PyAV pin: `c35a6670125e9b2a2de5e7218317f5a403b9eb05`
- Feature workflow PyAV pin: `d3c23edfe183f1f6361c2665a48c23b456a4f045`
- Main master register dependency record: `481371aeb8c81882a3e12c4122d219979dcaa627`
- Feature master register dependency record: `df21922959a1c13b93aa9206f69a9b2822c85871`
- Production register dependency record: `e19e33082ba3e2f60d17a50f35b249f29c06e889`

**This document is the canonical retrospective and prevention checklist. Append new verified events; do not replace earlier failure history.**


### Wang Deshun audio fade + final-speed timing — implementation and source read-back — 2026-12-31
- **IMPLEMENTED:** `videos/wang-deshun-biography/build_wang_deshun.py` replaces the zero-origin 18 ms fade-out with `areverse,afade=t=in:d=0.018,areverse`, preserving the intended short end fade.
- **IMPLEMENTED:** Each segment now applies the locked `atempo=1.08` before `duration(wav)` is measured. Scene start/end/duration therefore use the same sped-up segment timeline consumed by Whisper. The complete narration then calls `master_broadcast_voice(raw, voice, speed=1.0)`, preventing a second 1.08x speed-up while retaining the existing benchmark EQ, compression and loudness mastering chain.
- **IMPLEMENTED:** Feature-branch `explainer-engine-v6/voice-clone-modal/clone_client.py` now explicitly passes `-ar 48000` to FFmpeg for mastered output, matching the main-branch correction and the WAV sample-rate contract.
- **REUSED:** Existing Voice Clone v3 client, server-loaded `suraj_v1` LoRA, `voice_name=default`, all locked Hindi generation settings, current asset set, Whisper model and render workflow. No fallback voice or new service.
- **TEST EVIDENCE:** Re-fetched both feature-branch source files after writes. Builder blob SHA `652f817a6cb6168602a2500252c805fb79ba99ad` contains the reverse-fade filter, per-segment `atempo=1.08`, mastering speed `1.0`, and Whisper on the mastered `voice` file; the old `afade=t=out:d=0.018` is absent. Clone-client blob SHA `38546112e82e509dfacb6fd3eeb1c7b63f78d8dd` contains `-ar 48000`. This is source read-back only; Python compile, audio regression, hosted Modal synthesis, Whisper word alignment, render and QC have not yet run.
- **COMMITS:** builder `c111e45ff3f914de91ace30d8a3f6076743b2e8b`; feature clone client `47a5e8de8453e673748643163ce7da37e692f4ce`.
- **SECURITY & EXECUTION-BOUNDARY:** No secret values accessed or changed; no new credentials, paid API, Modal deployment, Release mutation/deletion or YouTube upload. No workflow dispatched.
- **BLOCKER:** Fresh preview workflow run is still required to prove the corrected audio is non-silent, Whisper yields real word timestamps, and downstream render/QC succeeds. The connected GitHub toolset still has no workflow-dispatch action.
- **STATUS: PARTIAL** — source fixes committed and read-back verified; runtime validation and preview remain pending.


### Wang Deshun timing review — leading-silence offset correction — 2026-12-31
- **REVIEW FINDING:** The benchmark mastering chain removes leading silence with `silenceremove=start_periods=1`, including the builder's 0.20-second silent intro. Keeping scene cursor at 0.20 would leave a residual offset after the earlier speed correction.
- **IMPLEMENTED:** Set the initial scene cursor to `0.0`; scene 1 now starts at the first audible sample after the mastering chain's leading-silence removal. The 90 ms inter-scene pauses remain in the timeline. This is source-level alignment logic; exact runtime offset must still be checked against Whisper timestamps.
- **TEST EVIDENCE:** Builder read-back blob `e1ea11d3fb7f4bc3c9a61ca7be3a091cfc3c43c5` confirms cursor 0.0, reverse end fade, per-segment atempo 1.08 and master speed 1.0. Commit `8f1ee437d74b689c8dcfed85346dae2c36290b8d`.
- **STATUS:** PARTIAL — source correction committed/read back; audio/Whisper runtime alignment not yet proven.


## Preview run 52868191057 — font lint failure and overlong preview — 2026-12-31
- **RUN/JOB:** GitHub Actions run `52868191057`, job `163666657482`, branch `feat/wang-deshun-short-20261231`.
- **PASSED STAGES:** Source Release assets retrieved; 21 raw cuts prepared; Voice Clone v3 completed; benchmark mastering produced a 33.54-second preview track; Whisper produced 43 real word timestamps.
- **FAILURE:** HyperFrames 0.10.72 lint stopped at `index.html:5:115`: `font_family_without_font_face` for `Noto Sans Devanagari`. Cloud render cannot rely on an OS-installed font. No MP4 render, QC or preview Release upload occurred.
- **INDEPENDENT WORKFLOW DEFECT:** `build_wang_deshun.py --preview` selected 10 scenes, and runtime log measured 33.54 seconds, while the existing QC gate requires 20–30 seconds. The workflow would fail duration QC even after lint was fixed.
- **REGISTERED PREVENTION:** Bundle a local, valid Devanagari WOFF2 font and use an explicit project-local `@font-face`; do not use Google Fonts imports or system-font assumptions. Set preview sample to seven opening scenes, then enforce 20–30 seconds in the builder before Whisper/render. Verify actual measured duration rather than relying only on scene-count estimates.
- **NO REGRESSION:** Keep Suraj Voice Clone Benchmark v3 + server-loaded `suraj_v1` LoRA, current asset Release/tag, source footage, exact word timestamps, motion pipeline, output profile and no-public-upload boundary unchanged.
- **CURRENT STATUS:** PARTIAL. Root causes are runtime-verified; implementation, compile/font checks and a fresh hosted run remain pending. Old run 52868191057 is diagnostic evidence only and must not be rerun as proof.


### Font + preview-duration remediation committed — 2026-12-31
- **COMMIT:** `0e355c433db8698dc22c202349a9c8c6d5b3c8f5` on `feat/wang-deshun-short-20261231`.
- **FONT:** Added official Google Fonts Noto Sans Devanagari variable TTF plus SIL OFL 1.1 license at `videos/wang-deshun-biography/assets/fonts/`; generated HTML uses project-local `@font-face`; workflow fails early if the file is absent.
- **PREVIEW:** Reduced opening sample from 10 scenes to 7; builder enforces the measured mastered voice duration to be 20–30 seconds before word alignment and render.
- **SOURCE READ-BACK:** Builder `f419c0a8f85d0ee1f5dd84ad1010b48016d02c4b`, workflow `be0f45ca301721608a10afa5c21d70c84228e07a`, font `163f04bddc5a96fc523e4080466cac5c588f6594`, OFL `cd2cc5c94b4151933eba6ee508e3975274d6fa07`; storyboard and credits also re-read successfully.
- **PENDING:** Local/CI Python compile, font parsing/glyph verification, fresh hosted voice synthesis for 7 scenes, 20–30s measured duration, HyperFrames lint/render, strict decode/profile/motion QC and preview Release read-back.
- **BOUNDARY:** Existing `suraj_v1` LoRA and all locked settings retained; no secrets read, paid API, new credentials, public YouTube upload, or destructive Release action. Old run `52868191057` remains diagnostic only.
- **STATUS:** PARTIAL — source committed and read back; runtime proof pending.


### Font validation preflight correction — REGISTER FIRST — 2026-12-31
- **REVIEW FINDING:** A post-commit inspection of the new workflow's Python font-header assertion found the byte escape was double-escaped in YAML (`b'\\x00...'`), which would compare literal backslash characters instead of the TrueType magic bytes and falsely reject the valid font.
- **REGISTERED FIX:** Correct the assertion source to Python's single-escaped byte literal `b'\x00\x01\x00\x00'` in both default-branch and feature-branch workflow copies. Keep the header check, minimum-size check, font source and rendering behavior unchanged.
- **GATE:** Re-read both workflow files and verify the exact literal before relying on a new Actions run. This is a workflow-source correction; no render result is claimed.
- **STATUS:** PARTIAL — defect found in preflight review before the new render stage; correction pending.


### Feature workflow Release-tag mismatch — REGISTER FIRST — 2026-12-31
- **OBSERVED RUNTIME:** Run `52870163780` failed at asset retrieval with exact output `release not found`; the feature-branch workflow requested the nonexistent tag `wang-deshun-assets`. Voice synthesis and font validation were not reached. A second push run `52870212164` was cancelled by the shared preview concurrency group while the first run was active.
- **VERIFIED RELEASE:** GitHub API confirms the correct Release is tag `wang-deshun-complete-assets`, title `Wang sung`, containing the six original Pexels files and primary `videoplayback.2.mp4`. The incorrect tag returns 404.
- **ROOT CAUSE:** The feature-branch workflow had drifted from the default-branch workflow: it retained an obsolete ZIP-download step and nonexistent Release tag. The default-branch workflow already contains the correct direct download/mapping for all six original Pexels assets and raw Wang source.
- **REGISTERED FIX:** Replace the feature workflow with the verified default-branch workflow definition, retaining feature-only push paths and manual dispatch, pinned free dependencies, local font validation, and the checkout of `feat/wang-deshun-short-20261231`. Reuse exact files from `wang-deshun-complete-assets`; do not create another asset ZIP or ask the user to upload anything.
- **GATES:** Read back both workflow copies; ensure exact Release tag and six-file mapping; fresh run must prove all six Pexels files + raw source + 21 cuts before voice synthesis; then verify 7-scene 20–30s narration, font lint, render, strict decode, motion QC and preview Release read-back.
- **STATUS AT REGISTRATION:** PARTIAL — mismatch and correct Release inventory verified; workflow synchronization pending. Run `52870163780` is a failed asset-retrieval run, not a render/font test.


### Preview workflow synchronization — correct Wang sung Release retrieval — implementation/read-back — 2026-12-31
- **IMPLEMENTED:** Replaced the stale feature-branch preview workflow with the verified default-branch workflow. It downloads the six exact Pexels MP4 filenames directly from Release tag `wang-deshun-complete-assets` and the primary `videoplayback.2.mp4`; maps the six source filenames to the registered semantic filenames; ffprobes each clip; and creates the inventory. The obsolete nonexistent `wang-deshun-assets` tag/ZIP dependency is removed.
- **IMPLEMENTED:** Both workflow copies retain the feature-only push path filter, manual dispatch, pinned faster-whisper/PyAV versions, local Devanagari font validation, and checkout of the registered feature branch. The Python TrueType signature assertion is now a single-escaped byte literal and was read back on both branches.
- **COMMITS:** Feature workflow sync `57fd84696620fecf73c9fec90c7d6e3f9c258403`; default-branch workflow/font assertion `83bce88de831abd7be64ecad4e7ba539e5c4bbf2`.
- **READ-BACK:** Feature workflow blob `720b61c8574d53a7b69683048b905aed900304bd`, matching main workflow content. GitHub Release API independently confirmed the correct tag/title and all seven expected assets; nonexistent tag returned 404.
- **RUNTIME:** Run `52870163780` failed on the obsolete tag before synthesis. Run `52870331393` was created from the prior workflow revision and is diagnostic only; a corrected fresh push run `52870460251` is queued behind the concurrency group. Do not count either earlier run as validation of the synchronized workflow.
- **PENDING:** Corrected run must prove six asset copies/ffprobe, raw source/21 cuts, seven-scene Voice Clone v3 synthesis, 20–30s duration, Whisper alignment, font validation, HyperFrames lint/render, strict decode, motion QC and Release read-back.
- **STATUS:** PARTIAL — workflow correction committed and source read-back verified; corrected hosted run pending.


## Wang Deshun — remove unnecessary system package installation — REGISTER FIRST — 2026-12-31
- **OBSERVED:** Run `52870460251` remains in workflow step `Install free system tools`. Exact source step invokes `sudo apt-get update` and installs `ffmpeg fonts-noto-core fonts-noto-extra`, then installs pinned Python packages. The repository already packages a licensed local Devanagari TTF and checks it in the render step; `ubuntu-latest` provides FFmpeg/ffprobe. This makes apt repository refresh and system font installation unnecessary overhead and a likely source of the stall.
- **REGISTERED CHANGE:** Replace apt-get/update/install with `command -v ffmpeg`, `command -v ffprobe`, version output, and pinned `faster-whisper==1.2.1` + `av==18.1.1` installation. Preserve the existing Modal Voice Clone Benchmark v3 `suraj_v1` LoRA call. Workflow source currently contains no Azure TTS/API/SDK or alternate speech provider; explicitly verify this remains true.
- **RUN CONTROL:** No cancel-workflow action is exposed by the connected GitHub toolset. The old run may hold the `wang-deshun-short-preview` concurrency group; a new push run may queue until the old run ends. Do not report a new run until its ID/status is observed.
- **ACCEPTANCE:** Fresh workflow must reach asset retrieval (six Pexels + Wang raw source), 21 cuts, Modal LoRA narration, Whisper word timestamps, font validation, HyperFrames lint/render, strict decode/profile/motion QC, SHA-256 and preview Release read-back.
- **SAFETY:** No Azure, paid voice, new credentials, secret-value reads, original Release mutation/deletion, public YouTube upload or full production without user preview approval.
- **STATUS:** PARTIAL — registered before source modification; runtime pending.


### Apt-free runner implementation — read-back verified — 2026-12-31
- **IMPLEMENTED:** Workflow commit `7db04c24a42310edd3eea46b6bcdc06b03e328a4` replaces the stalled apt-get/system-font install with checks for runner-provided FFmpeg/ffprobe and pinned Python transcription dependencies only.
- **SOURCE CHECKS:** Re-fetched workflow blob `480a6ff1102c4da3b74391cbf8b23d5bd9a381bb`; apt-get absent, Azure/Speech SDK absent, alternate TTS absent, Modal Voice Clone v3 preview invocation present, FFmpeg/ffprobe preflight present, Whisper/PyAV pins intact.
- **FRESH RUN:** GitHub Actions run `52872332930` was created by the feature-branch workflow push; state `pending` because existing run `52870460251` still occupies `wang-deshun-short-preview` concurrency group. The old run is not cancelled by available GitHub actions in this connection.
- **NEXT GATE:** Observe old run release/timeout, then prove fresh run advances through asset download, 21 cuts, Modal `suraj_v1` synthesis, Whisper timestamps, render, full decode/QC and Release read-back.
- **STATUS:** PARTIAL — implementation/source checks verified; hosted runtime pending.


## Runtime evidence and apt-free regression — 2026-12-31
- **FAILURE RUN:** `52872332930` failed because FFmpeg is absent on the GitHub `ubuntu-26.04` hosted runner; the first `command -v ffmpeg` exited 1. The failure was caused by our assumption that FFmpeg was preinstalled after removing apt-get. The previous apt-enabled run proves it must be installed.
- **SUCCESS RUN:** `52870460251` completed all steps and published the preview. Evidence: six Pexels videos retrieved; primary raw Wang footage retrieved; 21 cuts generated; Modal voice route invoked via `MODAL_VOICE_URL`/`MODAL_VOICE_API_KEY` without reading secret values; Whisper word alignment produced 92 words; build duration 23.55s / 7 scenes; bundled Noto font 641,944 bytes validated; HyperFrames lint 0 errors/0 warnings; render completed.
- **QC:** 23.566016s, 720x1280 portrait, 30fps, H.264, yuv420p, AAC, full FFmpeg decode passed, mean frame difference 10.158, max static run 0s, all checks true.
- **RELEASE:** `wang-deshun-preview` contains MP4 (7,053,455 bytes), QC JSON and SHA file. SHA-256 `79e1acfbabdbffac2dc5dcbff6f7ba1b0a6120415b616cf1635b33339cec8f05`.
- **FIX REGISTERED:** Reintroduce only FFmpeg installation with quiet apt update and `--no-install-recommends`; do not install Noto system font packages. Preserve Modal Voice Clone v3 and Whisper pins. Azure runner infrastructure label is not Azure TTS.
- **STATUS:** PARTIAL — preview successfully published; later apt-free regression diagnosed; runner correction pending.
undefined

## Maya2 Native v4.0 voice replacement + final render — REGISTER FIRST — 2026-12-31

**User authorization:** Replace the existing Wang Deshun video narration with the newly verified Maya2 Native v4.0 voice. Keep the current video/scene composition, footage, motion graphics, captions and storyboard; do not regenerate visuals or reuse the old narration. User confirmed this is the Wang Deshun Wan 2.2 video and asked for the final MP4 to be published in a GitHub Release.

**Locked voice:** `suraj_maya2`, Maya2 Native v4.0, dedicated endpoint `https://srjsings--sanskaroot-maya2-cloner-maya2cloner-generate.us-east.modal.run`, Hindi `language_id=hi`. Reuse `explainer-engine-v6/voice-clone-modal/clone_client.py`, existing `MODAL_VOICE_API_KEY` secret and `master_broadcast_voice(..., speed=1.0)`. Do not use legacy Chatterbox `MODAL_VOICE_URL`, `suraj_v1`, Azure, Edge TTS, new secrets, or retraining.

**Implementation plan:**
1. Update this project builder's TTS routing to the Maya2 endpoint and exact locked voice ID. Keep the existing scene-by-scene narration, 1.08x segment timing, 90ms inter-scene pauses, mastering, Whisper word-level alignment, HyperFrames/GSAP motion and existing source assets.
2. Update `film.json` voice metadata to Maya2 Native v4.0 / `suraj_maya2`.
3. Add a dedicated final-render GitHub Actions workflow on this feature branch. Reuse the verified `wang-deshun-complete-assets` Release assets, raw source cuts, local font, pinned dependencies and existing rendering path. Render the full composition, not the seven-scene preview.
4. Mux only the newly generated Maya2 narration + existing low-level original ambient bed. The old voice track must not be included in the final mux.
5. Require final audio/video probe, complete FFmpeg decode, 720x1280 portrait, 30fps H.264/yuv420p, AAC, duration bounds, motion cadence, word-alignment count, SHA-256 and QC JSON.
6. Publish final MP4, QC JSON and SHA file directly to new Release tag `wang-deshun-maya2-final`; do not use Actions artifacts and do not delete or overwrite the original source/preview Release.

**Execution boundary:** No public YouTube upload, no source Release deletion, no paid API, no new credentials, and no secret-value logging. Existing visual source and scene design remain unchanged. The workflow is push-triggered only by its own workflow file on the registered feature branch so the connected GitHub integration can start the run; it is not a public/channel upload.

**Acceptance:** GREEN only after a completed/successful Actions run, evidence that Maya2 `suraj_maya2` generated the narration, full-video QC/decode passes, and the exact final MP4 + QC + SHA assets are visible in the new Release. Otherwise report PARTIAL/BLOCKED with the exact failing stage. No success claim from source commits or a queued run alone.

**Initial status:** REGISTERED — implementation and hosted final render pending.


### Maya2 Native v4.0 full final render — runtime/QC/Release verified — 2026-12-31
- **RUN:** GitHub Actions run `52910602522`, completed / success. Run URL: https://github.com/sanskaroot/root-media-cloud/actions/runs/52910602522
- **VOICE:** Logs confirm the dedicated Maya2 Native v4.0 endpoint and locked `suraj_maya2` identity; all 21 narration scenes synthesized. Faster-Whisper produced **232 genuine word-level timestamps**. Final mastered narration duration: **93.36 seconds**. No legacy Chatterbox voice route was used.
- **VISUALS:** Existing Wang Deshun HyperFrames/GSAP composition, source footage and scene design were retained. Full render (not preview) completed: **2,801 frames**, **93.36 seconds**, 720×1280 portrait, 30 fps.
- **QC:** HyperFrames lint/render succeeded. Full FFmpeg decode passed. H.264, yuv420p and AAC checks passed. Motion mean absolute difference **10.833** (threshold ≥5); maximum static run **0 seconds** (limit 4 seconds). All QC checks true.
- **FINAL RELEASE:** https://github.com/sanskaroot/root-media-cloud/releases/tag/wang-deshun-maya2-final
  - `wang-deshun-maya2-final.mp4` — **26,662,770 bytes**
  - `wang-deshun-maya2-final-qc.json` — 322 bytes
  - `wang-deshun-maya2-final.sha256` — 102 bytes
- **SHA-256:** `5e13b656cf2146f22c8cb9a35bcaa5a6b52be12544bdb0ccb5405f9f4e56675b` (matches GitHub Release asset digest).
- **IMPLEMENTED / INTEGRATED:** Existing video visuals retained; old voice omitted from final mux; new Maya2 voice and original ambient bed muxed; full final MP4/QC/SHA uploaded directly to GitHub Release, not Actions artifacts.
- **SECURITY & EXECUTION-BOUNDARY:** Existing secret name only; no secret value exposed. No new credentials, paid services, source Release deletion or YouTube upload.
- **STATUS: GREEN** — full hosted render, audio alignment, video QC/decode and Release asset read-back all passed.
