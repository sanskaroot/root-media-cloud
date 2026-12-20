#!/usr/bin/env python3
"""Synthesize Hindi narration with Piper, with an opt-in edge-tts fallback.

This adapter writes a canonical mono PCM WAV and a compact provenance receipt.
It never logs narration text, credentials, or full provider errors.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path


ENGINES = {"piper", "edge-tts"}


def validate_text(text: str) -> str:
    value = text.strip()
    if not value:
        raise ValueError("Narration text is empty")
    if len(value) > 8000:
        raise ValueError("Narration text exceeds the 8,000-character safety limit")
    return value


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def run(args: list[str], *, input_text: str | None = None, timeout: int = 180) -> subprocess.CompletedProcess:
    return subprocess.run(
        args,
        input=input_text,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
        check=True,
    )


def piper_version(executable: str) -> str:
    try:
        result = run([executable, "--version"], timeout=10)
        return (result.stdout or result.stderr).strip().splitlines()[0][:120]
    except Exception:
        return "version-unreported"


def synthesize_piper(text: str, output: Path) -> tuple[str, str, str]:
    executable = shutil.which("piper")
    model_value = os.environ.get("PIPER_MODEL", "").strip()
    if not executable or not model_value:
        raise RuntimeError("Piper executable or PIPER_MODEL is unavailable")
    model = Path(model_value)
    if not model.is_file():
        raise RuntimeError("Configured Piper model file is missing")
    run([executable, "--model", str(model), "--output_file", str(output)], input_text=text, timeout=240)
    if not output.is_file() or output.stat().st_size < 44:
        raise RuntimeError("Piper produced no valid WAV output")
    voice_id = os.environ.get("PIPER_VOICE_ID", "hi_IN-rohan-medium").strip()
    return voice_id, piper_version(executable), sha256_file(model)


def edge_tts_version() -> str:
    try:
        return importlib.metadata.version("edge-tts")
    except importlib.metadata.PackageNotFoundError:
        return "version-unreported"


def synthesize_edge_tts(text: str, output: Path) -> tuple[str, str]:
    executable = shutil.which("edge-tts")
    if not executable:
        raise RuntimeError("edge-tts executable is unavailable")
    voice = os.environ.get("SYA_EDGE_TTS_VOICE", "hi-IN-MadhurNeural").strip()
    if not voice.startswith("hi-IN-") or not voice.endswith("Neural"):
        raise RuntimeError("Configured edge-tts voice must be a Hindi India neural voice")
    temporary_mp3 = output.with_name(output.stem + ".edge-tts.tmp.mp3")
    try:
        run([executable, "--voice", voice, "--text", text, "--write-media", str(temporary_mp3)], timeout=180)
        if not temporary_mp3.is_file() or temporary_mp3.stat().st_size < 1024:
            raise RuntimeError("edge-tts produced no usable audio")
        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg:
            raise RuntimeError("FFmpeg is required to normalize edge-tts output")
        run([
            ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
            "-i", str(temporary_mp3), "-ar", "22050", "-ac", "1",
            "-c:a", "pcm_s16le", str(output),
        ], timeout=120)
        return voice, edge_tts_version()
    finally:
        temporary_mp3.unlink(missing_ok=True)


def probe_audio(path: Path) -> dict:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise RuntimeError("FFprobe is required for voice output validation")
    result = run([
        ffprobe, "-v", "error", "-show_entries",
        "format=duration,size:stream=codec_type,codec_name,sample_rate,channels",
        "-of", "json", str(path),
    ], timeout=20)
    data = json.loads(result.stdout)
    audio = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    duration = float(data.get("format", {}).get("duration", 0) or 0)
    if not audio or duration <= 0 or int(data.get("format", {}).get("size", 0)) < 1024:
        raise RuntimeError("Voice output failed FFprobe validation")
    if int(audio.get("sample_rate", 0)) != 22050 or int(audio.get("channels", 0)) != 1:
        raise RuntimeError("Voice output is not canonical 22050 Hz mono audio")
    return {"duration_seconds": round(duration, 3), "audio_stream": audio}


def synthesize(text: str, output: Path, engine: str = "piper", allow_edge_fallback: bool = False) -> dict:
    text = validate_text(text)
    if engine not in ENGINES:
        raise ValueError("Engine must be piper or edge-tts")
    output = output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    selected_engine = engine
    fallback_reason = None

    if engine == "piper":
        try:
            voice, version, model_sha = synthesize_piper(text, output)
        except Exception as exc:
            output.unlink(missing_ok=True)
            if not allow_edge_fallback:
                raise RuntimeError("Piper synthesis failed; edge-tts fallback is disabled") from exc
            fallback_reason = type(exc).__name__
            selected_engine = "edge-tts"
            voice, version = synthesize_edge_tts(text, output)
            model_sha = None
    else:
        voice, version = synthesize_edge_tts(text, output)
        model_sha = None

    metrics = probe_audio(output)
    receipt = {
        "schema_version": "1.0",
        "status": "pass",
        "engine": selected_engine,
        "engine_version": version,
        "voice": voice,
        "model_sha256": model_sha,
        "language": "hi-IN",
        "output": output.name,
        "sha256": sha256_file(output),
        **metrics,
        "fallback_used": selected_engine != engine,
        "fallback_reason_type": fallback_reason,
        "rights_review": "pending_before_public_commercial_use",
    }
    return receipt


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--text-file", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--receipt", required=True)
    parser.add_argument("--engine", choices=sorted(ENGINES), default=os.environ.get("SYA_TTS_ENGINE", "piper"))
    parser.add_argument("--allow-edge-fallback", action="store_true")
    args = parser.parse_args()

    try:
        text = validate_text(Path(args.text_file).read_text(encoding="utf-8"))
        receipt = synthesize(text, Path(args.output), args.engine, args.allow_edge_fallback)
        Path(args.receipt).write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({k: v for k, v in receipt.items() if k not in {"sha256"}}, ensure_ascii=False))
        return 0
    except Exception as exc:
        print(f"SYA_VOICE_FAILED: {type(exc).__name__}: {str(exc)[:180]}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
