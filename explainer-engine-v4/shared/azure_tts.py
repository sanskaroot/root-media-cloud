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

# Consistent single-speaker presets: subtle natural pace/pitch cues without jarring voice shifts
EMOTION_PRESETS = {
    "hook":     {"style": "general",  "degree": "1.0", "rate": "+3%", "pitch": "+1%"},
    "teach":    {"style": "general",  "degree": "1.0", "rate": "+0%", "pitch": "+0%"},
    "calm":     {"style": "general",  "degree": "1.0", "rate": "-2%", "pitch": "+0%"},
    "warning":  {"style": "general",  "degree": "1.0", "rate": "-1%", "pitch": "-1%"},
    "secret":   {"style": "general",  "degree": "1.0", "rate": "-3%", "pitch": "-1%"},
    "finale":      {"style": "general",  "degree": "1.0", "rate": "+10%", "pitch": "+1%"},
    "storyteller": {"style": "general",  "degree": "1.0", "rate": "+10%", "pitch": "+0%"},
    "default":     {"style": "general",  "degree": "1.0", "rate": "+10%", "pitch": "+0%"},
}


def build_ssml(text: str, voice: str = DEFAULT_VOICE, emotion: str = "default", lang: str = "hi-IN") -> str:
    p = EMOTION_PRESETS.get(emotion, EMOTION_PRESETS["default"])
    safe_text = escape(text)
    if emotion == "storyteller":
        # Flowing documentary cadence locked at +10% speed (~137 WPM) with crisp pauses
        safe_text = (
            safe_text.replace("...", ' <break time="170ms"/>')
            .replace("—", ' <break time="140ms"/>')
            .replace("!", '! <break time="200ms"/>')
            .replace("?", '? <break time="200ms"/>')
            .replace("।", '। <break time="150ms"/>')
        )
    else:
        # Add natural micro-breaks after sentence-ending punctuation
        safe_text = safe_text.replace("!", '! <break time="200ms"/>').replace("।", '। <break time="180ms"/>')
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


async def _edge_fallback(text: str, voice: str, out_mp3: Path, rate: str = "+10%") -> list[dict]:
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


def align_word_timings(
    text: str,
    target_dur: float,
    voice: str = DEFAULT_VOICE,
    rate: str = "+10%",
    existing_boundaries: list[dict] | None = None,
) -> list[dict]:
    """Returns word-level {word, start, end} list aligned to `target_dur` seconds.

    Uses `existing_boundaries` if present; otherwise queries free `edge-tts` WordBoundary
    (same SwaraNeural acoustic model, zero Azure char quota) and linearly scales to `target_dur`,
    falling back to weighted character-length distribution if offline.
    """
    import tempfile

    boundaries = list(existing_boundaries or [])
    if not boundaries:
        try:
            with tempfile.NamedTemporaryFile(suffix=".mp3", delete=True) as tmp:
                boundaries = asyncio.run(_edge_fallback(text, voice, Path(tmp.name), rate=rate))
        except Exception as exc:
            print(f"[WORD-SYNC] edge-tts boundary fetch skipped ({exc}); using weighted fallback.")
            boundaries = []

    if boundaries:
        last_end = max(b["offset_s"] + max(b["duration_s"], 0.12) for b in boundaries)
        scale = (target_dur / last_end) if last_end > 0 else 1.0
        aligned = []
        for idx, b in enumerate(boundaries):
            st = round(b["offset_s"] * scale, 3)
            en = round((b["offset_s"] + max(b["duration_s"], 0.14)) * scale, 3)
            if idx + 1 < len(boundaries):
                nxt = round(boundaries[idx + 1]["offset_s"] * scale, 3)
                en = max(en, nxt)
            aligned.append({"word": b["text"], "start": st, "end": min(round(target_dur, 3), en)})
        if aligned:
            aligned[-1]["end"] = round(target_dur, 3)
            return aligned

    words = [w for w in text.split() if w.strip()]
    weights = [max(2, len(w.strip(".,!?।—…"))) for w in words]
    total_w = sum(weights) or 1
    cur = 0.0
    aligned = []
    for w, wt in zip(words, weights):
        d = (wt / total_w) * target_dur
        aligned.append({"word": w, "start": round(cur, 3), "end": round(cur + d, 3)})
        cur += d
    if aligned:
        aligned[-1]["end"] = round(target_dur, 3)
    return aligned

