# Wang Deshun Short — Implementation Report

**Date:** 2026-12-31  
**Status:** PARTIAL — preview pipeline prepared; render not run.

## IMPLEMENTED
- 21-sentence Hindi script and sentence-to-scene storyboard.
- Unique visual direction per sentence, with spoken-keyword highlight lists and custom GSAP/Canvas motion engine.
- Existing Suraj `suraj_v1` Chatterbox LoRA integration through `explainer-engine-v6/voice-clone-modal/clone_client.py`; Edge TTS removed from this production path.
- Locked voice parameters: Hindi, `default` reference voice, exaggeration 0.45, CFG 0.55, temperature 0.65, seed 42; existing broadcast mastering helper at speed 1.08.
- faster-whisper word-level timestamps; the build fails if usable word alignment is not produced.
- Portrait profile 720×1280, 30 fps, H.264/yuv420p, AAC 192 kbps.
- Six Pexels Free-license b-roll candidates declared in asset_manifest.json, with creator/source attribution and illustrative labels.
- Manual preview workflow: .github/workflows/wang-deshun-preview.yml (GitHub Actions workflow ID 474926655).

## INTEGRATED
- Existing Root Media Cloud v7.4 sentence-to-scene standard, Agent.md, root-video skill, HyperFrames, GSAP, FFmpeg, Suraj LoRA Modal client and faster-whisper.
- Project files: script.md, storyboard.md, design.md, credits.md, film.json, asset_manifest.json, build_wang_deshun.py, download_assets.py, wang_engine.js, package.json.

## REUSED
- Existing self-hosted Modal Chatterbox LoRA endpoint and GitHub Actions rendering; no Modal Model API, no Remotion, no laptop render. Endpoint call has not yet been run.

## TEST EVIDENCE
- GitHub read-back verified 21 scenes and unique scene IDs, builder preview mode (first 10 scenes), project files, workflow definition and workflow state active.
- No Actions workflow run was dispatched. No MP4, downloaded media, ffprobe report, motion QC or SHA-256 evidence exists yet.
- Static/runtime code execution has not been completed; manual preview workflow is the next execution step.

## SECURITY & EXECUTION-BOUNDARY
- No secrets read or written; workflow references only existing `MODAL_VOICE_URL` and `MODAL_VOICE_API_KEY` GitHub secrets. No new credentials were created. No endpoint request was made, so no usage charge was triggered by this update. No YouTube upload/publication/schedule; no destructive changes or release deletion.
- The workflow is manual-only. Full render requires the user's approval after the 20–30 second preview.
- Authentic Wang Deshun images in Beijing Daily/China News articles were not downloaded because no open reuse licence was verified. Stock clips are clearly labelled illustrative and are not represented as Wang.

## BLOCKERS
1. Confirm the existing Modal endpoint and both GitHub secret names are configured and usable; missing values now fail closed with no alternate voice fallback.
2. User must manually start the preview workflow from GitHub Actions; this connection supports workflow read-back but not workflow dispatch.
3. Authentic subject photos/video require written permission or a verifiable reuse licence.
4. Full render remains gated on preview approval.

## LINKS
- Production folder: https://github.com/sanskaroot/root-media-cloud/tree/feat/wang-deshun-short-20261231/videos/wang-deshun-biography
- Workflow: https://github.com/sanskaroot/root-media-cloud/actions/workflows/wang-deshun-preview.yml
- Register: https://github.com/sanskaroot/root-media-cloud/blob/main/register/WANG_DESHUN_BIOGRAPHY_SHORT_20261231.md

## Voice integration update — 2026-12-31
- Replaced Edge TTS calls with the repository's existing Modal client and the locked `suraj_v1` LoRA benchmark parameters.
- No workflow run, Modal request, audio generation, or MP4 render has occurred yet. This is integration evidence only, not runtime voice proof.


## Asset-first download phase — 2026-12-31

### IMPLEMENTED
- Added manual-only `.github/workflows/wang-deshun-assets.yml` to download the six approved Pexels contextual clips separately from narration/render.
- Hardened `download_assets.py` with network/extractor retries, a 45-second socket timeout, sequential fragment download, non-empty MP4 checks, ffprobe video-stream validation, and an asset inventory containing creator/source/license label, byte size and media probe details.
- Asset workflow publishes `wang-deshun-assets.zip`, `asset_inventory.json` and its SHA-256 directly to GitHub Release `wang-deshun-assets`. It does not upload Actions artifacts.
- Updated preview workflow to retrieve the already verified Release ZIP and assert that all six MP4s plus the inventory exist before it reaches the Modal voice step.

### INTEGRATED / REUSED
- Reuses the six Pexels Free License candidates already recorded in `asset_manifest.json`; no new paid service, API key, or credential.
- The separate asset phase does not call Modal, so asset acquisition can be completed and diagnosed independently of LoRA voice generation.

### TEST EVIDENCE
- GitHub read-back verified the new asset workflow, hardened downloader, and preview workflow dependency on the asset Release.
- **Not yet runtime-tested:** no Actions run was started; no assets have been confirmed downloaded; no ffprobe inventory or ZIP checksum exists yet.

### SECURITY & EXECUTION-BOUNDARY
- Manual dispatch only; repository contents write permission is used only to publish the Release assets. No Actions artifact upload, no YouTube upload, no secret access, no paid fallback.
- Pexels clips remain clearly identified as illustrative stock, not Wang Deshun archival footage.

### SHA
- Downloader implementation commit: `64ea03d45cf88198bb0619736e2c9bf074d9c500`
- Asset workflow commit: `5d5bb9657f69a5f5c487aca1748cd84b47d96e43`
- Preview dependency commit: `a8d1841fee8410269a86c2a8dad1993d89740ddc`

### BLOCKERS
- Manually run the asset download workflow. This GitHub connection cannot dispatch Actions. If it succeeds, six verified clips will be in the `wang-deshun-assets` Release and the preview workflow can be run separately.

**STATUS: PARTIAL** — code and release path implemented; actual asset downloads are pending workflow execution.
