# Wang Deshun Biography Short — Production Registration

**Date:** 2026-12-31  
**Repository:** `sanskaroot/root-media-cloud`  
**Status:** REGISTERED — storyboard and asset research in progress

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
- Apply voice benchmark v3.0 only if the self-hosted LoRA endpoint and required secrets are already available at zero additional cost. Never invoke paid Modal Model APIs or incur new billing.
- If the existing clone endpoint is unavailable, use a free fallback already supported by the repository; do not claim cloned voice was used unless verified.
- Follow v7.4 sentence-to-scene zero-repeat, motion cadence, caption and QC requirements, adapted to portrait format.
- Prefer GitHub Actions rendering and existing repository tooling; do not render heavily on the user's low-resource laptop.
- Use GitHub Releases for final media delivery; do not upload bulky render outputs as Actions artifacts.
- No new credentials, paid services, public upload, or channel mutation.

## Register-first implementation plan
1. Inspect existing v7.4 short-video workflows, scene builders, voice client, caption/QC tools and reusable assets; follow `Agent.md` and `.claude/skills/root-video/SKILL.md`.
2. Search for authentic subject photos/video with explicit free reuse terms; download only verified assets and preserve source/license metadata.
3. Verify biographical claims from reliable public sources before locking the script.
4. Prepare `script.md`, `storyboard.md`, `design.md`, `credits.md`, and `film.json` with sentence/word-level motion mapping.
5. Implement only the minimum reusable workflow/assets needed for this production; use free Edge TTS fallback unless a zero-cost cloned voice endpoint is already proven.
6. Render a 20–30 second preview first, inspect it and request user approval before full render.
7. Run syntax, voice, audio, full-decode, caption and motion QC; report actual evidence only.
8. Commit and publish a final Release asset only after the production passes QC.

## Safety and execution boundary
- No paid API call, secret read/write, public YouTube upload, release deletion, or destructive action is authorized by this registration.
- A manually scoped preview workflow may be dispatched only after its source and workflow are committed; full render requires approval of the preview.
- Existing credentials may be referenced by secret name only; never expose values.
- No claim of completion until the final MP4 is rendered, decoded and QC evidence is available.

## Initial status
**REGISTERED.** Initial register committed. The user's follow-up requires sentence/word-synced motion graphics and authentic, rights-cleared Wang Deshun imagery/footage. No video render or public upload is yet complete.

---

## Root-Cause Mistake Log & Mandatory Correct Method (Audited 2026-12-31)

### Mistakes Found in Repeated Failed Runs (`52866385211`, `52863391692`, `52859920446`, `52851867571`)
1. **CRITICAL BUG — `afade=t=out:d=0.018` without `st=` muted 100% of audio (`Too few aligned words (0)` in Run `52866385211`):**
   - In `build_wang_deshun.py` on `feat/wang-deshun-short-20261231`, the per-segment FFmpeg command used:
     `"silenceremove=...,afade=t=in:d=0.012,afade=t=out:d=0.018"`
   - In FFmpeg, `afade=t=out:d=0.018` **without `st=<start_time>`** defaults `st=0.0`, fading the entire clip to **0% volume (complete silence) after 18 milliseconds**!
   - As a result, `voice_mastered.wav` was 30.90s of pure silence, and `faster-whisper` (`vad_filter=True`) exited in `0.06s` with **`0` words** (`RuntimeError: Too few aligned words (0)`).
2. **Timing Drift Bug (`1.00x` scene timings vs `1.08x` mastered audio):**
   - `build_wang_deshun.py` recorded `timed` (`start`, `end`, `duration`) from `duration(wav)` at `1.00x` BEFORE `master_broadcast_voice(raw, voice, speed=1.08)` sped the audio up by `1.08x` (`36.32s -> 30.90s`), causing an 8% timing mismatch between scenes and Whisper words.
3. **192 kHz Upsample from `loudnorm`:**
   - `master_broadcast_voice()` lacked `-ar 48000` for `.wav` output, causing `loudnorm` to output `192,000 Hz` WAVs (now fixed in `clone_client.py`).
4. **Earlier Mistakes (Already Recorded):**
   - Passing `voice_name="suraj_v1"` instead of `voice_name="default"` (`suraj_v1` is auto-loaded by Modal server; `/default.wav` is the reference WAV).
   - Unpinned `faster-whisper` pulling `av>=19` (fixed by `faster-whisper==1.2.1 av==18.1.1`).
   - Using `with requests.get(...)` on a `curl_cffi` `Response` in `download_assets.py`.

### Mandatory Correct Method (Copy-Paste Ready)
1. **Per-Segment End Fade-Out (NEVER use `afade=t=out` without `st=`):**
   ```python
   run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af",
        "silenceremove=start_periods=1:start_duration=0.04:start_threshold=-46dB,"
        "afade=t=in:d=0.012,areverse,afade=t=in:d=0.018,areverse",
        "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(wav)])
   ```
2. **Keep `timed` Scene Timestamps Synchronized with `speed=1.08`:**
   - Either apply `atempo=1.08` per segment before measuring `duration(wav)` (and call `master_broadcast_voice(raw, voice, speed=1.0)`), **OR** scale every `timed` `start`/`end` offset by the exact `master_duration / raw_duration` ratio after `master_broadcast_voice(..., speed=1.08)`.
3. **Audio Non-Silence Gate Before Whisper:**
   - Verify `voice_mastered.wav` has real speech loudness (`I > -30.0 LUFS` via `ffmpeg -af ebur128`) before running `faster-whisper`.
4. **Run `faster-whisper` on `48 kHz` WAV (`vad_filter=False` or `min_silence_duration_ms=400`):**
   - With `clone_client.py` outputting `-ar 48000`, `WhisperModel("small", device="cpu", compute_type="int8")` extracts full word timestamps cleanly.



## Standalone Maya2 TTS audio — REGISTER FIRST — 2026-12-31
- **USER REQUEST:** Generate and deliver the complete existing Wang Deshun Hindi narration as a standalone MP3 first. Do not begin video audio replacement until the MP3 has been generated and QC/read-back verified.
- **SOURCE:** `videos/wang-deshun-biography/script.md` on `feat/wang-deshun-short-20261231`; use its exact UTF-8 script without rewriting or shortening.
- **VOICE:** Existing Maya2 Native v4.0 endpoint; `voice_name=suraj_maya2`, `language_id=hi`, `exaggeration=0.45`, `cfg_weight=0.55`, `temperature=0.65`, `seed=42`; use existing `MODAL_VOICE_API_KEY` secret by name only and `clone_client.master_broadcast_voice(..., speed=1.0)`.
- **OUTPUT:** MP3, 48 kHz mono, 192 kbps; write QC JSON including source script SHA-256, audio SHA-256, duration, byte size, stream metadata and full-decode result. Publish directly to dedicated Release tag `wang-deshun-maya2-tts`; no Actions artifacts.
- **SEPARATION:** This phase only creates the MP3. Do not download, edit, mux, overwrite or replace audio in the Wang sung source video during this phase. Video replacement is a separate user-confirmed next stage.
- **SECURITY:** No new secret, paid API, voice retraining, Azure/Edge TTS, public YouTube upload, Release deletion or source mutation.
- **STATUS AT REGISTRATION:** REGISTERED; implementation and hosted synthesis pending.


## Standalone TTS QC repair — REGISTER FIRST — 2026-12-31
- **Observed failure:** Run `52927597984` completed Maya2 synthesis and MP3 mastering, then failed at the stream metadata gate because `ffprobe` JSON represents `sample_rate` as the string `"48000"`, while the workflow compared it to integer `48000`.
- **Repair:** Normalize `sample_rate` and `channels` to integers before comparisons; preserve codec, duration, full-decode and exact script-hash gates. Keep the same Maya2 voice and synthesis parameters.
- **Recovery boundary:** The failed run did not publish the MP3 to the dedicated Release. A corrected run may synthesize again using the same registered endpoint; no source video changes.
- **Verification:** Require a successful new Actions run and confirm both MP3 and QC JSON assets in Release `wang-deshun-maya2-tts` before marking complete.
- **Status:** REPAIR REGISTERED; implementation pending.

- **Implementation committed:** QC now integer-normalizes `ffprobe` `sample_rate` and `channels` for validation and records integer values in QC JSON. Workflow commit: `254d2b6ec02b1bc46ac7e446d43747ef4312ad61`.
- **Current verification:** New push-triggered run pending discovery; do not mark audio complete until Release asset read-back and QC evidence pass.


## Video audio replacement — REGISTER FIRST — 2026-12-31
- **USER APPROVAL:** User explicitly approved replacing the audio in the existing 85-year-old Wang Deshun video with the newly generated Maya2 Native v4.0 narration.
- **SOURCE VIDEO:** Release tag `wang-deshun-maya2-final`; asset `wang-deshun-maya2-final.mp4` (26,662,770 bytes; asset SHA-256 `5e13b656cf2146f22c8cb9a35bcaa5a6b52be12544bdb0ccb5405f9f4e56675b`). Preserve its visual stream; do not map its existing audio.
- **REPLACEMENT AUDIO:** Release tag `wang-deshun-maya2-tts`; asset `wang-deshun-maya2-hindi-tts.mp3` (2,540,780 bytes; asset SHA-256 `e87826716a00a3a2ed8dfcf1a19446b8b4918840b1168b7252c29766f5c9ac69`). QC JSON asset `wang-deshun-maya2-tts-qc.json` also published.
- **IMPLEMENTATION:** Reuse the proven FFmpeg re-voice pattern from `.github/workflows/antigravity-maya2-revoice.yml`, but bind only the exact Wang Deshun source/audio assets. Map source video stream plus new MP3 audio stream; discard source audio. Preserve full narration at speed 1.0 with no trimming; loop the visual stream only if required to cover narration. H.264/AAC, 1080x1920, 30fps, yuv420p, 48kHz audio.
- **QC GATES:** Verify input hashes, MP3 decode, exactly one video and one audio stream, output duration within 1.2s of narration, H.264/AAC metadata, full MP4 decode, output SHA-256 and QC JSON.
- **DELIVERY:** Publish to a new dedicated Release tag `wang-deshun-maya2-revoiced`; do not overwrite/delete the existing source Release or standalone TTS Release.
- **SECURITY / EXECUTION BOUNDARY:** GitHub Actions + FFmpeg only; no new secrets, paid APIs, Azure, local heavy rendering, YouTube upload, or source-release mutation. YouTube upload remains a separate SYA uploader task.
- **STATUS:** REGISTERED — implementation not yet started. Register-first gate satisfied before workflow creation.

- **Trigger observation:** Workflow file commit `7d7f96987f5275e4f656d77e773b7408efc893e6` was accepted and workflow is active, but GitHub Actions returned zero runs for that head SHA. Before changing implementation, record a trigger-only retry: make a no-behavior-change workflow comment commit to cause a fresh push event; verify the resulting run before claiming execution.
- **Trigger retry status:** REGISTERED; no media processing has run yet.


## Re-voice QC repair — REGISTER FIRST — 2026-12-31
- **Failed run:** `52929850156` (`https://github.com/sanskaroot/root-media-cloud/actions/runs/52929850156`), job `163869705854`.
- **Verified progress:** Both exact registered inputs downloaded and SHA-256 checks passed. Maya2 MP3 fully decoded. FFmpeg rendered the complete 105.814s narration with the source audio excluded; final decode stage was reached.
- **Root cause:** QC incorrectly hard-coded 1080x1920, but the actual registered `wang-deshun-maya2-final.mp4` is 720x1280 at 30fps. The render correctly retained 720x1280; the QC assertion was wrong and blocked Release publication.
- **Repair:** Compare output width/height against the probed source video dimensions in `output/source-video-probe.json`; preserve source dimensions rather than assuming 1080x1920. Keep all other checks unchanged.
- **Boundary:** No Release was published by failed run. Re-run after the registered QC repair; do not alter either source release or standalone audio release.
- **Status:** REPAIR REGISTERED; implementation pending.


## Video audio replacement — VERIFIED GREEN — 2026-12-31
- **Workflow run:** `52930095670` — completed / success. https://github.com/sanskaroot/root-media-cloud/actions/runs/52930095670
- **Root cause fixed:** First run `52929850156` correctly downloaded inputs and rendered, but a hard-coded 1080x1920 QC check rejected the actual 720x1280 source. Registered and fixed QC to compare output dimensions with probed source dimensions.
- **Exact inputs:** Source MP4 SHA-256 `5e13b656cf2146f22c8cb9a35bcaa5a6b52be12544bdb0ccb5405f9f4e56675b`; replacement MP3 SHA-256 `e87826716a00a3a2ed8dfcf1a19446b8b4918840b1168b7252c29766f5c9ac69`. Both input hash checks passed.
- **Audio replacement:** Source video audio was not mapped; fresh Maya2 MP3 was the only audio input. Narration was not trimmed or sped up. Source visuals looped to cover full narration.
- **QC PASS:** narration `105.814s`; final `105.833s` (difference `0.019s`); H.264 720x1280 at 30fps; AAC 48kHz mono; exactly one video and one audio stream; full FFmpeg decode PASS.
- **Output:** `wang-deshun-maya2-revoiced.mp4`, 29,333,362 bytes; SHA-256 `e17f4014a213e3e94c5265ea1fed3289669b58cc83bc78677752158e39381198`.
- **Release:** https://github.com/sanskaroot/root-media-cloud/releases/tag/wang-deshun-maya2-revoiced — MP4, QC JSON and SHA-256 assets verified uploaded.
- **Security/execution boundary:** GitHub Actions + FFmpeg only; no new secrets, paid APIs, Azure, local rendering, YouTube upload, or source Release mutation.
- **Status:** GREEN — replacement MP4 and QC verified. YouTube upload remains separate and was not performed.

## YouTube upload — SYA Lean — REGISTER FIRST — 2026-12-31
- **USER APPROVAL:** User explicitly requests uploading the finished re-voiced Wang Deshun video to YouTube with title, description, hashtags and tags, using the same existing SYA uploader.
- **UPLOADER REUSE:** Use existing `.github/workflows/sya-lean-private-upload.yml` contract and the same `tools/youtube-uploader/upload.py` implementation. Do not use a different uploader, direct YouTube API from ChatGPT, or add credentials.
- **EXACT INPUT:** Release tag `wang-deshun-maya2-revoiced`; asset `wang-deshun-maya2-revoiced.mp4`; SHA-256 `e17f4014a213e3e94c5265ea1fed3289669b58cc83bc78677752158e39381198`.
- **TITLE:** `85 साल की उम्र में पायलट बने! वांग देशुन की कहानी आपको जगा देगी 🔥 #Shorts`
- **DESCRIPTION:** `क्या सफलता की कोई उम्र होती है? वांग देशुन की जिंदगी इस सवाल का दमदार जवाब है! 🔥\n\n44 साल की उम्र में अंग्रेज़ी सीखी, 50 की उम्र में फिटनेस शुरू की, 79 साल की उम्र में पहली बार रैंप पर उतरे और 85 साल की उम्र में उड़ान का सपना पूरा करने की दिशा में कदम बढ़ाए।\n\nयह कहानी सिर्फ एक मॉडल या अभिनेता की नहीं—यह हिम्मत, अनुशासन और कभी हार न मानने की सोच की कहानी है।\n\nआपकी उम्र चाहे जो हो, शुरुआत आज भी हो सकती है।\n\nऐसी ही प्रेरक कहानियों के लिए Sanskaroot को Subscribe करें।\n\n#WangDeshun #वांगदेशुन #AgeIsJustANumber #NeverGiveUp #MotivationHindi #HindiShorts #Sanskaroot #Shorts`
- **TAGS:** `Wang Deshun, Wang Deshun motivation, Wang Deshun story, 85 year old model, 85 year old pilot, never give up, age is just a number, success at any age, inspirational story, motivational story hindi, hindi motivation, life motivation, fitness after 50, runway model, Chinese model, वांग देशुन, वांग देशुन की कहानी, उम्र कोई बाधा नहीं, कभी हार मत मानो, प्रेरणादायक कहानी, Hindi Shorts, motivational shorts, Sanskaroot`
- **VISIBILITY:** Private upload using the existing SYA Lean private-upload workflow. No scheduled/public release; no made-for-kids declaration.
- **IDEMPOTENCY:** Request ID `WANG-DESHUN-MAYA2-20261231`; check existing ledger before upload. Never retry a completed/recorded upload.
- **TRIGGER PLAN:** Because the GitHub connector has no workflow-dispatch action, add a one-purpose push-triggered workflow that calls the exact same uploader script, using existing YouTube secrets. Trigger only on its own workflow file commit.
- **QC:** Exact Release tag and asset, minimum MP4 size, MP4 signature, ffprobe video/audio and duration, uploader py_compile and dependencies, YouTube response video ID, ledger commit. Verify run logs and ledger before reporting success.
- **SECURITY:** No new secrets, no paid services, no public visibility, no alternate uploader, no source Release mutation.
- **STATUS:** REGISTERED — uploader implementation and execution pending.

- **Trigger observation:** The dedicated workflow is active, but its initial file-creation push did not create a run. Register a no-behavior-change trigger retry commit; the next push to the workflow path should invoke the exact same uploader. No YouTube API call has occurred yet.
- **Trigger retry status:** REGISTERED.


## SYA upload workflow repair — REGISTER FIRST — 2026-12-31
- **Failed run:** `52930940000`; exact Release MP4 download and SHA-256 verification passed.
- **Root cause:** The dedicated one-purpose workflow did not install FFmpeg before running `ffprobe`/`ffmpeg`; the runner returned `ffprobe: command not found`. No Python uploader step ran and no YouTube API request was made.
- **Repair:** Add the same FFmpeg installation step used by the existing SYA Lean workflow before technical QC. Do not change the title, description, tags, request ID, input Release, uploader script or private visibility.
- **Status:** REPAIR REGISTERED; implementation pending.

- **Repair implementation:** Added FFmpeg installation before `ffprobe` QC in workflow commit `06ee542cbaf5480a6086d4ba157824d2fc1a30b8`.
- **Trigger observation:** The workflow run triggered by the earlier no-op commit `56df2f5` still used the prior workflow revision and failed at missing FFmpeg. Register a second no-behavior-change trigger retry to execute the corrected workflow revision.
- **Status:** FFmpeg repair committed; corrected run pending.


## YouTube upload — VERIFIED GREEN — 2026-12-31
- **Uploader reused:** Existing SYA Lean Python uploader `tools/youtube-uploader/upload.py`; no alternate upload client and no new credentials.
- **Successful run:** `52931006964` — completed / success. https://github.com/sanskaroot/root-media-cloud/actions/runs/52931006964
- **Input:** Release `wang-deshun-maya2-revoiced`, asset `wang-deshun-maya2-revoiced.mp4`; SHA-256 verified before upload as `e17f4014a213e3e94c5265ea1fed3289669b58cc83bc78677752158e39381198`.
- **Metadata:** Title and description with hashtags and tags as registered in this section; category 27 Education; made_for_kids false.
- **YouTube result:** `UPLOAD_SUCCESS` — https://www.youtube.com/watch?v=9mQWcxSbbzU
- **Visibility:** Private. No public or scheduled publication requested or performed.
- **Idempotency ledger:** `upload-ledger/youtube/WANG-DESHUN-MAYA2-20261231.json` committed and read back; video ID `9mQWcxSbbzU`; privacy `private`; release and asset match the registered inputs.
- **Earlier failures:** `52930940000` failed because FFmpeg was missing; `52930972117` used the same pre-repair revision. Registered and repaired by installing FFmpeg before technical QC. No YouTube upload call occurred in those failed runs.
- **Duplicate guard:** A second queued trigger exists from the retry commit, but the same request ID is enforced by the uploader ledger; after the first successful upload it must take the `IDEMPOTENT_SKIP` path rather than create another video.
- **Status:** GREEN — YouTube video uploaded privately; video ID and ledger verified. Public release not performed.
