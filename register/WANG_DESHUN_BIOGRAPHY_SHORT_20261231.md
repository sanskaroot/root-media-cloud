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
