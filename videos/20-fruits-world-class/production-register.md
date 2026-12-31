# Production Register — 20 Fruits World-Class Educational Film

**Status:** REGISTERED / PRODUCTION PENDING  
**Master register commit:** 74aa7fc2179c27cf75a81c9c413746c7b80d682c  
**Repository:** sanskaroot/root-media-cloud  
**Reference:** https://youtu.be/0YS0J3e-7vo  
**Target:** approximately 05:41, 20 fruit lessons.

## Required reads
- `Agent.md`
- `REGISTER.md`
- `register/MAYA2_NATIVE_V4_TTS_MASTER_REGISTER.md`
- `explainer-engine-v7/chatgpt-god-v7-4/build_chatgpt_god.py`
- `explainer-engine-v7/chatgpt-god-v7-4/god_engine.js`
- `explainer-engine-v7/meta-muse-v7-4/build_meta_muse.py`
- `explainer-engine-v7/meta-muse-v7-4/muse_engine.js`
- Relevant v7.4 workflow and successful run logs.

## Current findings
- Both v7.4 engine variants are registered in the repository.
- Existing v7.4 workflow baseline inspected: ChatGPT God v7.4 is a manual-only 720×1280 / 30fps reel workflow, with existing Modal voice generation, faster-whisper captions, HyperFrames lint/render, anti-static-frame QC and GitHub Release publication.
- The source video's aspect ratio must be verified before selecting the final composition. The reference structure appears to be landscape educational content; do not silently force a vertical crop.
- Existing v7.4 builders currently contain project-specific scene systems. Reuse the engine's registered timeline/render architecture, but do not replace unrelated project content or overwrite its existing assets.

## Production requirements
- Original bilingual script in `script.md`.
- Full sentence/word timestamp map generated from the final voice track.
- 20 accurate fruit whiteboard illustrations.
- 20 corresponding original farm/orchard demonstration scenes.
- Fixed presenter identity references and wardrobe continuity.
- Accurate English spelling and Hindi translation.
- Original music/SFX or licensed assets.
- Scene-by-scene snapshots at start/middle/end.
- Final MP4 full-decode and audio/video QC.
- Final GitHub Release with MP4 + ffprobe/QC JSON.
- Update this file and MASTER_REGISTER with evidence only after the corresponding stage succeeds.

## Cost and security gates
- Free-first. Reuse existing GitHub Actions and registered credentials only.
- No paid model/API calls or new credentials without a separate explicit approval after showing exact price.
- Never expose secret values.
- Do not publish to YouTube as part of video rendering. Upload is a separate task through the registered SYA path.

## Known blocker
The connected GitHub interface can write repository files and inspect Actions, but does not expose workflow dispatch. A manual workflow run cannot be claimed unless it appears in GitHub Actions. A safe push-triggered production workflow may be considered only after the production implementation and static/security validation are complete; otherwise provide the exact owner dispatch action.

## Completion report template
IMPLEMENTED / INTEGRATED / REUSED / TEST EVIDENCE / SECURITY & EXECUTION-BOUNDARY / SHA / BLOCKERS.


## Additional engine audit — 2026-12-31
- Inspected `.github/workflows/wan22-doc-1min-voiced.yml` and `tools/wan22-modal/build_wan22_doc_voiced.py`.
- This is not a valid renderer for the requested film: it consumes the fixed `wan22_doc_raw_352x640.mp4` input (the checked-in asset is 3,986,976 bytes), runs a fixed 12-line nature-science narration in 12 × 5-second slots, and outputs a 1-minute 9:16 video. It does not accept this project's 20-fruit script, storyboard, or 5:41 timeline.
- The workflow's own release notes mention a Modal H100 generation cost of approximately US$0.29 for that separate 1-minute source. This is a paid path and is not authorized for this project; no paid call was made.
- No GitHub workflow-dispatch action is exposed by the connected GitHub tools. A run was not triggered, and no MP4/QC result is claimed.
- Next valid implementation must use the registered v7.4 engine with a dedicated 16:9 scene package and a verified asset-generation path, or obtain explicit approval for a priced generation route. Reusing the unrelated 1-minute Wan asset would be a false completion and is prohibited.


## User-approved production execution — 2026-12-31
- **User approval:** Use the existing registered Maya2 Native v4 / Modal voice route for this film, accepting its minimal generation cost. Do not switch voice identity or provider.
- **Visual direction approved:** Create original fruit figures and whiteboard illustrations as SVG; no paid video-generation model is required for the fruit figures.
- **Engine lock:** Explainer Engine v7.4 only. Reuse the registered v7.4 Meta Muse / HyperFrames + GSAP architecture and FFmpeg finishing/QC. Do not route through Wan 2.2, another renderer, or an unrelated old MP4.
- **Scope:** Original 16:9 bilingual learning film; 20 distinct fruit scenes; English spelling + Hindi name; paired whiteboard and fruit demonstration visual treatments; full narration from the existing project script.
- **Execution boundary:** Modal voice call may be made only from the GitHub Actions workflow using the existing repository secrets. No secret values may enter source, logs, artifacts, or chat. No new secret or paid visual API.
- **Acceptance:** final MP4 must exist, full-decode, pass duration/codec/resolution/audio checks and motion QC. Do not claim completion before evidence.
- **Status:** APPROVED FOR IMPLEMENTATION. Render still pending.


## v7.4 implementation and cloud run — 2026-12-31
- **IMPLEMENTED:** `build_fruits_v7_4.py` creates 22 Maya2 Native v4 voice segments (opening + 20 fruit lessons + closing), masters the combined voice with the registered `master_broadcast_voice` chain, writes actual duration metadata, and generates 20 distinct inline SVG fruit illustrations.
- **IMPLEMENTED:** `fruit_engine.js` registers the project timeline as `meta-muse-v7-4` and animates the original SVG fruit scenes using the existing v7.4 GSAP/HyperFrames timeline convention.
- **IMPLEMENTED:** `.github/workflows/20-fruits-world-class-v7-4.yml` installs the existing renderer, invokes only the registered Maya2 endpoint through GitHub secrets, renders 1920×1080 at 30fps, muxes audio, performs full-decode + codec + motion QC, and publishes the MP4 and evidence to a dedicated Release.
- **INTEGRATED:** Existing Maya2 client `explainer-engine-v6/voice-clone-modal/clone_client.py`; existing Meta Muse v7.4 GSAP/HyperFrames engine; FFmpeg. No alternate video model or renderer.
- **Commit SHAs:** builder `d2d9ed67c166a432edf748fc2ddb7ed9922e1a04`; SVG/GSAP engine `deb5730e9c03ca86f991b8a10b6c609318da396e`; workflow `7037e2159bf2b4089675ed2a9cfc41055a1d6438`.
- **TEST EVIDENCE:** GitHub recognized workflow ID `475535654`. Push-triggered run `52951477538` was observed and entered `in_progress`; its render job ID is `163941939590`. At this register update the job was still running; no final MP4, QC pass, Release asset or SHA-256 is yet claimed.
- **SECURITY & EXECUTION-BOUNDARY:** Only pre-existing `MODAL_VOICE_URL` and `MODAL_VOICE_API_KEY` GitHub secrets are passed to the workflow. No secrets printed or committed. Paid voice generation was explicitly approved by the user; no paid visual API is used.
- **Status:** PARTIAL — implementation committed and cloud run in progress; final render/QC/Release verification pending.


## Failure root cause and corrective patch — 2026-12-31
- **Observed failure:** GitHub Actions run `52951477538`, job `163941939590`. Dependency installation passed; Maya2 voice step failed on segment 1 before rendering.
- **Root cause 1 (confirmed):** The workflow stored GitHub expressions with a literal leading backslash (`\${{ secrets.MODAL_VOICE_URL }}` and API key). The runner therefore passed a URL beginning with `\\https`, and Python failed with `URLError: unknown url type: \\https`. This was a workflow-template escaping error, not a Maya2 service outage.
- **Root cause 2 (corrected):** The new builder used an unverified voice alias `suraj_maya2`; the previous successful v7.4 production builder uses the registered client with `voice_name="default"`. Updated the fruit builder to reuse that proven setting.
- **CORRECTIONS COMMITTED:** workflow expression fix `8070ae62e4b35789106c42494cd91e67b16557ea`; proven Maya2 voice profile `9b73d6a0f993ae8143a0f56ee44264cba85ee090`; endpoint HTTPS/key preflight and retrigger commit `a669d10bcc85373f7a17f353be087dfa6e584474`.
- **Regression prevention:** A new preflight now validates HTTPS URL shape and presence of API key without printing either secret. Maya2 endpoint remains the only voice provider.
- **TEST EVIDENCE:** Previous run failed at Maya2 segment 1 with the URL scheme error. The corrected commit has been pushed; its new workflow run is not yet visible in the commit-run listing at time of update. Do not claim retry success until the new run reaches voice/render/QC.
- **Status:** PARTIAL — root cause fixed in source; corrected rerun pending verification.


## HyperFrames lint root-cause repair — 2026-12-31
- **Observed failed run:** GitHub Actions run #4, ID `52953945164`, job `render` / ID `163950821708`.
- **Confirmed passed stages:** renderer/audio dependency installation; Maya2 endpoint preflight; all 22 Maya2 Native v4 voice segments; voice mastering; 20-fruit SVG manifest validation (156.652 seconds of measured voice duration).
- **Exact failure:** HyperFrames lint reported `invalid_parent_traversal_in_asset_path` because the generated HTML referenced GSAP using `../../explainer-engine-v7/meta-muse-v7-4/node_modules/...`; and `font_family_without_font_face` because Noto Sans Devanagari was used without a bundled @font-face declaration.
- **Root-cause repair committed:** builder now references project-local `assets/vendor/gsap.min.js` and declares the bundled Devanagari WOFF2 via @font-face; voice manifest identity corrected to the proven `default` alias. Workflow installs the font package and copies GSAP + font into the project assets before generation/lint.
- **Commits:** builder `969fac6e4e668970f19cb216588df4258a9bb71b`; workflow `67add2197575e700355aacb89c4029321b8c7eb5`.
- **Execution boundary / current status:** the available GitHub integration exposes workflow-run read and failed-job rerun, but no workflow-dispatch action. Re-running the old failed job would use the old commit and repeat the same lint failure, so it was not retried. Commit-associated workflow query returned no run yet; the new files are committed, but the repaired workflow has not been executed. **Status: PARTIAL — awaiting a run of the repaired commit.**


## 🔴 NON-NEGOTIABLE COST-PROTECTION WARNING — GENERATE ONCE, REUSE ALWAYS
**MANDATORY. THIS RULE OVERRIDES ANY WORKFLOW DEFAULT THAT WOULD REGENERATE AN ALREADY-COMPLETED PAID ASSET.**

1. **ONE successful generation = one billable generation only.** Once a voice segment, complete voice track, paid/generated visual, clip, or any other generated production asset has been successfully created, save it immediately and treat it as the canonical reusable source. Never generate the same asset again merely because a later engine, lint, render, mux, QC, upload, or workflow stage failed.
2. **Failure downstream is NOT permission to regenerate upstream.** If the video engine fails after voice generation, resume from the saved voice and rerun only the failed downstream stage. Do not call Maya2/Modal TTS again. Likewise, do not regenerate completed paid visuals or other completed assets because an unrelated stage failed.
3. **Persist before proceeding.** As soon as generation succeeds, persist every individual segment/file (not only the final combined output), its manifest, generation parameters/voice identity, duration, and SHA-256 in durable, retrievable storage. Verify the persisted files before starting rendering. A temporary runner workspace alone is not durable storage.
4. **Cache-first, hash-verified resume is compulsory.** At every retry, first locate the matching cache and validate project/script identity, voice/provider/profile/settings, file existence, and hashes. Reuse all valid assets. Generate only genuinely missing segments, and only when the user has explicitly authorized the required generation/cost. Never regenerate a complete valid cache.
5. **No silent repeat charges.** If the cache is missing, inaccessible, incomplete, mismatched, or corrupt, STOP the paid-generation step and report the exact missing/corrupt items. Attempt recovery from the previous run/artifact/release first. Ask for explicit user approval before any paid regeneration. A retry button, workflow rerun, timeout, or engine failure is not user approval.
6. **Render-only retries must be enforceable.** Provide a no-TTS / reuse-existing-assets mode for retries. In that mode, the workflow must fail closed if the required cached assets are unavailable; it must never fall back to paid TTS automatically.
7. **Register evidence.** Record cache location, asset count, manifest/hash verification, reuse-versus-new-generation counts, and the run/commit evidence in both the project production register and MASTER_REGISTER. Never claim durable caching until a subsequent run has actually retrieved and reused the cache successfully.

**ABSOLUTE PROHIBITION:** Repeatedly paying to create the same voice/audio/visual asset is wasteful and forbidden. **GENERATE ONCE → SAVE DURABLY → VERIFY HASH → REUSE ON EVERY RETRY.** Any exception requires the user's explicit, informed approval before the generation call.


## Voice-first split and durable cache implementation — 2026-12-31
- **Recovery:** Checked run `52953945164` and `52955769937` artifact inventories; both empty. No matching 20-fruit Release exists in the repository's current Release inventory. Earlier 22 generated voice segments are not recoverable through the accessible GitHub storage.
- **IMPLEMENTED:** `.github/workflows/20-fruits-world-class-v7-4.yml` is now voice-only. It runs Maya2 Native v4 for 22 segments, validates all WAVs, mastered voice, BGM and the 22-segment/20-fruit manifest, full-decodes the audio, and writes SHA-256 hashes.
- **DURABLE SAVE:** Publishes all 22 individual WAVs, `voice_mastered.wav`, `bgm.m4a`, `reel_data.json`, `voice_manifest.json`, and `voice-sha256.txt` to Release `20-fruits-world-class-voice-v1`; also uploads a 90-day Actions artifact backup. Existing Release is immutable for this workflow: if present, generation stops instead of overwriting or regenerating.
- **SEPARATION GATE:** Video rendering is not part of this workflow. A separate render-only workflow must download the exact Release assets, verify SHA-256, and use no Maya2/TTS command. It will only be enabled after Release readback passes.
- **INTEGRATED/REUSED:** Existing Maya2 Native v4 client `clone_client.py`, existing Modal endpoint secrets and FFmpeg. No new credentials, voice provider, video model or renderer.
- **TEST EVIDENCE:** Workflow commit `57c9fe3dfb1cb35f24646f760430d8b5722fe3b8`; workflow blob SHA `dca4e3f4ce6490674729f3ff1f66c870d88151c3`. Commit-run lookup returned no associated run at the time of this entry. No generation/Release upload is claimed.
- **SECURITY & EXECUTION-BOUNDARY:** Existing GitHub secrets only; secret values never printed. User explicitly authorized one Maya2 regeneration if the previous audio could not be recovered.
- **STATUS:** PARTIAL — voice-only workflow committed; actual 22-segment generation and Release verification pending. No video render started.


## Voice cache verification + render-only stage — 2026-12-31
- **VOICE GREEN:** Run `52957028429`, job `163960426808`, completed successfully. Steps passed: Maya2 Native v4 22-segment generation; validation and SHA-256 manifest; durable Release publishing; independent workflow backup artifact.
- **Canonical Release:** `20-fruits-world-class-voice-v1`; readback confirms 27 assets (22 WAV segments + mastered voice + BGM + reel data + voice manifest + SHA-256 file). Release URL: https://github.com/sanskaroot/root-media-cloud/releases/tag/20-fruits-world-class-voice-v1
- **Measured duration:** 156.652 seconds. This is shorter than the prior approximate 05:41 target. Preserve voice speed and natural duration; do not stretch narration or add empty padding. Render and QC to actual narration duration.
- **Render stage contract:** separate workflow downloads the canonical Release, reconstructs the original project paths, validates all SHA-256 entries, then uses the registered Explainer Engine v7.4 / Meta Muse + HyperFrames + GSAP and FFmpeg. It must not contain or call Maya2, TTS, or voice fallback and must not require Modal secrets.
- **Fail closed:** missing assets, unexpected count, malformed manifest, or hash mismatch stops the workflow before renderer setup. All retries are render-only and reuse the exact canonical cache.
- **Current status:** voice cache GREEN; render-only implementation and MP4 QC pending. No final MP4 is yet claimed.


## 20 Fruits — end-to-end voice-first production completed + reusable SOP — 2026-12-31

### Execution evidence
- **Voice-only workflow:** run `52957028429`, job `163960426808` succeeded. Maya2 Native v4 `default` profile; 22 individual WAV segments; mastered narration; BGM; reel data and voice manifest; full audio decode; SHA-256 file.
- **Canonical voice Release:** `20-fruits-world-class-voice-v1`; 27 assets. This Release is the sole canonical voice input for video render and retry.
- **Separate render-only workflow:** `.github/workflows/20-fruits-render-from-cache.yml`; run `52959629359`, job `163969026692` succeeded. It downloaded the exact voice Release, checked 27 assets and all SHA-256 hashes, validated 22 segments/20 fruits and provider/duration metadata, installed local GSAP + Devanagari font, prepared composition, passed HyperFrames lint (0 errors, 0 warnings), rendered silent video, muxed voice/BGM with FFmpeg, full-decoded, ran motion QC, published final MP4/QC Release and uploaded Actions evidence.
- **Final Release:** `20-fruits-world-class-v7-4` — https://github.com/sanskaroot/root-media-cloud/releases/tag/20-fruits-world-class-v7-4
- **MP4:** `20-fruits-world-class.mp4`, 12,498,545 bytes. SHA-256: `72fd5c2e1656c8f427f5c32f48505e7bd7d44029b683859c080b5d3dbf8b729b`.
- **Technical QC:** 1920×1080, 30 fps, H.264 + AAC, 156.667 sec final duration vs 156.652 sec narration (15 ms delta), full decode PASS; 157 one-fps samples; mean absolute frame difference 1.593, threshold >1.0 passed; HyperFrames lint 0 errors / 0 warnings.
- **Evidence artifact:** `20-fruits-world-class-render-evidence`, artifact ID `18326738810`, contains MP4 and ffprobe/motion/hash reports.
- **Human review caveat:** CI motion QC is a coarse numerical movement check only. It does not validate all fruit images, spellings, Hindi labels, pronunciation, scene sequencing or educational clarity. Human visual and listening review remains pending/not claimed.
- **Duration:** actual narration 156.652 sec; final muxed video 156.667 sec. Previous 05:41 target was not supported by generated narration. Do not stretch voice or pad with silence to force stale target. Reconcile storyboard timings against measured voice before future generation.

### Mandatory repeatable process for every narrated film
1. Register-first: read both registers plus script/storyboard/design/credits and previous successful workflows; define exact scope, asset inventory, versions, cost boundary and QC gates.
2. Lock script, pronunciation, language, segment count, scene mapping, captions, aspect ratio and version hash. Check expected runtime against measured/estimated speech duration.
3. Run a **voice-only workflow**. No video rendering or renderer setup in this job. Use the approved provider and known profile only.
4. Validate all individual voice segments, segment order/count, durations, audio decode, mastering and BGM. Save every segment plus master, BGM, voice manifest, scene/reel manifest, provider/profile, duration and SHA-256.
5. Publish to a dedicated immutable/versioned voice Release and upload an independent Actions artifact backup. Read back assets; verify count, sizes, manifest and every hash.
6. Voice Release gate must pass before a separate render workflow can start. If any asset is missing or corrupt, stop and recover; do not silently regenerate.
7. Render-only workflow downloads the canonical Release and verifies all hashes and metadata before renderer setup. No Maya2, Modal secrets, TTS function, voice fallback or voice-builder path is allowed in render workflow.
8. Prepare visuals from storyboard and scene manifest. Use registered Explainer Engine v7.4 / Meta Muse + HyperFrames + GSAP; bundle GSAP locally and declare the exact Devanagari font-face. Run lint before render.
9. Render silent video independently. Then mux the already verified voice and BGM with FFmpeg. Voice is the authoritative timeline; no speech time-stretch or filler silence.
10. QC: lint; 1920×1080/30fps; H.264/AAC; duration and audio sync; full decode; motion sampling; scene/content count; file size and SHA-256. Human review remains separate.
11. Publish MP4 and QC/hash evidence to a distinct video Release and a backup Actions artifact. Read back Release and verify asset metadata.
12. Update MASTER_REGISTER and this production register with all exact run/job/commit IDs, tags, hashes, metrics, failures and fixes. Final report only evidence-backed status.
13. Retry only the failed stage. Never call paid voice generation after a downstream failure. Reuse the canonical hash-verified voice cache. Ask explicit user approval for any missing paid segment; never overwrite a valid Release.

### Failure log / permanent prevention
- Earlier Maya2 failure: leading backslash before GitHub secret expression caused malformed `\\https` URL. Keep `${{ secrets.MODAL_VOICE_URL }}` and API key expressions unescaped in workflow YAML; validate shape without printing secrets.
- Earlier voice failure: guessed voice alias. Reuse registered and previously proven `default` profile only.
- Earlier HyperFrames lint: GSAP parent-traversal path; use project-local `assets/vendor/gsap.min.js`.
- Earlier HyperFrames lint: Noto Sans Devanagari lacked matching @font-face; bundle WOFF2 and declare @font-face.
- Earlier npm ENOENT: npm was run inside `assets/vendor` without package.json; install in an explicit temporary prefix and copy required assets.
- Earlier combined workflow lost access to already generated TTS assets after downstream failure. Permanent fix: voice-only Release first, render-only workflow second.
- Timeline mismatch: measured 156.652 sec, not 05:41. Never silently stretch speech or invent padding.
- **Hard rule:** GENERATE VOICE ONCE → SAVE DURABLY → VERIFY HASH → RENDER SEPARATELY → MUX → QC → PUBLISH. Downstream retries must not regenerate voice.

### Status
- **GREEN:** voice stage, canonical voice cache, cache download/hash verification, separate video render, mux, automated QC, final MP4 Release and evidence artifact all succeeded.
- **PARTIAL for editorial review only:** no human visual/listening review is evidenced in CI; technical pass is not a claim that every visual or pronunciation is perfect.
