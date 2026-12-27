#!/usr/bin/env python3
"""Mixes 7-beat Azure AI Speech (F0 Free Tier SSML + rich emotions) + synthesized SFX (whoosh/pop/chime) for the 38s Claude v4.1 Pilot."""
import json
import math
import struct
import subprocess
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets" / "audio"
ASSETS.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(ROOT.parent / "shared"))
import azure_tts

SR = 44100
BEATS = [
    ("b1", 0.15, "hook",    "कल्पना कीजिए — न वेबसाइट, न डेवलपर, न बड़ी टीम! जो काम घंटों लेता था, अब कुछ सेकंड में।"),
    ("b2", 5.25, "hook",    "आस्क लेस, क्रिएट मोर! वेबसाइट, बिजनेस प्लान, प्रेजेंटेशन और तैयार कोड।"),
    ("b3", 10.10, "teach",  "एक AI, पाँच ताकतें — रिसर्चर, राइटर, प्रोग्रामर, डिज़ाइनर और डिजिटल असिस्टेंट!"),
    ("b4", 15.65, "hook",   "क्लाउड AI मास्टरक्लास! ज़ीरो से प्रो — सिर्फ़ बातचीत नहीं, असली काम करवाना सीखें।"),
    ("b5", 20.85, "warning","ध्यान रहे — क्लाउड केवल सामान्य चैटबॉट नहीं है! यह एक असली AI असिस्टेंट है।"),
    ("b6", 26.45, "teach",  "लंबे डॉक्यूमेंट्स, लेखन और कोडिंग, और जटिल निर्देशों को कदम-दर-कदम पूरा करने की ताकत।"),
    ("b7", 31.85, "finale", "सही प्रॉम्प्ट लिखिए, फ्री प्लान समझिए, और काम के हिसाब से मॉडल चुनकर अभी शुरू कीजिए!"),
]


def write_wav(path: Path, samples: list[float]):
    with wave.open(str(path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        buf = bytearray()
        for s in samples:
            buf.extend(struct.pack("<h", int(max(-1.0, min(1.0, s)) * 32767)))
        wf.writeframes(bytes(buf))


def make_whoosh(path: Path, dur: float = 0.42):
    n = int(SR * dur)
    samples = []
    for i in range(n):
        t = i / SR
        env = math.sin(math.pi * (i / n)) ** 1.8
        noise = math.sin(i * 0.17 + math.sin(i * 0.008) * 12) * 0.5 + math.sin(i * 0.05) * 0.5
        tone = math.sin(2 * math.pi * (180 + 920 * (i / n)) * t)
        samples.append((0.26 * noise + 0.18 * tone) * env)
    write_wav(path, samples)


def make_pop(path: Path, dur: float = 0.11):
    n = int(SR * dur)
    samples = [0.46 * math.sin(2 * math.pi * (560 * math.exp(-(i/SR)*14) + 120) * (i/SR)) * math.exp(-(i/SR)*42) for i in range(n)]
    write_wav(path, samples)


def make_chime(path: Path, dur: float = 0.48):
    n = int(SR * dur)
    samples = [(0.34 * math.sin(2 * math.pi * 880 * (i/SR)) + 0.24 * math.sin(2 * math.pi * 1318.5 * (i/SR))) * math.exp(-(i/SR)*6.5) for i in range(n)]
    write_wav(path, samples)


def main():
    whoosh = ASSETS / "whoosh.wav"
    pop = ASSETS / "pop.wav"
    chime = ASSETS / "chime.wav"
    make_whoosh(whoosh)
    make_pop(pop)
    make_chime(chime)

    meta_log = []
    inputs = []
    filters = []
    idx = 0

    for bid, start_s, emotion, text in BEATS:
        out_mp3 = ASSETS / f"{bid}.mp3"
        res = azure_tts.synthesize(text=text, out_mp3=out_mp3, voice="hi-IN-SwaraNeural", emotion=emotion, lang="hi-IN")
        meta_log.append({"beat": bid, "engine": res["engine"], "emotion": emotion, "chars": res["chars"], "monthly_used": res["monthly_used"]})
        inputs += ["-i", str(out_mp3)]
        ms = int(start_s * 1000)
        filters.append(f"[{idx}:a]adelay={ms}|{ms},volume=1.0[a{idx}]")
        idx += 1

    # Add whoosh on each cut, chimes on checkmarks, pop on cursor click
    sfx_events = [
        (whoosh, 5000, 0.42), (whoosh, 9800, 0.42), (whoosh, 15400, 0.42),
        (whoosh, 20600, 0.42), (whoosh, 26200, 0.42), (whoosh, 31600, 0.42),
        (chime, 27500, 0.45), (chime, 27850, 0.45), (chime, 28200, 0.45),
        (pop, 36250, 0.65),
    ]
    for sfx_path, ms, vol in sfx_events:
        inputs += ["-i", str(sfx_path)]
        filters.append(f"[{idx}:a]adelay={ms}|{ms},volume={vol}[a{idx}]")
        idx += 1

    mix_labels = "".join(f"[a{i}]" for i in range(idx))
    filters.append(f"{mix_labels}amix=inputs={idx}:duration=longest:dropout_transition=0,apad=whole_dur=38,atrim=0:38,loudnorm=I=-14:TP=-1.5:LRA=11[aout]")

    mixed_m4a = ASSETS / "pilot-mixed-38s.m4a"
    cmd = ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", str(mixed_m4a)]
    subprocess.check_call(cmd)
    (ASSETS / "tts_meta_log.json").write_text(json.dumps(meta_log, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[MIX] Saved {mixed_m4a} ({len(meta_log)} beats)")


if __name__ == "__main__":
    main()
