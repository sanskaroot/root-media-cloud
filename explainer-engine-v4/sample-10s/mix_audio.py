#!/usr/bin/env python3
"""Generates clean Hindi voice (edge-tts + WordBoundary JSON) and synthesized SFX (whoosh/pop/click/chime), then muxes with sample-10s.mp4."""
import asyncio
import json
import math
import struct
import subprocess
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets" / "audio"
ASSETS.mkdir(parents=True, exist_ok=True)

SR = 44100


def write_wav(path: Path, samples: list[float]):
    with wave.open(str(path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        frames = bytearray()
        for s in samples:
            val = max(-1.0, min(1.0, s))
            frames.extend(struct.pack("<h", int(val * 32767)))
        wf.writeframes(bytes(frames))


def make_whoosh(path: Path, dur: float = 0.42):
    n = int(SR * dur)
    samples = []
    for i in range(n):
        t = i / SR
        env = math.sin(math.pi * (i / n)) ** 1.8
        # Deterministic pseudo-noise sweep
        noise = math.sin(i * 0.17 + math.sin(i * 0.008) * 12) * 0.5 + math.sin(i * 0.05) * 0.5
        freq = 180 + 900 * (i / n)
        tone = math.sin(2 * math.pi * freq * t)
        samples.append((0.28 * noise + 0.18 * tone) * env)
    write_wav(path, samples)


def make_pop(path: Path, dur: float = 0.11):
    n = int(SR * dur)
    samples = []
    for i in range(n):
        t = i / SR
        env = math.exp(-t * 42)
        freq = 560 * math.exp(-t * 14) + 120
        samples.append(0.45 * math.sin(2 * math.pi * freq * t) * env)
    write_wav(path, samples)


def make_chime(path: Path, dur: float = 0.48):
    n = int(SR * dur)
    samples = []
    for i in range(n):
        t = i / SR
        env = math.exp(-t * 6.5)
        sig = 0.35 * math.sin(2 * math.pi * 880 * t) + 0.25 * math.sin(2 * math.pi * 1318.5 * t)
        samples.append(sig * env)
    write_wav(path, samples)


def make_hindi_voice_and_boundaries():
    import sys
    sys.path.insert(0, str(ROOT.parent / "shared"))
    import azure_tts

    text = (
        "जो काम घंटों लेता था, अब सिर्फ़ कुछ सेकंड में! "
        "ज़ीरो से प्रो, आसान हिंदी में। "
        "एक प्रॉम्प्ट टाइप करो, और पाओ रिसर्च, डिज़ाइन और कोड!"
    )
    voice_path = ASSETS / "voice.mp3"
    result = azure_tts.synthesize(
        text=text,
        out_mp3=voice_path,
        voice="hi-IN-SwaraNeural",
        emotion="hook",
        lang="hi-IN",
    )
    (ASSETS / "word_boundaries.json").write_text(
        json.dumps(result["boundaries"], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (ASSETS / "tts_meta.json").write_text(
        json.dumps({k: v for k, v in result.items() if k != "boundaries"}, indent=2),
        encoding="utf-8",
    )


def main():
    whoosh = ASSETS / "whoosh.wav"
    pop = ASSETS / "pop.wav"
    chime = ASSETS / "chime.wav"
    make_whoosh(whoosh)
    make_pop(pop)
    make_chime(chime)
    make_hindi_voice_and_boundaries()

    voice_mp3 = ASSETS / "voice.mp3"
    mixed_m4a = ASSETS / "mixed-10s.m4a"
    # Combine voice + timed SFX cues matching the 4 visual beats:
    # whoosh @ 2.15s, 4.85s, 7.45s | pop @ 7.05s (button click) | chime @ 8.1s (checkmarks)
    cmd = [
        "ffmpeg", "-y",
        "-i", str(voice_mp3),
        "-i", str(whoosh),
        "-i", str(whoosh),
        "-i", str(whoosh),
        "-i", str(pop),
        "-i", str(chime),
        "-filter_complex",
        "[0:a]adelay=100|100,volume=1.0[v];"
        "[1:a]adelay=2150|2150,volume=0.45[w1];"
        "[2:a]adelay=4850|4850,volume=0.45[w2];"
        "[3:a]adelay=7450|7450,volume=0.45[w3];"
        "[4:a]adelay=7050|7050,volume=0.65[p1];"
        "[5:a]adelay=8100|8100,volume=0.55[c1];"
        "[v][w1][w2][w3][p1][c1]amix=inputs=6:duration=longest:dropout_transition=0,"
        "apad=whole_dur=10,atrim=0:10,loudnorm=I=-14:TP=-1.5:LRA=11[aout]",
        "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", str(mixed_m4a)
    ]
    subprocess.check_call(cmd)
    print(f"[AUDIO] Mixed 10s master audio saved: {mixed_m4a}")


if __name__ == "__main__":
    main()
