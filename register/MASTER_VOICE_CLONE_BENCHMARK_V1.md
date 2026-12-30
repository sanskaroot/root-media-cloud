# Master Voice Clone Benchmark v1.0 — Sanskaroot Default TTS (`sanskaroot-voice-v1`)

**Status:** **LOCKED & MANDATORY FOR ALL VIDEOS (Approved by User: 2026-12-29)**  
**Primary Engine:** `explainer-engine-v6/voice-clone-modal/modal_voice_clone.py` (`sanskaroot-voice-cloner`)  
**Client Helper:** `explainer-engine-v6/voice-clone-modal/clone_client.py`

---

## 1. Benchmark Audio Specification (Locked Reference v2)

- **Source Reference Recording:** `Track-10.m4a` (`17.24s` raw Golden Hindi Documentary sample; `Track-9.m4a` archived as `/default_v1_track9.wav`).
- **Cleaned Master Voiceprint (`sanskaroot-voices:/default.wav`):**
  - Trimmed active speech window: `1.18s – 14.68s` (`13.44s` — optimal `10–15s` Chatterbox conditioning window, zero leading/trailing silence)
  - Pre-processing chain: `highpass=f=75, afftdn=nf=-28, afade=in/out, loudnorm=I=-16.0:TP=-1.5`
  - Format: `24,000 Hz`, `mono`, `pcm_s16le` WAV (`645,070 bytes`)
- **Locked Anti-Drift Generation Parameters:**
  - `seed=42` (`torch.manual_seed` + `cuda.manual_seed_all` locked per chunk for consistent voice across 2+ min videos)
  - `exaggeration=0.45`, `cfg_weight=0.55`, `temperature=0.65`, `language_id="hi"`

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
     - `sanskaroot-voices` → stores `/default.wav` (master voiceprint) and `/benchmark/cloned_test_mastered.mp3`.
     - `chatterbox-hf-cache` → caches Hugging Face model weights for fast cold starts.
   - Authentication: Modal Secret `sanskaroot-voice-secret` validated via `x-api-key` header on `@modal.fastapi_endpoint(method="POST")`.
3. **GitHub Actions Integration:**
   - Deployed endpoint: `https://srjsings--sanskaroot-voice-cloner-voicecloner-generate.us-east.modal.run`
   - GitHub Repository Secrets configured: `MODAL_VOICE_URL` and `MODAL_VOICE_API_KEY`.

---

## 3. Mandatory Usage Rules for All Future Videos

1. **Default Voice for Every Production:**
   - Every new Hindi/Hinglish explainer, reel (`v7.0`–`v7.4`), or documentary MUST call `MODAL_VOICE_URL` (`voice="default"`, `language_id="hi"`, `exaggeration=0.45`, `cfg_weight=0.55`, `temperature=0.65`, `seed=42`) via `explainer-engine-v6/voice-clone-modal/clone_client.py` unless the user explicitly asks for another voice.
2. **Professor-Of-How-Matched Dry Crisp Studio EQ & Zero-Beep Flow (`clone_client.py`):**
   - Split multi-sentence scripts into natural **1–2 sentence chunks (`<= 220 chars`)** before calling `call_modal_clone()`.
   - Trim every chunk's trailing EOS glitch (`silenceremove`) + apply **`12ms` fade-in & `18ms` fade-out** (`areverse,afade=t=in:d=0.018,areverse`) and join with **`90ms` natural pauses** (zero per-sentence SFX beeps!).
   - Master via `master_broadcast_voice(..., speed=1.08)`:
     - `highpass=f=90` → `afftdn=nf=-26` → `agate=threshold=-36dB:ratio=3.0:attack=5:release=85` (zero room echo) → `equalizer=f=350:w=1.1:g=-4.5` → `equalizer=f=3500:w=1.5:g=3.2` → `treble=g=4.5:f=6800` → `acompressor=threshold=-12dB:ratio=1.8` → `loudnorm=I=-14.0:LRA=7.0:TP=-1.5`.
   - Keep BGM ultra-subtle (`lowpass=f=320,volume=0.08`, deep `sidechaincompress`) so voice remains 100% dry and echo-free.
3. **Word-Level Caption Sync & Channel Branding:**
   - Always pass the final mastered voice file through `faster-whisper` to extract exact word-level timestamps for animated captions.
   - **Channel CTA Lock:** Always brand end cards and spoken CTAs as **"Suraj Singh" / "सूरज सिंह"** (`"Suraj Singh को सब्सक्राइब कीजिए"` / `"🔔 SUBSCRIBE • Suraj Singh"`), never "Root Media Cloud".
4. **Automatic Fallback Chain:**
   - `Modal Cloned User Voice` (Primary) → `Azure SSML (hi-IN-MadhurNeural / hi-IN-SwaraNeural)` under `450k/mo` F0 cap → `edge-tts` (Emergency).
