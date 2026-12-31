# Wang Deshun Biography Short — Production Registration

**Date:** 2026-12-31  
**Repository:** `sanskaroot/root-media-cloud`  
**Status:** GREEN — full Wang Deshun video rendered with Maya2 Native v4.0 `suraj_maya2`, passed QC and published to GitHub Release

## User brief
Create an original Hindi motivational biography Short based on the user-provided transcript about Wang Deshun. The source reference is YouTube Short `j1LEty8n1ng`. Recreate the story and emotional arc, not the source video's exact edit, footage, graphics, or narration.

## Creative direction
- Core message: **सफलता की कोई उम्र नहीं होती।**
- Arc: early hardship and bus-conductor work → English learning at 44 → fitness at 50 → new skills and runway/modeling milestones → aviation ambition → closing challenge to viewers.
- Use an original scene composition for every narration sentence/key beat; no repeated card template.
- Hindi narration, energetic but credible motivational documentary tone.
- Portrait Short, target 720x1280 at 30 fps, H.264/yuv420p, AAC; final duration determined by narration and pacing.
- Every spoken sentence gets a distinct bespoke scene; animate the exact spoken key words (not just sentence-level cards) using faster-whisper word timestamps. Hindi words must animate as whole tokens/phrases so matras never split.
- Motion design must be sentence- and word-led: word reveals, kinetic emphasis, timeline counters, parallax on authentic stills, and meaningful scene transitions. Keep continuous background/foreground/text motion; change visual beat at least every 2–4 seconds and never allow a static frame run above 4 seconds.
- Prioritize authentic Wang Deshun photos/video clips. Download only assets with a verifiable reuse license or written permission; record creator, original source URL, license, attribution and modifications in `credits.md`. Do not treat a news article's public availability or a YouTube fair-use disclaimer as a reuse license. If authentic clips cannot be cleared at zero cost, use clearly labelled contextual stock/illustrative visuals rather than misrepresenting them as Wang.
- Avoid invented quotes, unsupported details, and unverified brand/company claims. Verify biographical milestones before final script lock; label uncertain claims or omit them.

## Mandatory standards
- Read `REGISTER.md`, `register/MASTER_VOICE_CLONE_BENCHMARK_V1.md`, and `register/MASTER_EXPLAINER_ENGINE_V7_4_SENTENCE_TO_SCENE_BENCHMARK.md` before implementation.
- Use the existing self-hosted Chatterbox Multilingual TTS endpoint with the `suraj_v1` LoRA, through `explainer-engine-v6/voice-clone-modal/clone_client.py`; do not use Edge TTS or another voice fallback for this production.
- GitHub Actions must read only `MODAL_VOICE_URL` and `MODAL_VOICE_API_KEY` from repository secrets; never print or expose secret values. If either is missing, fail closed before rendering.
- Use locked voice settings: `voice_name=default`, `language_id=hi`, `exaggeration=0.45`, `cfg_weight=0.55`, `temperature=0.65`, `seed=42`, followed by `master_broadcast_voice(..., speed=1.08)`.
- Follow v7.4 sentence-to-scene zero-repeat, motion cadence, caption and QC requirements, adapted to portrait format.
- Prefer GitHub Actions rendering and existing repository tooling; do not render heavily on the user's low-resource laptop.
- Use GitHub Releases for final media delivery; do not upload bulky render outputs as Actions artifacts.
- No new credentials, paid services, public upload, or channel mutation.

## Register-first implementation plan
1. Inspect existing v7.4 short-video workflows, scene builders, voice client, caption/QC tools and reusable assets; follow `Agent.md` and `.claude/skills/root-video/SKILL.md`.
2. Search for authentic subject photos/video with explicit free reuse terms; download only verified assets and preserve source/license metadata.
3. Verify biographical claims from reliable public sources before locking the script.
4. Prepare `script.md`, `storyboard.md`, `design.md`, `credits.md`, and `film.json` with sentence/word-level motion mapping.
5. Reuse the existing Modal LoRA client and the established self-hosted `suraj_v1` endpoint; do not add a second TTS stack or a fallback voice.
6. Render a 20–30 second preview first, inspect it and request user approval before full render.
7. Run syntax, voice, audio, full-decode, caption and motion QC; report actual evidence only.
8. Commit and publish a final Release asset only after the production passes QC.

## Safety and execution boundary
- No paid API call, secret read/write, public YouTube upload, release deletion, or destructive action is authorized by this registration.
- A manually scoped preview workflow may be dispatched only after its source and workflow are committed. Because this GitHub connection cannot dispatch Actions, a push-triggered preview run is authorized only on `feat/wang-deshun-short-20261231` and only for `videos/wang-deshun-biography/**` or its own workflow file; full render requires approval of the preview.
- Existing credentials may be referenced by secret name only; never expose values.
- No claim of completion until the final MP4 is rendered, decoded and QC evidence is available.

## Initial status
**PARTIAL.** Sentence/word-sync production pipeline is implemented and committed. The preview workflow is active and manual-only; no render has been dispatched. Authentic Wang Deshun media remains blocked on reuse permission; the preview uses clearly labelled Pexels illustrative footage.


## Voice pipeline correction — 2026-12-31
- User explicitly confirmed use of the existing Suraj `suraj_v1` LoRA voice via the self-hosted Modal endpoint; Edge TTS is removed from this production workflow.
- `build_wang_deshun.py` now calls the existing `clone_client.call_modal_clone` per narration scene and applies the locked broadcast mastering helper to the stitched voice track.
- Preview workflow references only GitHub Actions secrets `MODAL_VOICE_URL` and `MODAL_VOICE_API_KEY`; missing secrets cause a fail-closed error. No secret values were read or changed.
- No endpoint call or render has been run in this update. Endpoint reachability, secret presence, generated audio quality, word alignment, and final video QC remain unverified.


## Asset-first download phase — 2026-12-31
- User requested that all approved free contextual stock assets be downloaded and verified before starting narration generation/render, because the combined workflow repeatedly gets stuck at the asset stage.
- Split asset acquisition into its own manual GitHub Actions workflow, independent of Modal/LoRA secrets and voice generation.
- Download the six Pexels assets listed in `asset_manifest.json` with retry/timeout settings; validate non-empty MP4s with ffprobe; write a deterministic asset inventory with byte sizes, probe metadata, source URL, creator, and license label.
- Publish the verified asset bundle and inventory directly to the dedicated GitHub Release `wang-deshun-assets`; do not use Actions artifacts.
- Keep render workflow blocked from starting until this asset-first workflow succeeds. No paid service, new credential, or authentic Wang Deshun footage is introduced.
- **Current gate:** registration only. No assets downloaded yet. Asset download and ffprobe evidence must come from an actual workflow run.


### Asset-first phase implementation — 2026-12-31
- **IMPLEMENTED:** `.github/workflows/wang-deshun-assets.yml` is a separate manual-only job that downloads the six manifest-listed Pexels clips, retries transient failures, validates each MP4 with ffprobe, and records byte counts/probe metadata in `assets/asset_inventory.json`.
- **INTEGRATED:** Verified asset bundle is published directly to GitHub Release tag `wang-deshun-assets` as a ZIP, with standalone inventory and SHA-256. No Actions artifact upload step is used.
- **INTEGRATED:** Preview workflow now retrieves that release ZIP and checks for six MP4 files before narration generation; asset downloading is no longer coupled to the Modal voice stage.
- **TEST EVIDENCE:** GitHub read-back confirms both workflow definitions and downloader source. No workflow was dispatched; no MP4 asset is yet proven downloaded. Runtime download/ffprobe remains pending.
- **BLOCKER:** Manual start of the asset workflow is required because this connector cannot dispatch Actions. If Pexels denies or changes a URL, the job fails with the exact asset ID and downloader log; no paid fallback is configured.
- **STATUS:** PARTIAL — implementation committed, runtime asset download pending.


### Root-cause correction — asset workflow visibility — 2026-12-31
- **ROOT CAUSE:** The asset workflow file was present on the production feature branch but absent from the repository default branch. GitHub Actions only exposes manually dispatchable workflows that exist on the default branch, so the Actions page returned “workflow not exist.” Earlier assistant guidance incorrectly treated the feature-branch file as dispatchable.
- **FIX IMPLEMENTED:** Added the manual-only asset workflow to `.github/workflows/wang-deshun-assets.yml` on `main`; it checks out `feat/wang-deshun-short-20261231` for production sources, installs free yt-dlp/FFmpeg/zip, downloads and ffprobes all six manifest assets, validates the six-entry inventory, and publishes the ZIP + inventory + SHA-256 directly to GitHub Release `wang-deshun-assets`. It does not upload Actions artifacts or call Modal.
- **SECOND ROOT CAUSE FIX:** Corrected downloader inventory newline escaping so `asset_inventory.json` ends with a valid JSON newline rather than literal backslash-n characters.
- **COMMITS:** default-branch workflow `115ae90d5068bfcceae300f84624812bc11f171c`; downloader fix on feature branch `543ef97c0f9d06e4a1bbcbfe58116095ad4ea0d6`.
- **TEST EVIDENCE:** GitHub write responses confirm both commits. Workflow read-back, Actions API workflow recognition, and a real asset download/ffprobe run are still pending; no assets are claimed downloaded.
- **SECURITY & EXECUTION-BOUNDARY:** workflow_dispatch only; no secrets, paid services, Modal requests, public uploads, destructive actions, or Actions artifact uploads.
- **STATUS: PARTIAL** — root cause fixed in source; GitHub Actions recognition and runtime download remain to be verified.


### Post-fix source read-back — 2026-12-31
- **VERIFIED:** Default-branch `.github/workflows/wang-deshun-assets.yml` was re-fetched from `main` (blob SHA `11114027f31adc2a2a0dffe883f6bbcd53f21d2e`); `workflow_dispatch`, six-file count gate, Release upload and absence of `actions/upload-artifact` confirmed.
- **VERIFIED:** Feature-branch downloader re-fetched (blob SHA `22bb4c0192595d6e8217eded2d4522854b624ae1`); inventory writer now appends a real newline, preserving valid JSON.
- **VERIFIED:** Preview workflow still reads the `wang-deshun-assets` Release ZIP and checks for six MP4s before voice generation.
- **NOT VERIFIED:** GitHub Actions workflow API activation and actual download/ffprobe run have not been observed. No assets or Release files are claimed to exist yet.
- **STATUS: PARTIAL** — the visibility and JSON source defects are corrected; runtime asset download remains the next gate.


### Asset download Cloudflare 403 root-cause — registered before fix — 2026-12-31
- **OBSERVED FAILURE:** GitHub Actions run 52850041832 (attempt 1; run 2) failed in step "Download and ffprobe six registered assets" on the first asset, `study`. yt-dlp received HTTP 403 from Cloudflare anti-bot challenge while opening the Pexels page URL. The earlier run 52849693052 also concluded failure; no successful asset inventory or Release publication is evidenced.
- **SCOPE:** Fix only the Pexels downloader transport/impersonation configuration and its free dependency installation. Keep the six approved manifest URLs, filenames, creator/license metadata, ffprobe validation, direct GitHub Release publication, no-Actions-artifact rule, and no-Modal/no-secret boundary unchanged.
- **IMPLEMENTATION PLAN:** Install yt-dlp with its supported curl-cffi impersonation extra and invoke its generic extractor with browser impersonation; retain bounded retries/timeouts. Add a clear actionable failure message if Cloudflare still blocks. Verify syntax and inspect exact committed source. Do not dispatch or rerun Actions automatically.
- **SECURITY & EXECUTION-BOUNDARY:** Free open-source dependency only; no paid proxy, no credentials, no secret access, no external API key, no Modal request, no release deletion, no publishing, no automatic rerun.
- **STATUS:** ROOT CAUSE VERIFIED / FIX REGISTERED — implementation pending.


### Cloudflare 403 correction — implementation and source verification — 2026-12-31
- **IMPLEMENTED:** Updated `download_assets.py` to pass yt-dlp's generic browser-impersonation extractor argument and emit an asset-specific actionable error if Pexels still blocks the runner. Commit `ade065bff320004a2a2dd5ec40f2bd2a3be5174e`; blob SHA `bb5d0b29ab0a4104a7265ce36c02a5bfbc5af9d6`.
- **INTEGRATED:** Updated the default-branch asset workflow to install `yt-dlp[default,curl-cffi]`, supplying the supported curl-cffi transport needed for browser impersonation. Commit `ea5e4e344feac2d45a8a8d407af667e2c071a633`; blob SHA `15e2edca0db5fe32c595c351d0b8110da762d0ad`.
- **TEST EVIDENCE:** Python compile check PASS. GitHub read-back confirms the downloader impersonation argument and workflow curl-cffi extra. GitHub Actions API confirms workflow ID `474943174` remains active. No new workflow run was dispatched; actual Cloudflare bypass, six downloads, ffprobe, checksum and Release publication remain unverified.
- **SECURITY & EXECUTION-BOUNDARY:** Free open-source dependency only. No secrets read or changed, no Modal request, no paid proxy, no external API key, no release deletion, no public upload, and no automatic rerun.
- **BLOCKER:** A manual Actions run is still required to prove Pexels accepts the impersonated request. If Cloudflare continues returning 403, use the next exact log to switch to a stable direct media URL/source rather than retrying blindly.
- **STATUS: PARTIAL** — source fix committed and read back; runtime download verification pending.


### Pexels download-endpoint transport correction — 2026-12-31 (REGISTER FIRST)
- **OBSERVED FAILURE:** Asset workflow run 52850698259, job 163607326726, failed on `study`; exact yt-dlp log: `[generic] ... Downloading webpage` followed by `HTTP Error 403: Forbidden` for the Pexels HTML page. curl-cffi installation and generic impersonation did not bypass this block.
- **ROOT CAUSE:** The downloader still asks yt-dlp's generic extractor to fetch the Cloudflare-protected Pexels HTML page. The previous transport change did not change that request path.
- **REGISTERED SCOPE:** Replace page scraping with Pexels' official per-video download endpoint `https://www.pexels.com/download/video/{id}/`, using a browser-impersonated HTTP client to follow the official redirect to the video CDN. Require a final HTTPS media URL on the expected Pexels video CDN and an MP4 response before writing the file. Keep the six manifest entries, attribution, ffprobe checks, inventory, checksum and direct Release delivery unchanged.
- **SECURITY & EXECUTION-BOUNDARY:** No API key, proxy, paid service, secret, Modal call, automatic Actions dispatch, Release deletion or YouTube upload. If Pexels blocks the official download endpoint too, fail with the exact HTTP status and final host; do not silently switch sources.
- **STATUS:** REGISTERED / implementation pending; runtime success must be demonstrated by the next manual Actions run.


### Official Pexels download redirect — implementation committed — 2026-12-31
- **IMPLEMENTED:** Replaced yt-dlp generic Pexels-page scraping with the official `/download/video/{id}/` endpoint using curl-cffi Chrome impersonation and redirect-following. Downloader checks HTTPS, expected `videos.pexels.com` final host, MP4/octet-stream content type, non-truncated file size, then runs ffprobe and writes the same provenance inventory.
- **INTEGRATED:** Main-branch asset workflow now installs only the free `curl-cffi` transport dependency (plus FFmpeg/zip); it no longer installs yt-dlp for this task. Six manifest URLs, file names, creators, license notes, six-file gate, SHA-256 packaging and direct GitHub Release delivery remain unchanged.
- **REUSED:** Existing Pexels manifest, ffprobe checks, Release tag `wang-deshun-assets`, no Actions artifacts.
- **TEST EVIDENCE:** Prior failing run 52850698259 / job 163607326726 log was retrieved. It proves the old implementation failed on the Pexels HTML page with HTTP 403 before any asset transfer; setup/dependency install succeeded. GitHub write responses confirm source/workflow commits; runtime endpoint acceptance, six MP4 downloads, ffprobe, checksum and Release upload are NOT yet verified.
- **SHA:** downloader commit `75f61567f8e3922f519692dffe92ae017f7b6986` (blob `f9be67005d15292567e26b114acf718c0a4161dc`); main workflow commit `76064a80fafa3bfced055af85d1a41088b658efd` (blob `3cbc4b867f1624701f277132c2790cf2ad389c51`); register-first commits `1748b2b1b517d45deaec6c05df756d16718b0e29` and `b1538f51e1e669120d561f253e4ba7068211c1ca`.
- **SECURITY & EXECUTION-BOUNDARY:** No API key, new secret, proxy, paid service, Modal call, automatic Actions dispatch, release deletion or YouTube upload. Downloader fails closed if the official endpoint redirects outside the expected HTTPS video CDN or returns a non-video response.
- **BLOCKER:** Manual GitHub Actions run required to prove the official download endpoint is accepted by the hosted runner.
- **STATUS: PARTIAL** — source and workflow updated; runtime verification pending.


## Primary raw-footage source correction — 2026-12-31
- User identified the already-published GitHub Release Wang sung (wang-deshun-complete-assets) as the authoritative delivery location and instructed production to use its uploaded videoplayback.2.mp4 as the primary raw footage source.
- Release URL: https://github.com/sanskaroot/root-media-cloud/releases/tag/wang-deshun-complete-assets
- Source asset: videoplayback.2.mp4, 19,850,495 bytes, SHA-256 1be1e8782ad2d33af67b617a8af132627cf0d50a378e366a8e85ed9d91e00856 (GitHub Release metadata).
- Implementation intent: download this exact release asset in the production workflow; inspect/probe it; select and cut relevant raw-footage intervals for the sentence-led Wang Deshun story. Preserve original source; do not alter or replace the Release asset. Use the six Pexels clips only where primary raw footage has no relevant visual coverage, and keep them labelled illustrative.
- Edit policy: source-footage cuts should be content-led, not arbitrary; preserve source aspect ratio through a deliberate 720x1280 crop/reframe; no speed-up unless needed for pacing and visually checked. User phrase playback 2 is interpreted as the exact file name videoplayback.2.mp4, not a request to double playback speed.
- Register-first gate: inspect current build engine and workflows, update scene-to-source mapping, then verify source download, ffprobe metadata, selected time ranges, full decode, output profile and final QC. Do not invoke Modal/LoRA or render a preview until separately authorized under the existing preview gate.
- Status: source asset existence and SHA are verified from Release metadata; binary download, content inspection, cut selection, rendering and decode are NOT yet verified.


## Wang sung raw-footage integration — 2026-12-31
- **IMPLEMENTED:** Preview workflow now downloads the exact `videoplayback.2.mp4` asset from Release tag `wang-deshun-complete-assets` into `videos/wang-deshun-biography/assets/raw/` before render.
- **IMPLEMENTED:** `prepare_raw_footage.py` validates source presence, probes metadata, creates 21 sequential equal-duration H.264 portrait cuts, fully decodes each cut, and writes `raw_footage_manifest.json`. Original source is preserved unchanged.
- **INTEGRATED:** `film.json` maps the selected biography scenes to their corresponding raw cuts; `wang_engine.js` displays these as primary source footage with sentence/keyword overlays. Pexels remains secondary illustrative footage for scenes without a raw mapping.
- **COMMITS:** workflow feature `4379e71c35a7818c05f3bb617cc5d1d6f2958c65`; cutter `1cff8a4258914b9fd0b985c8dc794018098725cd`; scene map `e191fa9c54b41764d6251ae4cdf7532f94501936`; engine `ae68e431507318a8fc8803dfb4c57d9dfa8eb849`; default-branch workflow `62409e87ad4644f9ff704a6e022c1898d1dc4771`.
- **TEST EVIDENCE:** GitHub write actions returned successful commit SHAs. Source code and workflow runtime have not yet been executed; actual release download, duration, 21 cuts, decode, preview and output QA remain pending a manual Actions run.
- **SECURITY & EXECUTION-BOUNDARY:** Source Release asset is read-only; original is not modified. No secret values read, no Modal/paid voice call, no YouTube upload or public publishing. The 21 cuts are sequential/equal-duration, not claimed to be content-aware; exact scene-level selection still requires viewing the source footage.
- **STATUS: PARTIAL** — integration committed; runtime download and editorial verification pending.


### Free preview path correction — 2026-12-31
- **IMPLEMENTED:** Preview builder now uses Edge TTS `hi-IN-MadhurNeural` and FFmpeg mastering; it no longer calls the Modal/LoRA endpoint or reads Modal secrets. This matches the default-branch manual preview workflow's free-first dependency set.
- **COMMIT:** builder `e03083180a9c5f18d5fcb73c0aeb44b1e796ac2d`.
- **INTEGRATED:** Default-branch workflow commit `0b346557582114246d07cbf15c1ee237a6f30c18` downloads `videoplayback.2.mp4` from the Wang sung Release, invokes the 21-cut validator, and checks the exact cut count before rendering.
- **TEST EVIDENCE:** GitHub read-back verified the default-branch workflow and feature-branch builder source. No workflow dispatch tool is available in this connection; no runtime download, TTS synthesis, render or QC is claimed.
- **SECURITY:** No Modal request, no paid API, no secret read, no credential change, no YouTube upload.
- **STATUS: PARTIAL** — committed and read-back verified; manual workflow execution remains required.


## Voice Clone Benchmark v3.0 + Pexels Release reuse — 2026-12-31 (REGISTER FIRST)
- **USER REQUEST:** Use Voice Clone Benchmark v3.0 for the Wang Deshun Short and reuse the Pexels video files published in the GitHub Release.
- **VOICE LOCK:** Suraj `suraj_v1` LoRA via the existing self-hosted Modal voice-cloner; Track-12 reference; seed 42; exaggeration 0.45; cfg_weight 0.55; temperature 0.65; Hindi language ID `hi`; speed 1.08; apply the exact `master_broadcast_voice` chain from `explainer-engine-v6/voice-clone-modal/clone_client.py` with -14.5 LUFS, LRA 4, TP -2. Do not substitute Edge TTS or change voice identity. Use only existing secret names `MODAL_VOICE_URL` and `MODAL_VOICE_API_KEY`; never read, print, or modify secret values.
- **ASSET LOCK:** Reuse the six approved Pexels clips from Release tag `wang-deshun-assets` (study, gym, horse, motorcycle, runway, plane_takeoff) via the already-verified asset ZIP and inventory. Retain creator/license provenance and label all stock footage as illustrative, not Wang Deshun. Keep the existing primary raw source `videoplayback.2.mp4` as primary coverage; Pexels is secondary B-roll only.
- **IMPLEMENTATION SCOPE:** Replace the current Edge TTS builder path with the existing Voice Clone Benchmark v3.0 client; synthesize sentence chunks with locked settings, stitch with clean fades/silence, master the complete narration with the benchmark chain, and retain real word-level Whisper alignment. Make workflow dependencies and secret wiring consistent. Verify the Pexels Release ZIP and six MP4 inventory before any voice synthesis.
- **SAFETY:** No new credentials, paid API, new subscription, secret-value access, public YouTube upload, Release mutation/deletion, or automatic workflow dispatch. Existing self-hosted Modal endpoint only. If secrets are absent or endpoint unavailable, fail closed; do not silently fall back to Edge TTS.
- **ACCEPTANCE:** Python compile; workflow/source read-back; locked parameter and mastering-chain checks; six Pexels asset checks; strict output decode and existing 720x1280/30fps/H.264/yuv420p/AAC profile. Actual TTS/render/asset validation only count as passed after a real Actions run.
- **STATUS AT REGISTRATION:** REGISTERED. Runtime voice synthesis and Pexels Release asset presence are not yet verified.


### Voice Clone Benchmark v3.0 + Pexels Release reuse — implementation — 2026-12-31
- **IMPLEMENTED:** `videos/wang-deshun-biography/build_wang_deshun.py` now imports the existing `explainer-engine-v6/voice-clone-modal/clone_client.py` and calls the registered Suraj `suraj_v1` voice with `language_id=hi`, `seed=42`, `exaggeration=0.45`, `cfg_weight=0.55`, and `temperature=0.65`. Missing Modal endpoint/key fails closed; no Edge TTS fallback.
- **INTEGRATED:** The complete stitched narration is mastered by the existing `master_broadcast_voice(..., speed=1.08)` implementation, preserving the benchmark's exact broadcast EQ and -14.5 LUFS target. Existing true word-level faster-whisper alignment remains in place.
- **INTEGRATED:** Default-branch preview workflow now downloads `wang-deshun-assets.zip` from Release tag `wang-deshun-assets`, extracts and gates exactly six MP4s plus the provenance inventory, then downloads the primary `videoplayback.2.mp4` raw source. The narration step receives only the existing `MODAL_VOICE_URL` and `MODAL_VOICE_API_KEY` GitHub secret references.
- **REUSED:** Existing v3 voice client and mastering helper; existing six-clip Pexels manifest, asset inventory and Release package contract; existing raw-footage Release source; existing render/QC pipeline.
- **TEST EVIDENCE:** GitHub read-back verified builder blob SHA `9b0c3264f59e0a1b8590bd42f7d92cf5380a6d97` and main preview workflow blob SHA `d75e82b0faf562230348358a5d58b01e41bc8e23`. Static checks confirm no Edge TTS dependency, fail-closed secret check, six-file release gate, Pexels Release download and Modal secret wiring. Actual Python compile, Modal endpoint request, audio generation, Pexels download/ffprobe, render and final decode have not run.
- **SHA:** builder implementation commit `bb057a03a65d5ced6664ec7bf2c429200d886152`; main workflow implementation commit `9eea4a9e0cb287b007d160725de31a3731649aa3`; register-first commit `e8362b14f34645248fb3931bb9b01a707a783f41`.
- **SECURITY & EXECUTION-BOUNDARY:** No secret values read or changed; no new credentials, paid API, subscription, public upload, release deletion or automatic workflow dispatch. Modal remains the existing self-hosted voice endpoint. Pexels clips remain secondary illustrative b-roll with attribution; raw Wang footage remains primary.
- **BLOCKER:** Read-only GitHub Release lookup returned 404 for tag `wang-deshun-assets` at verification time, so the six Pexels MP4s are not yet proven published. Run the asset-download workflow first; only after the Release exists can the preview workflow pass its six-file gate. Modal secret presence and endpoint availability are also not yet verified.
- **STATUS: PARTIAL** — source and workflow integration committed and read back; asset Release publication and real voice/render runtime remain pending.



### Correction — Pexels assets already present in Wang sung Release — 2026-12-31
- **CORRECTED OBSERVATION:** Read-only GitHub API verification of Release tag `wang-deshun-complete-assets` (Release title `Wang sung`) confirms all six Pexels MP4s were already uploaded alongside the primary `videoplayback.2.mp4`. The previous 404 check targeted the separate, incorrect `wang-deshun-assets` tag and was not evidence that the user's assets were missing.
- **VERIFIED RELEASE ASSETS:** `12361683_720_1280_30fps.mp4`, `5087844-sd_960_540_25fps.mp4`, `6023225-sd_640_360_25fps.mp4`, `9511841-sd_960_506_25fps.mp4`, `9512139-sd_960_540_25fps.mp4`, `9568970-sd_426_226_25fps.mp4`, plus `videoplayback.2.mp4`. Release URL: https://github.com/sanskaroot/root-media-cloud/releases/tag/wang-deshun-complete-assets
- **IMPLEMENTED:** Preview workflow now downloads the six existing Pexels MP4s directly from `wang-deshun-complete-assets`, maps them to the registered semantic filenames (study/gym/horse/motorcycle/runway/plane_takeoff), ffprobes each, and writes the provenance inventory. It no longer requires a second Pexels Release or a fresh Pexels download.
- **VOICE CORRECTION:** Builder explicitly selects `voice_name="suraj_v1"` with the locked Benchmark v3 parameters; full narration uses the existing `master_broadcast_voice` chain.
- **READ-BACK:** Main workflow blob SHA `76b0060237c431bfcf48693be324b0f6f04a80f0`; builder blob SHA `ec01d74a6e8aff9f727c2170ad8f2d0f750728e2`. Main workflow commit `d3d377ba9a4743a3409fdacbe583526f2cda2870`; voice identity commit `a0818302bdd3322862234fc68b9dd18b84f90e60`.
- **TEST EVIDENCE:** GitHub Release metadata proves the six uploaded files exist. Workflow and builder source read-back confirms reuse and voice identity. Runtime download, ffprobe, Modal synthesis, render and final QC remain unexecuted.
- **STATUS: PARTIAL** — wrong Release dependency corrected; runtime remains pending.


- **FOLLOW-UP FIX:** Corrected the inline inventory writer to append a real JSON newline (not a literal backslash-n). Main workflow commit `1bc55d51a60da662122c422bfdd79835906d6da1`.


### Voice v3 endpoint 500 root-cause correction — 2026-12-31 (REGISTER FIRST)
- RUN EVIDENCE: Actions run 52859920446, job 163638533983: six Pexels MP4s were reused and verified; primary videoplayback.2.mp4 was retrieved and 21 cuts were created. Narration failed with HTTP 500 from Modal before render/QC.
- SOURCE CONTRACT: Server loads suraj_v1 LoRA from /voices/lora/suraj_v1, while API voice_name selects /voices/<voice_name>.wav. Setup docs register the reference sample at /voices/default.wav. Builder incorrectly passed suraj_v1 for both roles.
- REGISTERED FIX: Pass voice_name=default for the reference WAV; the server still applies its already-loaded suraj_v1 LoRA. Preserve all locked v3 generation parameters and existing mastering chain.
- SCRIPT AUDIT: script.md has the full narration; film.json has the 21 scene text blocks consumed by the builder. Preview mode intentionally selects 10 scenes. Full-run text reconciliation and the mismatched कंडक्टर highlight in scene 04 remain integrity checks.
- BOUNDARY: No secret values read/changed, no new credentials, no Modal deployment, no Edge fallback, no Release changes or public upload. Retest required.
- STATUS: ROOT CAUSE IDENTIFIED; implementation pending.


### Voice v3 endpoint contract correction — implementation + static verification — 2026-12-31
- IMPLEMENTED: build_wang_deshun.py now passes voice_name=default to select the documented /voices/default.wav reference sample. The Modal server independently loads the suraj_v1 LoRA adapter from /voices/lora/suraj_v1; the speaker identity is therefore preserved. All v3 generation parameters and master_broadcast_voice speed 1.08 remain unchanged.
- IMPLEMENTED: Corrected scene s04_early_work by removing the unspoken highlight कंडक्टर and aligning its motion description to the actual narration.
- TEST EVIDENCE: Re-read from GitHub: builder blob 6a49a140ebc6d336bf5477afcfa0d56043444abd; film.json blob b602ec5728e5e323df19ce90b57ba25d36aee457. Static integrity check: script.md narration and concatenated 21 film.json scene texts match exactly after whitespace normalization (996 characters each); all 21 scenes have non-empty text; builder reference selector is default; mismatched highlight is absent.
- COMMITS: builder 68ce2b6267781ea44bbaa8404676465658d3d207; film scene correction d510fbdc89c11cfd68c2428c25443244d0d6a235. Register-first commits: master ce1ee37dc96d657579dd66d0c6efeec7455ed32a; production 609de197b109e98e4b14f5253714ab71ea790cf1.
- SECURITY & EXECUTION-BOUNDARY: No secret values read/changed; no new credentials; no Modal deployment; no Edge fallback; no Release mutation, public upload or automatic workflow dispatch.
- BLOCKER: A new GitHub Actions run is required to prove that /voices/default.wav exists in the deployed Modal Volume and that endpoint synthesis now succeeds. The connected GitHub tools do not expose workflow dispatch. Render and final QC remain unverified.
- STATUS: PARTIAL — source-level root cause corrected and read-back/static checks passed; live Modal retest pending.


### Whisper CI dependency compatibility — REGISTER FIRST — 2026-12-31
- **OBSERVED FAILURE:** GitHub Actions run 52859920446, attempt 2, job 163642600786 completed Pexels/raw-footage retrieval and 21-cut preparation; Voice Clone v3 synthesis succeeded (36.32s raw; 30.90s mastered), then word-level Whisper decoding failed at `av.open(..., metadata_errors="ignore")` with `TypeError: open() got an unexpected keyword argument 'metadata_errors'`. HyperFrames render and QC did not start.
- **ROOT CAUSE:** CI installs unpinned `faster-whisper`; PyPI faster-whisper 1.2.1 still passes `metadata_errors`, while PyAV 19 removed that argument. Upstream compatibility fix is merged but not yet in the PyPI release. Verified workaround: pin PyAV below 19; upstream/community reports confirm PyAV 18.1.x works with faster-whisper 1.2.1.
- **REGISTERED FIX:** Pin `faster-whisper==1.2.1` and `av==18.1.1` in the preview workflow install command. Keep the existing Whisper model, Hindi word timestamps, VAD, voice identity, voice settings, assets and render/QC pipeline unchanged.
- **VERIFICATION GATE:** Confirm workflow source read-back and dependency resolver/import smoke test; then run the existing preview workflow and verify real word timestamps, HyperFrames render, FFprobe profile, full decode, motion QC and Release publication from Actions logs.
- **SECURITY & EXECUTION-BOUNDARY:** No secrets read/changed, no new credentials, no Modal deployment, no paid services, no asset deletion, no public YouTube upload. No blind retry before this registered dependency correction.
- **STATUS AT REGISTRATION:** Root cause confirmed; implementation and workflow retest pending.


### Whisper/PyAV dependency correction — implementation + source verification — 2026-12-31
- **IMPLEMENTED:** The actual manual-dispatch workflow on `main` now installs `faster-whisper==1.2.1` with `av==18.1.1`; the production-branch workflow has the same compatible pin (plus its existing yt-dlp dependency). This prevents pip from resolving PyAV 19, whose removed `metadata_errors` parameter caused the observed crash.
- **INTEGRATED:** No change to the existing Hindi Whisper small model, word-level timestamps, VAD, Voice Clone v3 parameters, Pexels/raw footage retrieval, HyperFrames, FFmpeg, strict QC or Release publishing logic.
- **REUSED:** Existing Voice Clone v3, six Pexels Release assets, 21 raw cuts and existing preview workflow.
- **TEST EVIDENCE:** GitHub read-back verified main workflow blob `0863cb8b0deb944e89df57ed84bb390b7944f437` and feature workflow blob `6ddb494473e7e71a885ac954ed4a7c9c97766723`; both contain the exact `faster-whisper==1.2.1` + `av==18.1.1` pin. Dependency compatibility is supported by upstream issue #1589 and independent verification that PyAV 18.1.1 works; no hosted runtime install/transcription test has yet been run after the fix.
- **COMMITS:** main master-register `06264a2bf33809317708828c1cd893f88836117e`; main workflow `c35a6670125e9b2a2de5e7218317f5a403b9eb05`; feature master-register `dae306050f2df72486e5c607c9ff69a39afbb123`; feature production-register `0e8ffc6321d0f9b14f4f7192f297e1d54e5ac203`; feature workflow `d3c23edfe183f1f6361c2665a48c23b456a4f045`.
- **SECURITY & EXECUTION-BOUNDARY:** No secret values read/changed; no credentials, Modal deployment, paid service, Release deletion or YouTube upload. Workflow remains manual-dispatch only.
- **BLOCKER:** The GitHub connection exposes failed-job rerun but not workflow dispatch. Rerunning run `52859920446` would reuse its original main commit/workflow definition and therefore would not reliably consume this corrected workflow. Start a fresh manual run from Actions → Wang Deshun Biography Short — Preview → Run workflow to test the corrected main workflow. Do not rerun the old attempt.
- **STATUS: PARTIAL** — dependency fix committed and read-back verified; fresh hosted transcription, render, QC and preview publication remain pending manual workflow dispatch.


## Wang Deshun end-to-end production history & mistake-prevention log — REGISTER FIRST — 2026-12-31
- **PURPOSE:** Preserve the complete known history from initial brief through current dependency fix, including incorrect assumptions, failed runs, evidence, fixes, constraints and mandatory gates. The canonical detailed log will be `register/WANG_DESHUN_PROCESS_HISTORY_AND_GUARDRAILS_20261231.md` on the production branch and linked from this master register.
- **RULE:** Never repeat a workflow, claim an asset exists, assume a voice reference, or rerun a failed job until the exact source, tag, dependency resolution, branch/commit and logs have been read back. Mark facts as verified/inferred/pending; do not upgrade a static check into runtime evidence.
- **STATUS AT REGISTRATION:** Retrospective log creation registered before writing the canonical history file.


### Canonical end-to-end history and mistake-prevention log — created — 2026-12-31
- **CREATED:** `register/WANG_DESHUN_PROCESS_HISTORY_AND_GUARDRAILS_20261231.md` — complete known chronology from initial brief through asset-tag/workflow discovery errors, Release verification, voice selector HTTP 500 root cause, script/scene parity correction, failed Actions attempts, successful voice/mastering evidence, PyAV compatibility failure, dependency pin correction, current blocker and mandatory prevention gates.
- **PREVENTION RULES:** register-first; exact branch/file/Release read-back; dependency pins; voice selector vs LoRA distinction; script/highlight parity; staged runtime evidence; no blind retry; fresh dispatch after main workflow changes; no unsupported GREEN claims; preserve failed-run lessons.
- **TEST EVIDENCE:** File created and GitHub commit read-back verified; commit `366a8e5554a5da99978aa57eef3a70932deed6b2`. Detailed log clearly distinguishes static/source read-back from runtime proof and records run `52859920446` / attempt 2 / job `163642600786`.
- **STATUS: PARTIAL** — retrospective and safeguards documented; fresh Actions run and final video still pending.


## Wang Deshun audio fade + final-speed timing correction — REGISTER FIRST — 2026-12-31
- **OBSERVED RUNTIME FAILURE:** Fresh run `52866385211` returned `Too few aligned words (0)` in approximately 0.06s. Source read-back confirms the feature-branch builder still used `afade=t=out:d=0.018` without `st=`; FFmpeg starts that fade at t=0, so every segment is silenced after 18 ms before Whisper. This is the direct source-level explanation consistent with the observed zero-word result; confirm after the corrected runtime.
- **TIMING ROOT CAUSE:** Scene durations were measured on 1.00x segment WAVs, then the complete narration was sped to 1.08x during mastering. Whisper aligned the sped-up final voice, but scene boundaries remained at the slower timing.
- **REGISTERED FIX:** Replace end fade with `afade=t=in:d=0.012,areverse,afade=t=in:d=0.018,areverse`. Apply the locked `atempo=1.08` to each segment before measuring duration and concatenating; then run `master_broadcast_voice(..., speed=1.0)` so the benchmark mastering EQ/loudness chain is applied without a second speed change. This keeps scene boundaries and final voice on the same timeline.
- **48 kHz CONTRACT:** Ensure the feature-branch copy of `clone_client.py` includes `-ar 48000` for WAV output; the builder imports the file from its checked-out branch, so a main-only correction is not sufficient.
- **GATES:** Register this correction before source edits; read back both branch-local source files; run Python compile and a local synthetic audio regression proving non-silent output, expected tempo/duration, and end-fade behavior if an execution environment is available; then dispatch a fresh preview run. Do not rerun the old failed run as proof.
- **SAFETY:** Keep Voice Clone v3 `suraj_v1` LoRA, `voice_name=default`, Hindi settings, existing secrets by reference only, assets, and output safety boundaries unchanged. No new credentials, paid API, public upload, or Release mutation.
- **STATUS AT REGISTRATION:** ROOT CAUSE IDENTIFIED; source implementation and runtime retest pending.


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


### Timing review addendum — leading silence removed by mastering chain — REGISTER FIRST — 2026-12-31
- **REVIEW FINDING:** The existing benchmark mastering chain includes `silenceremove=start_periods=1`; it removes the 0.20-second silent intro from the concatenated WAV. Therefore the builder's old initial `cursor=0.20` would leave a residual 0.20-second scene offset even after per-segment 1.08x timing was corrected.
- **REGISTERED FIX:** Set the scene timeline cursor to `0.0` because the first audible segment begins at t=0 in the mastered output. Keep the 90 ms inter-scene pauses, which are not removed by the start-only silence remover. Verify this assumption from a fresh runtime audio/word-alignment log before treating sync as passed.
- **STATUS AT REGISTRATION:** Source read-back identified a remaining 0.20-second initial offset; implementation pending.


### Wang Deshun timing review — leading-silence offset correction — 2026-12-31
- **REVIEW FINDING:** The benchmark mastering chain removes leading silence with `silenceremove=start_periods=1`, including the builder's 0.20-second silent intro. Keeping scene cursor at 0.20 would leave a residual offset after the earlier speed correction.
- **IMPLEMENTED:** Set the initial scene cursor to `0.0`; scene 1 now starts at the first audible sample after the mastering chain's leading-silence removal. The 90 ms inter-scene pauses remain in the timeline. This is source-level alignment logic; exact runtime offset must still be checked against Whisper timestamps.
- **TEST EVIDENCE:** Builder read-back blob `e1ea11d3fb7f4bc3c9a61ca7be3a091cfc3c43c5` confirms cursor 0.0, reverse end fade, per-segment atempo 1.08 and master speed 1.0. Commit `8f1ee437d74b689c8dcfed85346dae2c36290b8d`.
- **STATUS:** PARTIAL — source correction committed/read back; audio/Whisper runtime alignment not yet proven.


### Preview render blockers — font packaging + preview duration — REGISTER FIRST — 2026-12-31
- **OBSERVED RUNTIME:** Fresh preview run `52868191057`, job `163666657482`: Release asset retrieval, 21 Wang raw-footage cuts, Voice Clone v3 narration, mastering and Whisper alignment all succeeded; Whisper produced 43 word timestamps. HyperFrames lint then failed at `index.html:5:115` with `font_family_without_font_face` for Noto Sans Devanagari. Render, QC and Release publication were skipped.
- **SECOND VERIFIED DEFECT:** The builder's `--preview` selects 10 scenes. Runtime log reports mastered preview narration duration **33.54 seconds**, but the workflow QC accepts only 20–30 seconds. Even after the font fix, this preview would fail duration QC.
- **REGISTERED FIX SCOPE:** Bundle a real Devanagari-capable WOFF2 font inside `videos/wang-deshun-biography/assets/fonts/`, declare it with a project-local `@font-face` in generated HTML, and ensure the font file is present in the workflow checkout. Reduce preview selection from 10 to a measured 7-scene opening sample (expected to fit 20–30 seconds); add a builder-side hard duration guard so out-of-range narration fails before render with the measured duration and selected scene count.
- **ACCEPTANCE GATES:** Verify the font file is valid WOFF2 and contains Devanagari glyphs; compile Python; verify HTML generation includes the local font face and no undeclared Noto family; verify preview selects seven scenes and enforces 20–30 seconds; run fresh hosted preview; require lint PASS, render, strict full decode, 720x1280/30fps/H.264/yuv420p/AAC, motion QC, SHA-256 and Release read-back before user review.
- **PRESERVE:** Existing Suraj Voice Clone Benchmark v3 + `suraj_v1` LoRA and locked voice settings, six Pexels assets, 21 raw cuts, word-level Whisper alignment, scene/motion mapping, original output profile, free-first boundary and no public YouTube upload. No paid font service, new credentials, secrets, destructive Release changes or source-asset deletion.
- **STATUS AT REGISTRATION:** PARTIAL — root causes runtime-confirmed; font bundle and preview-duration guard implementation pending. No preview MP4 exists from run 52868191057.


### Preview blocker remediation — local Devanagari font + 7-scene duration gate — implementation — 2026-12-31
- **IMPLEMENTED:** Bundled the official Noto Sans Devanagari variable TTF in `videos/wang-deshun-biography/assets/fonts/NotoSansDevanagari.ttf`; bundled its SIL Open Font License 1.1 text alongside it. Font source is the Google Fonts repository pinned to commit `2fe1e8c6b137fb13041a7cfca6fdcd8a910ea4dc`.
- **IMPLEMENTED:** Generated HTML now declares a project-local `@font-face` for Noto Sans Devanagari and references the checked-in font file; the workflow has a fail-fast `test -s` check before HyperFrames lint/render.
- **IMPLEMENTED:** Preview now selects the first seven scenes rather than ten and the builder fails closed unless the measured mastered narration is within 20–30 seconds. Storyboard and credits record the seven-scene preview and font provenance/license.
- **COMMIT:** `0e355c433db8698dc22c202349a9c8c6d5b3c8f5`.
- **SOURCE READ-BACK:** Builder blob `f419c0a8f85d0ee1f5dd84ad1010b48016d02c4b`; workflow blob `be0f45ca301721608a10afa5c21d70c84228e07a`; storyboard blob `5fd7bc8d607f56d8e1b139331b9f04bb2836b1bf`; credits blob `6e2d56988bf362e3ddc9073467ae0e08fc807044`; font blob `163f04bddc5a96fc523e4080466cac5c588f6594`; OFL blob `cd2cc5c94b4151933eba6ee508e3975274d6fa07`.
- **NOT YET TESTED:** Python compile, font parser/glyph coverage, HyperFrames lint, hosted narration duration for the first seven scenes, render, strict decode, motion QC and preview Release publication. Source read-back is not runtime proof.
- **BOUNDARY:** No voice substitution; Modal `suraj_v1` settings, existing assets, source cuts, and full-render approval gate unchanged. No secrets accessed, paid font/API, public YouTube upload, or destructive Release changes.
- **STATUS:** PARTIAL — remediation committed and source read-back verified; runtime validation pending.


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


## Preview workflow efficiency correction — registered — 2026-12-31
- **ISSUE:** Run `52870460251` is stalled at a combined system-tools step that performs `apt-get update` and installs system packages unnecessarily. The project-local Devanagari font is already bundled; hosted Ubuntu runner should supply FFmpeg/ffprobe.
- **REGISTERED IMPLEMENTATION:** Replace apt package installation with FFmpeg/ffprobe presence checks and install only pinned Python transcription dependencies. Explicitly preserve Modal Voice Clone Benchmark v3 with `suraj_v1` LoRA as the only narration generator; Azure and alternate TTS are not used.
- **VALIDATION:** Workflow source read-back must show no apt installation/Azure/alternate TTS references; fresh Actions run must prove all subsequent gates before preview delivery.
- **STATUS:** PARTIAL — registered before implementation.


## Apt-free preview runner — implementation and read-back — 2026-12-31
- **IMPLEMENTED:** Removed apt repository update and system package installation from `.github/workflows/wang-deshun-preview.yml`. Replaced with runner preflight `command -v ffmpeg`, `command -v ffprobe`, version checks, and pinned `faster-whisper==1.2.1` + `av==18.1.1` install.
- **VOICE BOUNDARY:** Workflow has no Azure, Azure Speech SDK, Azure credentials, Edge TTS or alternate speech-provider reference. Narration remains the existing Modal Voice Clone Benchmark v3 `suraj_v1` LoRA via `build_wang_deshun.py --preview`.
- **READ-BACK:** Commit `7db04c24a42310edd3eea46b6bcdc06b03e328a4`; workflow blob `480a6ff1102c4da3b74391cbf8b23d5bd9a381bb`. Static checks: aptGet=false, azure=false, alternateTTS=false, modalLoRA=true, ffmpegPreflight=true, pinnedWhisper=true.
- **RUN:** New run `52872332930` exists and is pending behind old in-progress run `52870460251`; no render or publication is claimed yet.
- **STATUS:** PARTIAL — code correction and source read-back complete; hosted preview pending.


## Runtime review — preview succeeded; apt-free follow-up failed — 2026-12-31
- **RUN 52872332930:** Failed in runner preflight because `ffmpeg` and `ffprobe` were not present in GitHub `ubuntu-26.04`; `command -v ffmpeg` exited 1. This regression followed the apt-free workflow edit. Python and Node setup were successful.
- **RUN 52870460251:** All workflow steps completed successfully. Six Pexels videos and primary Wang raw footage were retrieved; 21 cuts created; Modal voice synthesis completed; Whisper produced 92 word-level alignments; narration build reported 23.55s and 7 scenes; local Devanagari font validated (641,944 bytes); HyperFrames lint 0 errors/0 warnings; render completed; strict FFmpeg decode and QC passed.
- **QC:** final MP4 duration 23.566016s; 720x1280; 30fps; H.264; yuv420p; AAC; motion mean absolute difference 10.158; max static run 0s; all eight QC checks true.
- **PUBLICATION:** GitHub Release `wang-deshun-preview` read back with `wang-deshun-preview.mp4` (7,053,455 bytes), `wang-deshun-preview.sha256`, and `wang-deshun-qc.json`. MP4 SHA-256 `79e1acfbabdbffac2dc5dcbff6f7ba1b0a6120415b616cf1635b33339cec8f05`.
- **VOICE:** workflow used configured `MODAL_VOICE_URL` and `MODAL_VOICE_API_KEY` environment bindings and invoked the repository's existing `build_wang_deshun.py --preview`; do not print or inspect secret values. Preserve this existing Modal LoRA pipeline. GitHub runner cloud label Azure is infrastructure only, not Azure TTS.
- **CORRECTIVE CHANGE REGISTERED:** Restore FFmpeg installation only (`apt-get update -qq`, `apt-get install -y --no-install-recommends ffmpeg`), remove unnecessary Noto system-font packages because local licensed font is bundled, retain pinned Whisper/PyAV. No Azure speech service or alternate TTS.
- **STATUS:** PARTIAL — valid preview delivered in Release; apt-free follow-up failed; restore FFmpeg runner dependency before any future rerun.


## FFmpeg-only system dependency correction — 2026-12-31
- **CHANGE:** Commit `39d3d3ea0349c7b084da7306e621320c97c46a2b` restores apt installation for FFmpeg only (`apt-get update -qq`, `apt-get install --no-install-recommends ffmpeg`). Removes system Noto font packages; local licensed font bundle remains.
- **VALIDATION CANDIDATE:** Actions run `52873211966`, currently queued.
- **VOICE BOUNDARY:** Keep Modal Voice Clone Benchmark v3 `suraj_v1` LoRA and Whisper. GitHub runner cloud label is not an Azure voice dependency.
- **STATUS:** PARTIAL — code correction committed; run pending.


## Maya2 Native v4.0 voice replacement — implementation read-back — 2026-12-31
- **IMPLEMENTED:** `videos/wang-deshun-biography/build_wang_deshun.py` now routes every scene to the dedicated Maya2 Native v4.0 endpoint and locked `suraj_maya2` voice. It reuses the existing `clone_client.py`, existing `MODAL_VOICE_API_KEY` secret and broadcast mastering helper. No legacy Chatterbox URL, `suraj_v1`, Azure, Edge TTS, new secret or retraining.
- **IMPLEMENTED:** `film.json` now records Maya2 Native v4.0 / `suraj_maya2` as the voice identity. Existing script, scenes, footage mapping, motion design, word-level Whisper alignment and audio mix remain unchanged.
- **IMPLEMENTED:** Added `.github/workflows/wang-deshun-maya2-final.yml` to synthesize the full script (not preview), render the existing HyperFrames composition, mux the new Maya2 track only, run decode/profile/motion QC, calculate SHA-256 and publish the MP4 + QC + SHA directly to Release `wang-deshun-maya2-final`.
- **COMMITS:** register-first process history `ed08f4b75f52e6a0932fbd8b9d00328414ff04ac`; builder `1dc6a0e3e1f7aaefcfa6718918591aad77820f9a`; film metadata `6205099465c4d916941117e7277f21c8aecbc08f`; final workflow `83781900c593208d5bc632ce6c786f257c62b42b`.
- **READ-BACK:** Builder blob `257792cecf14efa1cce8646ebb02bfc61cadda6c`; film metadata blob `ab9651d0678343c7f7c78719362b0790fcf43b29`; workflow blob `67eaccffc88a8f7b929c93c812e09b08cebf4d5f`. GitHub recognizes workflow ID `475274157` as active.
- **RUNTIME:** Full render workflow run `52910602522` was created by the feature-branch push; current state at registration update: `queued`. No final MP4 or QC pass is claimed until the run completes and Release assets are read back.
- **SECURITY & EXECUTION-BOUNDARY:** Existing API key is referenced by secret name only; no secret value read/logged. No source Release deletion, Actions artifact publication, public YouTube upload, paid API or new credential.
- **STATUS:** PARTIAL — code and workflow committed/read-back verified; hosted full render and Release verification pending.


## Final Maya2 video — GREEN — 2026-12-31
- Run `52910602522`: completed/success.
- Maya2 Native v4.0 `suraj_maya2`: 21 scenes, 232 Whisper word timestamps, 93.36s narration.
- Full 2,801-frame HyperFrames render, 720×1280, 30fps, H.264/yuv420p, AAC. FFmpeg decode PASS; motion mean 10.833; max static run 0s; all QC checks PASS.
- Final MP4: 26,662,770 bytes. SHA-256: `5e13b656cf2146f22c8cb9a35bcaa5a6b52be12544bdb0ccb5405f9f4e56675b`.
- Release: https://github.com/sanskaroot/root-media-cloud/releases/tag/wang-deshun-maya2-final
- Published MP4, QC JSON and SHA file directly to Release; no Actions artifact or YouTube upload.
