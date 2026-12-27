#!/usr/bin/env python3
"""Reusable Azure AI Speech (SSML + Emotions) engine with STRICT Free-Tier safety cap & auto-fallback to edge-tts.

Hard Free-Tier Guard:
- Azure F0 Free Tier = 500,000 characters / month.
- Safety cap enforced here = 450,000 characters / month (10% safety buffer).
- If AZURE_SPEECH_KEY or AZURE_SPEECH_REGION is missing, OR if the cap would be exceeded,
  automatically falls back to free `edge-tts` with WordBoundary events.
"""
import asyncio
import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

AZURE_MONTHLY_SAFE_CAP = 450_000  # Below Azure F0 500,000 char/month free tier
DEFAULT_VOICE = "hi-IN-SwaraNeural"

# Emotion presets mapped to natural SSML prosody + mstts:express-as styles
EMOTION_PRESETS = {
    "hook":     {"style": "excited",    "degree": "1.35", "rate": "+5%",  "pitch": "+4%"},
    "teach":    {"style": "cheerful",   "degree": "1.10", "rate": "+0%",  "pitch": "+1%"},
    "calm":     {"style": "calm",       "degree": "1.15", "rate": "-4%",  "pitch": "-1%"},
    "warning":  {"style": "serious",    "degree": "1.30", "rate": "-2%",  "pitch": "-2%"},
    "secret":   {"style": "whispering", "degree": "1.10", "rate": "-6%",  "pitch": "-3%"},
    "finale":   {"style": "cheerful",   "degree": "1.40", "rate": "+3%",  "pitch": "+3%"},
    "default":  {"style": "cheerful",   "degree": "1.15", "rate": "+2%",  "pitch": "+1%"},
}


def build_ssml(text: str, voice: str = DEFAULT_VOICE, emotion: str = "default", lang: str = "hi-IN") -> str:
    p = EMOTION_PRESETS.get(emotion, EMOTION_PRESETS["default"])
    safe_text = escape(text)
    # Add natural micro-breaks after sentence-ending punctuation
    safe_text = safe_text.replace("!", '! <break time="220ms"/>').replace("।", '। <break time="240ms"/>')
    return (
        f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" '
        f'xmlns:mstts="https://www.w3.org/2001/mstts" xml:lang="{lang}">'
        f'<voice name="{voice}">'
        f'<mstts:express-as style="{p["style"]}" styledegree="{p["degree"]}">'
        f'<prosody rate="{p["rate"]}" pitch="{p["pitch"]}">{safe_text}</prosody>'
        f'</mstts:express-as></voice></speak>'
    )


def _usage_file() -> Path:
    return Path(__file__).resolve().parent / "azure_usage_log.json"


def _load_monthly_usage(month_key: str) -> int:
    f = _usage_file()
    if not f.exists():
        return 0
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
        return int(data.get(month_key, 0))
    except Exception:
        return 0


def _save_monthly_usage(month_key: str, total: int) -> None:
    f = _usage_file()
    data = {}
    if f.exists():
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            data = {}
    data[month_key] = total
    f.write_text(json.dumps(data, indent=2), encoding="utf-8")


async def _edge_fallback(text: str, voice: str, out_mp3: Path, rate: str = "+4%") -> list[dict]:
    import edge_tts

    boundaries = []
    communicate = edge_tts.Communicate(text, voice, rate=rate)
    with open(out_mp3, "wb") as f:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                boundaries.append({
                    "offset_s": round(chunk["offset"] / 10_000_000, 3),
                    "duration_s": round(chunk["duration"] / 10_000_000, 3),
                    "text": chunk["text"],
                })
    return boundaries


def synthesize(
    text: str,
    out_mp3: Path,
    voice: str = DEFAULT_VOICE,
    emotion: str = "default",
    lang: str = "hi-IN",
    region: str | None = None,
) -> dict:
    """Synthesizes speech using Azure AI Speech (F0 Free Tier guarded) with auto-fallback to edge-tts.

    Returns dict with keys: engine, chars, monthly_used, monthly_cap, boundaries.
    """
    out_mp3.parent.mkdir(parents=True, exist_ok=True)
    key = os.environ.get("AZURE_SPEECH_KEY", "").strip()
    reg = (region or os.environ.get("AZURE_SPEECH_REGION", "")).strip()
    month_key = datetime.now(timezone.utc).strftime("%Y-%m")
    used = _load_monthly_usage(month_key)
    char_len = len(text)

    if key and reg and (used + char_len <= AZURE_MONTHLY_SAFE_CAP):
        ssml = build_ssml(text, voice=voice, emotion=emotion, lang=lang)
        url = f"https://{reg}.tts.speech.microsoft.com/cognitiveservices/v1"
        req = urllib.request.Request(
            url,
            data=ssml.encode("utf-8"),
            method="POST",
            headers={
                "Ocp-Apim-Subscription-Key": key,
                "Content-Type": "application/ssml+xml",
                "X-Microsoft-OutputFormat": "audio-24khz-96kbitrate-mono-mp3",
                "User-Agent": "sanskaroot-root-media-cloud",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                audio_bytes = resp.read()
            out_mp3.write_bytes(audio_bytes)
            new_total = used + char_len
            _save_monthly_usage(month_key, new_total)
            print(f"[AZURE-TTS] OK ({emotion}, {voice}, {char_len} chars). Monthly guard: {new_total}/{AZURE_MONTHLY_SAFE_CAP}")
            return {
                "engine": "azure",
                "voice": voice,
                "emotion": emotion,
                "chars": char_len,
                "monthly_used": new_total,
                "monthly_cap": AZURE_MONTHLY_SAFE_CAP,
                "boundaries": [],
            }
        except Exception as exc:
            print(f"[AZURE-TTS] Fallback to edge-tts due to error: {exc}")
    else:
        reason = "missing key/region" if not (key and reg) else f"free-tier safe cap reached ({used}+{char_len}>{AZURE_MONTHLY_SAFE_CAP})"
        print(f"[AZURE-TTS] Skipped ({reason}) -> using free edge-tts fallback.")

    boundaries = asyncio.run(_edge_fallback(text, voice, out_mp3))
    print(f"[EDGE-TTS] OK ({voice}, {len(boundaries)} WordBoundary events).")
    return {
        "engine": "edge-tts",
        "voice": voice,
        "emotion": emotion,
        "chars": char_len,
        "monthly_used": used,
        "monthly_cap": AZURE_MONTHLY_SAFE_CAP,
        "boundaries": boundaries,
    }
