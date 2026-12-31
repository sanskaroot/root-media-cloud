#!/usr/bin/env python3
"""Local & GitHub Actions client for the Modal Serverless Voice Cloner.

Calls your deployed Modal endpoint (`MODAL_VOICE_URL` + `MODAL_VOICE_API_KEY`),
downloads the cloned WAV, and applies our v6.1 Close-Mic Broadcast Creator EQ
+ `-14 LUFS` mastering chain via FFmpeg.

Usage:
  python3 clone_client.py --text "आपका हिंदी स्क्रिप्ट यहाँ..." --out voice.mp3
  python3 clone_client.py --script-file script.txt --out voice.mp3 --voice-name default
"""
import argparse
import json
import os
import subprocess
import tempfile
import urllib.request
from pathlib import Path


def call_modal_clone(
    url: str,
    api_key: str,
    text: str,
    voice_name: str = "default",
    language_id: str = "hi",
    exaggeration: float = 0.45,
    cfg_weight: float = 0.55,
    temperature: float = 0.65,
    seed: int = 42,
) -> bytes:
    body = json.dumps({
        "text": text,
        "voice_name": voice_name,
        "language_id": language_id,
        "exaggeration": exaggeration,
        "cfg_weight": cfg_weight,
        "temperature": temperature,
        "seed": seed,
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "X-API-Key": api_key,
        },
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        return resp.read()


def master_broadcast_voice(raw_wav: Path, out_path: Path, speed: float = 1.0):
    """Apply locked Maya2 Native v4.0 Studio EQ matched to Claude.m4a & King.mp3 (zero-echo, zero-beep, 48 kHz)."""
    tempo_filter = f"atempo={speed:.2f}," if abs(speed - 1.0) > 0.01 else ""
    af = (
        f"{tempo_filter}"
        "silenceremove=start_periods=1:start_duration=0.04:start_threshold=-46dB,"
        "highpass=f=130,"
        "afftdn=nf=-26,"
        "agate=threshold=-38dB:ratio=2.8:attack=5:release=90,"
        "equalizer=f=185:t=q:w=1.0:g=-3.8,"
        "equalizer=f=420:t=q:w=1.2:g=-0.8,"
        "equalizer=f=2800:t=q:w=1.0:g=7.2,"
        "equalizer=f=4300:t=q:w=1.3:g=2.8,"
        "treble=g=0.5:f=8200:width_type=q:width=0.7,"
        "acompressor=threshold=-14dB:ratio=2.0:attack=8:release=110,"
        "loudnorm=I=-13.8:LRA=3.5:TP=-1.2,"
        "areverse,afade=t=in:d=0.025,areverse"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-i", str(raw_wav), "-af", af, "-ar", "48000", "-ac", "1"]
    if out_path.suffix.lower() == ".mp3":
        cmd += ["-c:a", "libmp3lame", "-b:a", "192k"]
    cmd.append(str(out_path))
    subprocess.run(cmd, check=True)


def main():
    p = argparse.ArgumentParser(description="Call Modal Serverless Voice Cloner & master audio.")
    p.add_argument("--text", help="Hindi/Devanagari script text to speak")
    p.add_argument("--script-file", help="Path to UTF-8 text file")
    p.add_argument("--out", default="cloned_mastered.mp3", help="Output .mp3 or .wav path")
    p.add_argument("--voice-name", default="default", help="Voice name uploaded in Modal Volume")
    p.add_argument("--language-id", default="hi")
    p.add_argument("--exaggeration", type=float, default=0.55)
    p.add_argument("--cfg-weight", type=float, default=0.45)
    p.add_argument("--speed", type=float, default=1.05, help="Playback tempo polish (e.g. 1.05)")
    p.add_argument("--url", default=os.environ.get("MODAL_VOICE_URL", ""))
    p.add_argument("--api-key", default=os.environ.get("MODAL_VOICE_API_KEY", ""))
    args = p.parse_args()

    text = args.text
    if not text and args.script_file:
        text = Path(args.script_file).read_text(encoding="utf-8").strip()
    if not text:
        raise SystemExit("Provide --text or --script-file")
    if not args.url or not args.api_key:
        raise SystemExit("Set MODAL_VOICE_URL and MODAL_VOICE_API_KEY env vars (or pass --url / --api-key)")

    wav_bytes = call_modal_clone(
        url=args.url,
        api_key=args.api_key,
        text=text,
        voice_name=args.voice_name,
        language_id=args.language_id,
        exaggeration=args.exaggeration,
        cfg_weight=args.cfg_weight,
    )
    with tempfile.TemporaryDirectory() as td:
        raw_wav = Path(td) / "raw.wav"
        raw_wav.write_bytes(wav_bytes)
        master_broadcast_voice(raw_wav, Path(args.out), speed=args.speed)
    print(f"[DONE] Saved mastered cloned voice -> {args.out} ({Path(args.out).stat().st_size} bytes)")


if __name__ == "__main__":
    main()
