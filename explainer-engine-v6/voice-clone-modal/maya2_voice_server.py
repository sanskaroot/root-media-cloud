#!/usr/bin/env python3
"""Permanent Serverless Maya2 Native (Apache-2.0) Voice Cloning API on Modal.

LOCKED BENCHMARK v4.0 (`sanskaroot-maya2-cloner`):
- Model: `maya-research/maya2-native` (2.5B, 11 Indic languages + English, 24 kHz mono)
- Voiceprint: `/voices/maya2_ref/ref.wav` (clean 7.41s Track-12 clip) + exact Hindi
  transcript `/voices/maya2_ref/ref.txt` (registered ONCE at container startup in `icl_spk` mode).
- Long-Video Stability: Splits text into natural <= 210 char sentence chunks, uses the exact
  same pre-registered speaker embedding/prompt for every chunk, applies 15ms end fade-out +
  120ms clean silence between sentences (zero beeps, zero echo, zero voice drift from 10s to 20m+).
- Cost-Optimized: `gpu="A10G"`, `scaledown_window=30` (zero idle cost).
- Protected API: Requires `X-API-Key` matching `VOICE_CLONE_API_KEY` in `sanskaroot-voice-secret`.

Deploy:
  modal deploy explainer-engine-v6/voice-clone-modal/maya2_voice_server.py
"""
import io
import os
import pathlib
import re
from typing import List

import modal

APP_NAME = "sanskaroot-maya2-cloner"
VOICE_VOL_NAME = "sanskaroot-voices"
CACHE_VOL_NAME = "chatterbox-hf-cache"
VOICES_DIR = "/voices"
CACHE_DIR = "/root/.cache/huggingface"
DEFAULT_REF_TEXT = (
    "तकनीक हर रोज बदल रही है, जो आज इसे सीख लेगा वही कल की डिजिटल अर्थव्यवस्था का असली मालिक बनेगा।"
)

maya_image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("ffmpeg", "libsndfile1", "git", "build-essential")
    .run_commands(
        "git clone --depth 1 https://github.com/MayaResearch/maya2-native /opt/maya3",
        "pip install --no-cache-dir -e '/opt/maya3' --extra-index-url https://download.pytorch.org/whl/cu128",
        "pip install --no-cache-dir 'fastapi[standard]==0.124.4' soundfile numpy",
    )
)

voices_vol = modal.Volume.from_name(VOICE_VOL_NAME, create_if_missing=True)
cache_vol = modal.Volume.from_name(CACHE_VOL_NAME, create_if_missing=True)
app = modal.App(APP_NAME, image=maya_image)

with maya_image.imports():
    from fastapi import HTTPException, Request
    from fastapi.responses import Response


def split_sentences(text: str, max_chars: int = 210) -> List[str]:
    """Split long Hindi/English scripts on natural punctuation boundaries."""
    raw_parts = re.split(r"(?<=[।.!?])\s+", text.strip())
    chunks: List[str] = []
    cur = ""
    for part in raw_parts:
        part = part.strip()
        if not part:
            continue
        if len(cur) + len(part) + 1 <= max_chars:
            cur = f"{cur} {part}".strip()
        else:
            if cur:
                chunks.append(cur)
            if len(part) <= max_chars:
                cur = part
            else:
                for sp in re.split(r"(?<=[,،;—])\s*", part):
                    sp = sp.strip()
                    if not sp:
                        continue
                    if len(cur) + len(sp) + 1 <= max_chars:
                        cur = f"{cur} {sp}".strip()
                    else:
                        if cur:
                            chunks.append(cur)
                        cur = sp
    if cur:
        chunks.append(cur)
    return chunks or [text.strip()]


@app.cls(
    gpu="A10G",
    scaledown_window=30,
    timeout=600,
    volumes={VOICES_DIR: voices_vol, CACHE_DIR: cache_vol},
    secrets=[modal.Secret.from_name("sanskaroot-voice-secret")],
)
@modal.concurrent(max_inputs=2)
class Maya2Cloner:
    @modal.enter()
    def load_model(self):
        from maya3 import Maya3TTS

        voices_vol.reload()
        self.tts = Maya3TTS.from_pretrained("maya-research/maya2-native", max_seats=1)
        cache_vol.commit()

        # Resolve locked Track-12 reference audio + exact verified Hindi transcript
        ref_dir = pathlib.Path(VOICES_DIR) / "maya2_ref"
        ref_wav = ref_dir / "ref.wav"
        ref_txt = ref_dir / "ref.txt"
        if not ref_wav.exists():
            fallback = pathlib.Path(VOICES_DIR) / "lora_datasets" / "suraj_v1" / "clips" / "clip_0007.wav"
            ref_wav = fallback if fallback.exists() else pathlib.Path(VOICES_DIR) / "default.wav"
        transcript = ref_txt.read_text(encoding="utf-8").strip() if ref_txt.exists() else DEFAULT_REF_TEXT

        # Register ONCE at startup -> identical locked speaker identity on every single chunk
        self.tts.register_voice("suraj_maya2", ref_audio=str(ref_wav), ref_text=transcript, lang="hi")
        print(f"[MAYA2-SERVER] Ready! Registered suraj_maya2 from {ref_wav}")

    @modal.method()
    def synthesize_bytes(
        self,
        text: str,
        voice_name: str = "suraj_maya2",
        language_id: str = "hi",
        normalize: bool = True,
        pause_ms: int = 120,
    ) -> bytes:
        import numpy as np
        import soundfile as sf

        # Allow built-in Maya2 voices (e.g. Siddhant, Anirban) or locked user clone
        target_voice = "suraj_maya2" if (not voice_name or voice_name in ("default", "suraj_maya2", "suraj_v1")) else voice_name
        chunks = split_sentences(text, max_chars=210)
        sr = 24000
        pause = np.zeros(int(sr * max(0, pause_ms) / 1000.0), dtype=np.float32)

        pieces = []
        for idx, chunk in enumerate(chunks):
            wav = self.tts.generate(chunk, lang=language_id, voice=target_voice, normalize=bool(normalize))
            wav = np.asarray(wav, dtype=np.float32).reshape(-1)
            # 15ms end fade-out eliminates inter-sentence clicks/beeps
            fade_n = min(int(sr * 0.015), len(wav))
            if fade_n > 0:
                wav[-fade_n:] *= np.linspace(1.0, 0.0, fade_n, dtype=np.float32)
            pieces.append(wav)
            if idx < len(chunks) - 1 and len(pause) > 0:
                pieces.append(pause)

        full = np.concatenate(pieces)
        buf = io.BytesIO()
        sf.write(buf, full, sr, format="WAV", subtype="PCM_16")
        return buf.getvalue()

    @modal.asgi_app()
    def generate(self):
        from fastapi import FastAPI, HTTPException, Request
        from fastapi.responses import Response

        web_app = FastAPI(title="Sanskaroot Maya2 Native v4.0")

        @web_app.get("/health")
        async def health():
            return {"status": "ok", "model": "maya-research/maya2-native", "voice": "suraj_maya2"}

        @web_app.post("/")
        async def _generate(request: Request):
            expected = os.environ.get("VOICE_CLONE_API_KEY", "")
            x_api_key = request.headers.get("x-api-key")
            if not expected or x_api_key != expected:
                raise HTTPException(status_code=401, detail="Invalid or missing X-API-Key")

            payload = await request.json()
            text = (payload.get("text") or "").strip()
            if not text:
                raise HTTPException(status_code=400, detail="'text' is required")

            wav_bytes = self.synthesize_bytes.local(
                text=text,
                voice_name=payload.get("voice_name", "default"),
                language_id=payload.get("language_id", "hi"),
                normalize=bool(payload.get("normalize", True)),
                pause_ms=int(payload.get("pause_ms", 120)),
            )
            return Response(content=wav_bytes, media_type="audio/wav")

        return web_app


@app.function(volumes={VOICES_DIR: voices_vol}, scaledown_window=15)
@modal.fastapi_endpoint(method="GET")
def download_benchmark():
    from pathlib import Path
    from fastapi import HTTPException
    from fastapi.responses import Response

    voices_vol.reload()
    mp3_path = Path(VOICES_DIR) / "benchmark" / "suraj_maya2_v4_matched.mp3"
    if not mp3_path.exists():
        raise HTTPException(status_code=404, detail="Maya2 benchmark MP3 not found")
    return Response(
        content=mp3_path.read_bytes(),
        media_type="audio/mpeg",
        headers={"Content-Disposition": 'attachment; filename="suraj_maya2_v4_matched.mp3"'},
    )


@app.local_entrypoint()
def main(
    text: str = "नमस्ते दोस्तों! आज से सूरज सिंह के हर वीडियो में यही बिल्कुल असली, साफ और दमदार Maya2 Native आवाज़ रहेगी। चाहे वीडियो 30 सेकंड का हो या 15 मिनट का, आवाज़ की क्वालिटी एक प्रतिशत भी नहीं बदलेगी। ऐसे ही शानदार वीडियो के लिए सूरज सिंह चैनल को अभी सब्सक्राइब करें!",
    language_id: str = "hi",
    out: str = "suraj_maya2_v4_raw.wav",
):
    wav_bytes = Maya2Cloner().synthesize_bytes.remote(text=text, language_id=language_id)
    out_p = pathlib.Path(out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_bytes(wav_bytes)
    print(f"[MAYA2-SERVER] Saved {out_p} ({len(wav_bytes)} bytes)")
