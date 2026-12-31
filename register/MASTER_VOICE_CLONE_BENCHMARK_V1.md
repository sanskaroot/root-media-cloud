# Master Voice Clone Benchmark v4.0 — Maya2 Native (`sanskaroot-maya2-cloner` + Track-12 + Claude/King Matched EQ)

**Status:** **LOCKED & MANDATORY FOR ALL VIDEOS (Approved by User: 2026-12-31)**  
**Primary Engine:** `explainer-engine-v6/voice-clone-modal/maya2_voice_server.py` (`sanskaroot-maya2-cloner`, Apache-2.0)  
**Client & Mastering Helper:** `explainer-engine-v6/voice-clone-modal/clone_client.py` (`master_broadcast_voice`)  
**Quick Test Script:** `explainer-engine-v6/voice-clone-modal/maya2_voice_test.py`  
**Live POST Endpoint:** `https://srjsings--sanskaroot-maya2-cloner-maya2cloner-generate.us-east.modal.run` (`X-API-Key` required)  
**Live Benchmark Sample MP3:** `https://srjsings--sanskaroot-maya2-cloner-download-benchmark.us-east.modal.run` (`suraj_maya2_v4_matched.mp3`, 48 kHz mono, 192 kbps)

> **Previous Engines (Archived / Fallback Only):** `sanskaroot-voice-cloner` (Chatterbox LoRA `suraj_v1`) is kept archived on Modal only for backward compatibility. **All new videos MUST use Maya2 Native v4.0.**

---

## 1. Benchmark Model & Voiceprint Specification (Maya2 Native v4.0)

- **Model:** `maya-research/maya2-native` (**2.5B parameters**, **Apache-2.0**, 11 Indic languages + English, `2.05%` Hindi CER, `1.74%` English CER, native `24 kHz` mono output, bundled number/date/currency normalizer).
- **GPU & Cost Guardrail:** Modal `A10G` (24 GB VRAM), `scaledown_window=30` (zero idle cost). Starter Plan `$30/mo` credits, `Spend Limit = $0`, `Usage Limit = $25`. **Never** call Modal token-billed `Model APIs`.
- **Locked Reference Voiceprint (`icl_spk` mode — in-context audio + ECAPA speaker embedding):**
  - Audio file: `sanskaroot-voices:/maya2_ref/ref.wav` (`7.41s` clean dry clip `clips/clip_0007.wav` from `Track-12.m4a`).
  - Exact verified Hindi transcript: `sanskaroot-voices:/maya2_ref/ref.txt`:
    > `तकनीक हर रोज बदल रही है, जो आज इसे सीख लेगा वही कल की डिजिटल अर्थव्यवस्था का असली मालिक बनेगा।`
  - **Zero-Drift Guarantee for Long Videos (10s to 20+ min):** `Maya2Cloner.load_model()` registers `"suraj_maya2"` **ONCE** at container startup using the exact same `ref.wav` + `ref.txt`. Every sentence chunk uses that identical locked speaker identity — the voice does **not** change over long videos!

---

## 2. Claude & King Matched Studio EQ (`clone_client.py`)

Measured 5-band acoustic balance against `Claude.m4a` and `King.mp3` (Professor of How):

| Track | Sub (`<100Hz`) | Body (`100–300Hz`) | Mud (`300–600Hz`) | Presence (`1.5–5kHz`) | Air (`5–12kHz`) |
|---|---|---|---|---|---|
| `Claude.m4a` | `-12.8 dB` | `-4.6 dB` | `-7.4 dB` | `-7.0 dB` | `-9.7 dB` |
| `King.mp3 (PoH)` | `-10.4 dB` | `-4.6 dB` | `-5.9 dB` | `-9.9 dB` | `-9.8 dB` |
| **`Maya2 v4.0 FINAL`** | **`-10.7 dB`** | **`-4.1 dB`** | **`-7.6 dB`** | **`-7.9 dB`** | **`-9.7 dB`** |

- **Air (`5–12 kHz`):** Exact **`0.0 dB` match** to `Claude.m4a` (`-9.7 dB`) and `0.1 dB` from `King.mp3` (`-9.8 dB`).
- **Mud (`300–600 Hz`):** Within `0.2 dB` of `Claude.m4a` (`-7.4 dB`).
- **Body (`100–300 Hz`):** Within `0.5 dB` of both `Claude.m4a` & `King.mp3` (`-4.6 dB`).
- **Presence (`1.5–5 kHz`):** Dead-center punch (`-7.9 dB`) between `Claude.m4a` (`-7.0 dB`) and `King.mp3` (`-9.9 dB`).

**Exact FFmpeg Mastering Filter Chain (`master_broadcast_voice(raw_wav, out_path, speed=1.0)`):**
```text
silenceremove=start_periods=1:start_duration=0.04:start_threshold=-46dB,
highpass=f=130,
afftdn=nf=-26,
agate=threshold=-38dB:ratio=2.8:attack=5:release=90,
equalizer=f=185:t=q:w=1.0:g=-3.8,
equalizer=f=420:t=q:w=1.2:g=-0.8,
equalizer=f=2800:t=q:w=1.0:g=7.2,
equalizer=f=4300:t=q:w=1.3:g=2.8,
treble=g=0.5:f=8200:width_type=q:width=0.7,
acompressor=threshold=-14dB:ratio=2.0:attack=8:release=110,
loudnorm=I=-13.8:LRA=3.5:TP=-1.2,
areverse,afade=t=in:d=0.025,areverse
```
Always pass **`-ar 48000 -ac 1`** on output so `loudnorm` never upsamples `.wav` files to `192 kHz`.

---

## 3. How Any Agent Must Use Maya2 Native v4.0 (Short & Long Videos)

### A. HTTP API (Recommended for GitHub Actions & All Builders)
- **URL:** `https://srjsings--sanskaroot-maya2-cloner-maya2cloner-generate.us-east.modal.run`
- **Secret Header:** `X-API-Key: ${{ secrets.MODAL_VOICE_API_KEY }}` (same `sanskaroot-voice-secret` already configured on GitHub).
- **JSON Payload:**
  ```json
  {
    "text": "आपकी पूरी हिंदी या Hinglish स्क्रिप्ट...",
    "voice_name": "suraj_maya2",
    "language_id": "hi",
    "normalize": true,
    "pause_ms": 120
  }
  ```
  - Use `"language_id": "hi"` for Hindi/Hinglish, `"en"` for pure English.
  - `"voice_name": "default"` and `"suraj_maya2"` both map to the locked user clone. Optional built-in Maya2 voices (`"Siddhant"`, `"Anirban"`, `"Vasant"`, `"Ahana"`) also work.

### B. Python / CLI One-Liner (`clone_client.py`)
```bash
python3 explainer-engine-v6/voice-clone-modal/clone_client.py \
  --url "https://srjsings--sanskaroot-maya2-cloner-maya2cloner-generate.us-east.modal.run" \
  --api-key "$MODAL_VOICE_API_KEY" \
  --script-file script.txt \
  --out voice_mastered.mp3 \
  --voice-name suraj_maya2 \
  --language-id hi \
  --speed 1.0
```
*(Or in Python: call `call_modal_clone(...)` then `master_broadcast_voice(raw_wav, out_path, speed=1.0)`.)*

### C. Long-Video Stability, Zero-Beep & Zero-Echo Rules
1. **Natural Sentence Chunking:** `maya2_voice_server.py` automatically splits long scripts on `।`, `.`, `!`, `?` into `<= 210 char` chunks, keeping the **same locked `suraj_maya2` voice** from start to finish.
2. **Zero Clicks / Zero Beeps:** Server applies a **`15ms` end fade-out** + `120ms` clean silence between sentences. **NEVER** use bare `afade=t=out:d=...` without `st=` — always use `areverse,afade=t=in:d=0.025,areverse` (otherwise FFmpeg mutes everything after `18ms`).
3. **Zero Timing Drift:** Call `master_broadcast_voice(..., speed=1.0)` on the **complete stitched track** so scene durations and `faster-whisper` timestamps match 1:1. Always verify `ebur128` loudness `I > -30.0 LUFS` before running Whisper (`faster-whisper==1.2.1`, `av==18.1.1`).
4. **Channel CTA Lock:** Always brand end cards and spoken CTAs as **"Suraj Singh" / "सूरज सिंह"**, never "Root Media Cloud".
5. **Fallback Chain:** `Maya2 Native v4.0 (suraj_maya2)` → `Azure SSML (hi-IN-MadhurNeural, rate +10%, pitch -3%)` under `450k/mo` F0 cap → `edge-tts`.

---

## 4. Execution Record — Plant Thoughts 1-Minute Hindi TTS (2026-12-31)

- **Required engine:** Maya2 Native v4.0, locked voice ID `suraj_maya2`; do not use archived Chatterbox LoRA `suraj_v1`, Azure, or edge-tts for the primary attempt.
- **Required API request:** POST to the Live POST Endpoint above with `X-API-Key`, JSON fields `text`, `voice_name: "suraj_maya2"`, `language_id: "hi"`, `normalize: true`, `pause_ms: 120`.
- **Required client/mastering:** Reuse `explainer-engine-v6/voice-clone-modal/clone_client.py` and `master_broadcast_voice(..., speed=1.0)`. Do not substitute an unrelated EQ chain or apply speed-up that changes timing.
- **Output:** `plant-thoughts-maya2-hindi-tts.mp3`, mono 48 kHz, 192 kbps; publish to GitHub Release `plant-thoughts-maya2-tts`, not Actions artifacts.
- **QC:** Verify playable MP3, actual duration, stream format, non-silent audio, and SHA-256. Target narration is approximately 60 seconds; report actual measured duration rather than claiming exactly 60 seconds.
- **Failure handling:** Preserve safe HTTP status and response-body diagnostics (never print API keys); fail if Modal returns non-audio or if output QC fails.
- **Scope:** Generate TTS only. No video build, YouTube upload, voice re-registration, LoRA retraining, Azure, or paid Model API calls.


## 5. Endpoint Routing Root Cause & Corrective Action (2026-12-31)

- **Observed failure:** Plant Thoughts workflow returned HTTP 500 because `MODAL_VOICE_URL` routed the request to the archived `sanskaroot-voice-cloner` (Chatterbox LoRA `suraj_v1`) app. That app attempted to resolve `suraj_maya2.wav` in the legacy voice volume and raised `FileNotFoundError`.
- **Routing evidence:** The legacy app logged the failed POST; `sanskaroot-maya2-cloner` had no corresponding request in the same time window. Maya2 startup log separately confirmed `suraj_maya2` registered from `/voices/maya2_ref/ref.wav`.
- **Correct route:** Use the Maya2 Live POST Endpoint already specified in Section 3 directly in the Maya2-only workflow. Keep `MODAL_VOICE_API_KEY` as the existing GitHub secret. Do **not** add a new secret and do **not** change the shared `MODAL_VOICE_URL`, because archived Chatterbox workflows still depend on it.
- **Scope:** Correct only `.github/workflows/maya2-plant-thoughts-tts.yml`; preserve the existing locked voice, client/mastering helper, release destination, and old workflows. No Azure, retraining, or new Modal deployment.
- **Verification gate:** A successful run must show the Maya2 app receiving the POST, valid WAV response, mastered mono 48 kHz MP3, decode QC, measured duration, SHA-256, and Release upload. Do not report success without all evidence.


## 6. Canonical Maya2 Native v4.0 TTS Runbook

The complete start-to-finish process, root cause, failure patterns, correct endpoint routing, locked voice handling, mastering, QC gates, Release publication, and verified Plant Thoughts run are documented in:

- `register/MAYA2_NATIVE_V4_TTS_BENCHMARK_RUNBOOK_20261231.md`
- Verified run: [GitHub Actions #52906412423](https://github.com/sanskaroot/root-media-cloud/actions/runs/52906412423)
- Published output: [plant-thoughts-maya2-tts Release](https://github.com/sanskaroot/root-media-cloud/releases/tag/plant-thoughts-maya2-tts)

**Verified output:** 69.105s MP3, 48 kHz mono, 1,660,076 bytes, FFmpeg decode PASS, SHA-256 `e13a4782f27e32e08871882ee9843bc1b59ffc121659fba6863f3e0697a27ef6`.

**Mandatory:** Read the runbook before every new Maya2 TTS implementation. Preserve the locked `suraj_maya2` identity and use the dedicated Maya2 endpoint. Do not add another URL secret, do not alter the shared legacy `MODAL_VOICE_URL`, and do not route Maya2 requests to Chatterbox.
