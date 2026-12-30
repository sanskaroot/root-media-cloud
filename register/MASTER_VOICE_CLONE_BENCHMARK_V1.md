# Master Voice Clone Benchmark v3.0 — Suraj Singh LoRA (`suraj_v1` + Track-12 + Claude/King Matched EQ)

**Status:** **LOCKED & MANDATORY FOR ALL VIDEOS (Updated: 2026-12-30)**  
**Primary Engine:** `explainer-engine-v6/voice-clone-modal/modal_voice_clone.py` (`sanskaroot-voice-cloner`)  
**LoRA Trainer:** `explainer-engine-v6/voice-clone-modal/lora_train_modal.py` (`suraj_v1` on Modal A10G)  
**Client & Mastering Helper:** `explainer-engine-v6/voice-clone-modal/clone_client.py`  
**Bilingual Training Script:** `explainer-engine-v6/voice-clone-modal/lora_training_script.md` (`75 lines`, 12-min Hindi+English)  
**Live Benchmark Sample MP3:** `https://srjsings--sanskaroot-voice-cloner-download-benchmark.us-east.modal.run` (`346 KB`, `GET 200`)

---

## 1. Benchmark Model & Voiceprint Specification (LoRA v3.0)

- **Trained PEFT LoRA Adapter (`sanskaroot-voices:/lora/suraj_v1`):**
  - Base model: `ChatterboxMultilingualTTS` (`T3 LLaMA` attention projections `q_proj, k_proj, v_proj, o_proj`, `r=16`, `lora_alpha=32`, `3.93M` trainable params = `0.78%`).
  - Training dataset: `Track-12.m4a` (`12m 48.5s`, trimmed `3.80s–765.10s`, cleaned `24 kHz mono`) sliced on Modal A10G via `faster-whisper` into **`124` bilingual clips** (`96` Hindi/Hinglish + `28` Pure English = `10.26 min` pure speech).
  - Training run: `12` epochs × `124/124` steps on Modal A10G; loss converged smoothly **`4.4181 → 1.4653`**.
  - **Auto-loaded at startup:** `VoiceCloner.load_model()` automatically attaches `/voices/lora/suraj_v1` whenever present.
- **Cleaned Master Reference Voiceprint (`sanskaroot-voices:/default.wav`):**
  - `14.0s` dry `24 kHz mono PCM WAV` extracted from cleaned `Track-12` (`/default_v3_track12.wav`; previous `Track-10` and `Track-9` archived on Volume).
- **Locked Anti-Drift Parameters (Same Quality on 30s Shorts & 15-Min Long Videos):**
  - `seed=42` (re-seeded before **every** sentence chunk via `random.seed`, `torch.manual_seed`, `cuda.manual_seed_all`).
  - `exaggeration=0.45`, `cfg_weight=0.55`, `temperature=0.65`.
  - `language_id="hi"` for Hindi/Hinglish sentences; `language_id="en"` for pure English sentences.

---

## 2. Claude & King Matched Zero-Echo, Zero-Beep Mastering Chain (`clone_client.py`)

Measured 5-band acoustic match against `Claude.m4a` and `King.mp3` (Professor of How):

| Track | Sub (`<100Hz`) | Body (`100–300Hz`) | Mud (`300–600Hz`) | Presence (`1.5–5kHz`) | Air (`5–12kHz`) |
|---|---|---|---|---|---|
| `Claude.m4a` | `-12.8 dB` | `-4.6 dB` | `-7.4 dB` | **`-7.0 dB`** | `-9.7 dB` |
| `King.mp3 (PoH)` | `-10.4 dB` | `-4.6 dB` | `-5.9 dB` | `-9.9 dB` | `-9.8 dB` |
| **`Suraj LoRA v3.0`** | **`-12.9 dB`** | **`-4.0 dB`** | **`-7.1 dB`** | **`-7.1 dB`** | **`-7.9 dB`** |

**Exact FFmpeg Filter Chain (`master_broadcast_voice(..., speed=1.08)`):**
```text
atempo=1.08,
silenceremove=start_periods=1:start_duration=0.04:start_threshold=-46dB,
highpass=f=95,
afftdn=nf=-26,
agate=threshold=-36dB:ratio=3.0:attack=5:release=85,
equalizer=f=220:t=q:w=1.2:g=-1.2,
equalizer=f=380:t=q:w=1.1:g=-5.2,
equalizer=f=2800:t=q:w=1.2:g=4.2,
treble=g=1.8:f=6800:width_type=q:width=0.7,
acompressor=threshold=-12dB:ratio=1.8:attack=10:release=110,
loudnorm=I=-14.5:LRA=4.0:TP=-2.0
```

---

## 3. How Any Agent Should Use Modal for Long & Short Videos (Zero Beep / Zero Echo / Zero Drift)

1. **Calling via GitHub Actions / Python (`MODAL_VOICE_URL` + `MODAL_VOICE_API_KEY`):**
   ```bash
   python3 explainer-engine-v6/voice-clone-modal/clone_client.py \
     --script-file script.txt \
     --out voice_mastered.mp3 \
     --voice-name default \
     --language-id hi \
     --exaggeration 0.45 \
     --cfg-weight 0.55 \
     --speed 1.08
   ```
   Or import `call_modal_clone` + `master_broadcast_voice` directly from `explainer-engine-v6/voice-clone-modal/clone_client.py`.
2. **Calling via Modal CLI (from devbox):**
   ```bash
   modal run explainer-engine-v6/voice-clone-modal/modal_voice_clone.py \
     --voice-file none --voice-name default --language-id hi \
     --text "आपकी स्क्रिप्ट यहाँ..." --out raw.wav
   ```
   Then run `master_broadcast_voice(Path("raw.wav"), Path("out.mp3"), speed=1.08)` so the exact Claude/King EQ is applied.
3. **Long-Video Rule (1 min to 15+ min without quality change or beeps):**
   - **Chunking:** Split scripts into `1–2 sentence` chunks (`<= 210 chars`) so Chatterbox T3 never drifts or clips.
   - **Zero-Beep Stitching:** `modal_voice_clone.py` automatically applies an **`18ms` end-of-chunk fade-out** + `50ms` silence. In multi-scene video builders (`build_*.py`), trim trailing silence (`silenceremove`), apply `12ms` fade-in + `18ms` fade-out on each scene audio, join with `90ms` clean silence, and **NEVER insert per-sentence beep/ping SFX**.
   - **Consistent Mastering:** Apply `master_broadcast_voice()` to the **complete stitched voice track** (or apply the identical EQ chain per scene + one final `loudnorm=I=-14.5:LRA=4.0:TP=-2.0` on the merged track) so every minute of a long video has identical loudness and timbre.
   - **Subtle BGM:** Mix BGM with `lowpass=f=320,volume=0.08` + `sidechaincompress` so the dry voice stays 100% crisp and echo-free.
4. **Modal Safety & Cost Rules:**
   - Starter Plan (`$30/mo` credits), `Spend Limit = $0`, `Usage Limit = $25`.
   - Never call Modal's token-billed `Model APIs`; use only self-hosted `sanskaroot-voice-cloner`.
5. **Channel Branding & Captions:**
   - Extract word-level timestamps with `faster-whisper` from the final mastered audio.
   - **Channel CTA Lock:** Always use **"Suraj Singh" / "सूरज सिंह"**, never "Root Media Cloud".
6. **Fallback Chain:** `Modal LoRA Voice (suraj_v1)` → `Azure SSML (hi-IN-MadhurNeural / hi-IN-SwaraNeural)` under `450k/mo` cap → `edge-tts`.
