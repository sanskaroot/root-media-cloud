#!/usr/bin/env python3
"""Serverless Hindi/Hinglish Voice Cloning API on Modal (Chatterbox Multilingual).

Features:
- Cost-optimized: Nvidia T4 ($0.000150/sec) + scaledown_window=30s (zero idle waste).
- Persistent Voice Storage: Upload your 15-30s clean WAV sample ONCE to Modal Volume
  `sanskaroot-voices` -> reuse across every future video automatically.
- Cached Model Weights: HuggingFace weights cached in `chatterbox-hf-cache` Volume.
- Hindi & Hinglish Support: Uses ChatterboxMultilingualTTS (`language_id="hi"`).
- Protected API: Requires `X-API-Key` matching `VOICE_CLONE_API_KEY` Modal Secret.
- 1-Command Quick Test: `modal run modal_voice_clone.py --voice-file my_voice.wav`

Setup & Deploy: See README.md in this directory.
"""
import io
import os
import pathlib
import re
from typing import List

import modal

APP_NAME = "sanskaroot-voice-cloner"
VOICE_VOL_NAME = "sanskaroot-voices"
CACHE_VOL_NAME = "chatterbox-hf-cache"
VOICES_DIR = "/voices"
CACHE_DIR = "/root/.cache/huggingface"

image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("ffmpeg", "libsndfile1")
    .uv_pip_install(
        "chatterbox-tts==0.1.7",
        "fastapi[standard]==0.124.4",
        "peft==0.18.0",
        "setuptools==81.0.0",
    )
)

voices_vol = modal.Volume.from_name(VOICE_VOL_NAME, create_if_missing=True)
cache_vol = modal.Volume.from_name(CACHE_VOL_NAME, create_if_missing=True)
app = modal.App(APP_NAME, image=image)

with image.imports():
    import torch
    import torchaudio as ta
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    from fastapi import HTTPException, Request
    from fastapi.responses import Response


def split_hindi_sentences(text: str, max_chars: int = 210) -> List[str]:
    """Split long Hindi/Hinglish text cleanly on punctuation boundaries."""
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
                # Split extra-long single clause on commas
                sub_parts = re.split(r"(?<=[,،;—])\s*", part)
                cur = ""
                for sp in sub_parts:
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
    gpu="T4",
    scaledown_window=30,
    timeout=600,
    volumes={VOICES_DIR: voices_vol, CACHE_DIR: cache_vol},
    secrets=[modal.Secret.from_name("sanskaroot-voice-secret")],
)
@modal.concurrent(max_inputs=2)
class VoiceCloner:
    @modal.enter()
    def load_model(self):
        self.model = ChatterboxMultilingualTTS.from_pretrained(device="cuda")
        cache_vol.commit()
        voices_vol.reload()
        lora_dir = pathlib.Path(VOICES_DIR) / "lora" / "suraj_v1"
        if lora_dir.exists() and (lora_dir / "adapter_config.json").exists():
            from peft import PeftModel
            self.model.t3.tfmr = PeftModel.from_pretrained(self.model.t3.tfmr, str(lora_dir))
            self.model.t3.tfmr.eval()
            print(f"[VOICE-CLONER] Loaded LoRA adapter: {lora_dir}")

    def _resolve_voice(self, voice_name: str, voice_bytes: bytes | None = None) -> str:
        safe = re.sub(r"[^a-zA-Z0-9_-]", "", voice_name or "default") or "default"
        path = pathlib.Path(VOICES_DIR) / f"{safe}.wav"
        if voice_bytes:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(voice_bytes)
            voices_vol.commit()
            return str(path)
        voices_vol.reload()
        if not path.exists():
            raise FileNotFoundError(
                f"Voice '{safe}.wav' not found in Modal Volume '{VOICE_VOL_NAME}'. "
                f"Upload once with: modal volume put {VOICE_VOL_NAME} my_voice.wav /{safe}.wav"
            )
        return str(path)

    @modal.method()
    def synthesize_bytes(
        self,
        text: str,
        voice_name: str = "default",
        language_id: str = "hi",
        exaggeration: float = 0.45,
        cfg_weight: float = 0.55,
        temperature: float = 0.65,
        seed: int = 42,
        voice_bytes: bytes | None = None,
    ) -> bytes:
        import inspect
        import random

        ref_path = self._resolve_voice(voice_name, voice_bytes=voice_bytes)
        chunks = split_hindi_sentences(text)
        sr = int(self.model.sr)
        pause = torch.zeros((1, int(sr * 0.05)), dtype=torch.float32)

        gen_params = inspect.signature(self.model.generate).parameters
        supports_temp = "temperature" in gen_params

        pieces = []
        for idx, chunk in enumerate(chunks):
            if int(seed) >= 0:
                random.seed(int(seed))
                torch.manual_seed(int(seed))
                if torch.cuda.is_available():
                    torch.cuda.manual_seed_all(int(seed))

            kwargs = dict(
                language_id=language_id,
                audio_prompt_path=ref_path,
                exaggeration=float(exaggeration),
                cfg_weight=float(cfg_weight),
            )
            if supports_temp:
                kwargs["temperature"] = float(temperature)

            wav = self.model.generate(chunk, **kwargs)
            wav_cpu = wav.detach().cpu()
            if wav_cpu.dim() == 1:
                wav_cpu = wav_cpu.unsqueeze(0)
            fade_n = min(int(sr * 0.018), wav_cpu.shape[-1])
            if fade_n > 0:
                ramp = torch.linspace(1.0, 0.0, fade_n, dtype=wav_cpu.dtype)
                wav_cpu[..., -fade_n:] *= ramp
            pieces.append(wav_cpu)
            if idx < len(chunks) - 1:
                pieces.append(pause)

        full_wav = torch.cat(pieces, dim=-1)
        buf = io.BytesIO()
        ta.save(buf, full_wav, sr, format="wav")
        buf.seek(0)
        return buf.read()

    @modal.fastapi_endpoint(method="POST", docs=True)
    async def generate(self, request: "Request"):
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
            exaggeration=float(payload.get("exaggeration", 0.45)),
            cfg_weight=float(payload.get("cfg_weight", 0.55)),
            temperature=float(payload.get("temperature", 0.65)),
            seed=int(payload.get("seed", 42)),
        )
        return Response(content=wav_bytes, media_type="audio/wav")


@app.function(volumes={VOICES_DIR: voices_vol}, scaledown_window=15)
@modal.fastapi_endpoint(method="GET")
def download_benchmark():
    from pathlib import Path
    from fastapi import HTTPException
    from fastapi.responses import Response

    voices_vol.reload()
    mp3_path = Path(VOICES_DIR) / "benchmark" / "cloned_test_mastered.mp3"
    if not mp3_path.exists():
        raise HTTPException(status_code=404, detail="Benchmark MP3 not found")
    return Response(
        content=mp3_path.read_bytes(),
        media_type="audio/mpeg",
        headers={"Content-Disposition": 'attachment; filename="suraj_lora_v3_mastered.mp3"'},
    )


@app.local_entrypoint()
def main(
    voice_file: str = "my_voice.wav",
    voice_name: str = "default",
    text: str = "मिक्सर छूते ही करंट लगा? पर सूखे डंडे से धक्का देना भी हमेशा काम नहीं आता!",
    language_id: str = "hi",
    exaggeration: float = 0.45,
    cfg_weight: float = 0.55,
    out: str = "cloned_test.wav",
):
    """One-command test (uploads voice_file once if given, then synthesizes text on T4 GPU)."""
    vp = pathlib.Path(voice_file)
    v_bytes = vp.read_bytes() if vp.exists() else None
    cloner = VoiceCloner()
    wav_bytes = cloner.synthesize_bytes.remote(
        text=text,
        voice_name=voice_name,
        language_id=language_id,
        exaggeration=exaggeration,
        cfg_weight=cfg_weight,
        voice_bytes=v_bytes,
    )
    out_p = pathlib.Path(out)
    out_p.write_bytes(wav_bytes)
    print(f"[MODAL-CLONE] Saved {out_p} ({len(wav_bytes)} bytes) using voice='{voice_name}'")
