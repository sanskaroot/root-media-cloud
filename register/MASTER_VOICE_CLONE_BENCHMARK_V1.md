# Master Voice Clone Benchmark v1.0 — Sanskaroot Default TTS (`sanskaroot-voice-v1`)

**Status:** **LOCKED & MANDATORY FOR ALL VIDEOS (Approved by User: 2026-12-29)**  
**Primary Engine:** `explainer-engine-v6/voice-clone-modal/modal_voice_clone.py` (`sanskaroot-voice-cloner`)  
**Client Helper:** `explainer-engine-v6/voice-clone-modal/clone_client.py`

---

## 1. Benchmark Audio Specification (Locked Reference)

- **Source Reference Recording:** `Track-9.m4a` (`40.23s` raw, 84-word Hindi+English phonetic panagram covering A–Z, `अ–अः`, `क–ह`, `ड़, ढ़`, `क्ष, त्र, ज्ञ, श्र`).
- **Cleaned Master Voiceprint (`sanskaroot-voices:/default.wav`):**
  - Trimmed active speech window: `2.42s – 37.85s` (`35.43s`)
  - Pre-processing chain: `highpass=f=75, afftdn=nf=-28, afade=in/out, loudnorm=I=-16.0:TP=-1.5`
  - Format: `24,000 Hz`, `mono`, `pcm_s16le` WAV
- **Verified Benchmark Output (`cloned_test_mastered.mp3`):**
  - Test prompt: `"नमस्ते दोस्तों! आज हम देखेंगे कि एआई और ऑटोमेशन से एक शानदार हिंदी एक्सप्लेनर वीडियो कैसे बनता है।"`
  - Raw T4 GPU synthesis: `7.32s` duration, `24 kHz mono`, `702,800 bytes`, `-17.4 LUFS`, `LRA 5.5 LU` (generated in `~5s` on Nvidia T4).
  - Broadcast-mastered output: `highpass=f=75`, `equalizer=f=300:t=q:w=1.2:g=-2`, `equalizer=f=3200:t=q:w=1.4:g=2`, `loudnorm=I=-14.0:TP=-1.5:LRA=7`, `libmp3lame -b:a 192k` (`7.37s`, `173 KB`).

---

## 2. How It Was Built (Exact Reproducible Pipeline)

1. **Modal Account & Zero-Bill Guardrails:**
   - Plan: Modal Starter (`$30.00/mo` included compute credits).
   - **Mandatory Safety Caps:** `Spend Limit = $0` + `Usage Limit = $25.00` (`$5` buffer against metering lag; `$0` out-of-pocket card charges).
   - **Strict Rule:** Never call Modal's token-billed `Model APIs` (not covered by compute credits); use only self-hosted `Functions & Servers`.
2. **Container & Model Stack (`modal_voice_clone.py`):**
   - GPU: `Nvidia T4` (`$0.000150/sec`), `scaledown_window=30`.
   - Dependencies: `torch==2.6.0`, `chatterbox-tts==0.1.7`, `peft==0.18.0`, `fastapi==0.124.4`.
   - Persistent Modal Volumes:
     - `sanskaroot-voices` → stores `/default.wav` (master voiceprint).
     - `chatterbox-hf-cache` → caches Hugging Face model weights for fast cold starts.
   - Authentication: Modal Secret `sanskaroot-voice-secret` validated via `x-api-key` / `Authorization: Bearer` header on `@modal.fastapi_endpoint(method="POST")`.
3. **GitHub Actions Integration:**
   - Deployed endpoint: `https://srjsings--sanskaroot-voice-cloner-voicecloner-generate.us-east.modal.run`
   - GitHub Repository Secrets configured: `MODAL_VOICE_URL` and `MODAL_VOICE_API_KEY`.

---

## 3. Mandatory Usage Rules for All Future Videos

1. **Default Voice for Every Production:**
   - Every new Hindi/Hinglish explainer, reel (`v7.0`, `v7.1`, `v7.3`), or documentary MUST call `MODAL_VOICE_URL` (`voice="default"`, `language_id="hi"`, `exaggeration=0.55`, `cfg_weight=0.45`) via `explainer-engine-v6/voice-clone-modal/clone_client.py` unless the user explicitly asks for another voice.
2. **Chunking Long Scripts (No Long-Tail Artifacts):**
   - Split multi-sentence scripts into natural **1–2 sentence chunks (`<= 220 chars`)** before calling `call_modal_clone()`.
   - Concatenate chunks with `120–180 ms` natural pauses, then run `master_broadcast_voice(..., speed=1.05)` to hit **`-14.0 LUFS`**.
3. **Word-Level Caption Sync:**
   - Always pass the final mastered voice file through `faster-whisper` to extract exact word-level timestamps for animated captions.
4. **Automatic Fallback Chain:**
   - `Modal Cloned User Voice` (Primary) → `Azure SSML (hi-IN-MadhurNeural / hi-IN-SwaraNeural)` under `450k/mo` F0 cap → `edge-tts` (Emergency).
