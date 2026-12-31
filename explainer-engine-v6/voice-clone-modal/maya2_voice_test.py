#!/usr/bin/env python3
"""Modal A10G Maya2 Native (Apache-2.0) Voice Cloning Test for Suraj Singh.

Uses:
  - Model: maya-research/maya2-native (2.5B, 11 Indic languages + English, 24 kHz)
  - Reference: Clean clip + exact transcript from /voices/lora_datasets/suraj_v1/metadata.jsonl
  - Conditioning: icl_spk (in-context audio prompt + ECAPA speaker embedding)
  - Cache: persisted on Modal Volume `chatterbox-hf-cache` (/root/.cache/huggingface)

Run:
  modal run explainer-engine-v6/voice-clone-modal/maya2_voice_test.py
"""
import io
import json
import pathlib
import re

import modal

APP_NAME = "sanskaroot-maya2-voice-test"
VOICE_VOL_NAME = "sanskaroot-voices"
CACHE_VOL_NAME = "chatterbox-hf-cache"
VOICES_DIR = "/voices"
CACHE_DIR = "/root/.cache/huggingface"

maya_image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("ffmpeg", "libsndfile1", "git", "build-essential")
    .run_commands(
        "git clone --depth 1 https://github.com/MayaResearch/maya2-native /opt/maya3",
        "pip install --no-cache-dir -e '/opt/maya3' --extra-index-url https://download.pytorch.org/whl/cu128",
        "pip install --no-cache-dir soundfile numpy",
    )
)

voices_vol = modal.Volume.from_name(VOICE_VOL_NAME, create_if_missing=True)
cache_vol = modal.Volume.from_name(CACHE_VOL_NAME, create_if_missing=True)
app = modal.App(APP_NAME, image=maya_image)


@app.function(
    gpu="A10G",
    timeout=900,
    volumes={VOICES_DIR: voices_vol, CACHE_DIR: cache_vol},
)
def synthesize_maya2(
    text: str,
    lang: str = "hi",
    dataset_dir: str = "/voices/lora_datasets/suraj_v1",
) -> dict:
    import numpy as np
    import soundfile as sf
    from maya3 import Maya3TTS

    voices_vol.reload()
    ds = pathlib.Path(dataset_dir)
    meta_path = ds / "metadata.jsonl"
    if not meta_path.exists():
        raise FileNotFoundError(f"Missing {meta_path}")

    items = [json.loads(line) for line in meta_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    # Pick the cleanest 5.5 - 9.0 second Hindi clip (ideal 3-10s window for Maya2 icl_spk)
    candidates = [
        x for x in items
        if x.get("lang") == "hi"
        and 5.5 <= float(x.get("duration", 0)) <= 9.0
        and re.search(r"[\u0900-\u097F]", x.get("text", ""))
    ]
    if not candidates:
        candidates = [x for x in items if 3.5 <= float(x.get("duration", 0)) <= 10.0]
    if not candidates:
        candidates = items[:1]

    # Prefer the one closest to 7.5s
    ref = min(candidates, key=lambda x: abs(float(x.get("duration", 0)) - 7.5))
    ref_audio = str(ds / ref["audio"])
    ref_text = ref["text"].strip()
    ref_lang = ref.get("lang", "hi")
    print(f"[MAYA2] Reference clip: {ref['audio']} ({ref['duration']}s, lang={ref_lang})")
    print(f"[MAYA2] Reference text: {ref_text}")

    tts = Maya3TTS.from_pretrained("maya-research/maya2-native", max_seats=1)
    cache_vol.commit()

    # Register user's voice with icl_spk (best fidelity: in-context prompt + ECAPA embedding)
    tts.register_voice("suraj_maya2", ref_audio=ref_audio, ref_text=ref_text, lang=ref_lang)

    # Split into natural sentences for smooth pacing
    parts = [p.strip() for p in re.split(r"(?<=[।.!?])\s+", text.strip()) if p.strip()]
    sr = 24000
    pause = np.zeros(int(sr * 0.14), dtype=np.float32)
    chunks = []
    for i, part in enumerate(parts):
        print(f"[MAYA2] Generating ({i+1}/{len(parts)}): {part}")
        wav = tts.generate(part, lang=lang, voice="suraj_maya2", normalize=True)
        wav = np.asarray(wav, dtype=np.float32).reshape(-1)
        # Apply 15ms end fade-out to prevent clicks
        fade_n = min(int(sr * 0.015), len(wav))
        if fade_n > 0:
            wav[-fade_n:] *= np.linspace(1.0, 0.0, fade_n, dtype=np.float32)
        chunks.append(wav)
        if i < len(parts) - 1:
            chunks.append(pause)

    full = np.concatenate(chunks)
    buf = io.BytesIO()
    sf.write(buf, full, sr, format="WAV", subtype="PCM_16")
    tts.close()
    cache_vol.commit()
    return {
        "wav_bytes": buf.getvalue(),
        "duration_s": round(len(full) / sr, 2),
        "ref_clip": ref["audio"],
        "ref_duration": ref["duration"],
        "ref_text": ref_text,
    }


@app.local_entrypoint()
def main(
    text: str = "नमस्ते दोस्तों! आज हम वांग देशुन की वो कहानी देखने वाले हैं, जिसने पूरी दुनिया को हैरान कर दिया। क्या आपको भी लगता है कि अब बहुत देर हो चुकी है? ऐसे ही दमदार वीडियो के लिए सूरज सिंह चैनल को अभी सब्सक्राइब करें!",
    lang: str = "hi",
    out: str = "suraj_maya2_raw.wav",
):
    res = synthesize_maya2.remote(text=text, lang=lang)
    out_p = pathlib.Path(out)
    out_p.parent.mkdir(parents=True, exist_ok=True)
    out_p.write_bytes(res["wav_bytes"])
    print(f"[MAYA2-DONE] Saved {out_p} ({len(res['wav_bytes'])} bytes, {res['duration_s']}s)")
    print(f"[MAYA2-REF] {res['ref_clip']} ({res['ref_duration']}s): {res['ref_text']}")
