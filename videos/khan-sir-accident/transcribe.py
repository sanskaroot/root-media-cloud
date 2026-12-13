#!/usr/bin/env python3
"""Free, deterministic Hindi narration transcription for the Khan Sir film."""
import hashlib, json, subprocess
from pathlib import Path
from faster_whisper import WhisperModel

root = Path(__file__).resolve().parent
audio = root / "assets" / "khansiracc.m4a"
probe = subprocess.run([
    "ffprobe", "-v", "error", "-show_entries",
    "format=duration,size:stream=codec_name,sample_rate,channels",
    "-of", "json", str(audio)
], check=True, capture_output=True, text=True)
meta = json.loads(probe.stdout)
sha = hashlib.sha256(audio.read_bytes()).hexdigest()

model = WhisperModel("base", device="cpu", compute_type="int8")
segments, info = model.transcribe(
    str(audio), language="hi", word_timestamps=True,
    vad_filter=True, beam_size=5
)
words = []
for seg in segments:
    for w in (seg.words or []):
        token = (w.word or "").strip()
        if token:
            words.append({"start": round(float(w.start), 3),
                          "end": round(float(w.end), 3),
                          "text": token})

(root / "transcript.json").write_text(json.dumps({
    "language": info.language,
    "language_probability": round(float(info.language_probability), 4),
    "audio_sha256": sha,
    "duration": float(meta["format"]["duration"]),
    "words": words
}, ensure_ascii=False, indent=2), encoding="utf-8")
(root / "transcript.txt").write_text(" ".join(w["text"] for w in words), encoding="utf-8")

def stamp(sec):
    ms = round(sec * 1000)
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

# Readable caption groups, preserving exact word-level timing in transcript.json.
groups, cur = [], []
for w in words:
    if cur and (len(cur) >= 6 or w["start"] - cur[-1]["end"] > 0.48):
        groups.append(cur); cur = []
    cur.append(w)
if cur: groups.append(cur)
srt = []
for i, group in enumerate(groups, 1):
    srt.append(f"{i}\n{stamp(group[0]['start'])} --> {stamp(group[-1]['end'])}\n" +
               " ".join(w["text"] for w in group))
(root / "captions.srt").write_text("\n\n".join(srt) + "\n", encoding="utf-8")

stream = meta["streams"][0] if meta.get("streams") else {}
report = [
    "# Narration technical report",
    f"- File: khansiracc.m4a",
    f"- SHA256: {sha}",
    f"- Duration: {float(meta['format']['duration']):.3f} seconds",
    f"- Size: {int(meta['format']['size']):,} bytes",
    f"- Codec: {stream.get('codec_name', 'unknown')}",
    f"- Sample rate: {stream.get('sample_rate', 'unknown')} Hz",
    f"- Channels: {stream.get('channels', 'unknown')}",
    f"- Transcription: faster-whisper base, Hindi hint, CPU int8, word timestamps",
    f"- Word records: {len(words)}",
    f"- Detected language: {info.language} ({float(info.language_probability):.3f})",
]
(root / "narration-report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
print("\n".join(report))
