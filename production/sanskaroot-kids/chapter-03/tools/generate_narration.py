#!/usr/bin/env python3
"""Generate complete Chapter 03 English narration using one Edge Neural voice."""
from __future__ import annotations
import asyncio, json, re, shutil, subprocess, sys
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parents[4]
CHAPTER = ROOT / "production" / "sanskaroot-kids" / "chapter-03"
SCRIPT = CHAPTER / "narration-script.md"
OUT = CHAPTER / "audio"
VOICE = "en-US-AriaNeural"
RATE = "+0%"
VOLUME = "+0%"
PITCH = "+0Hz"
MAX_CONCURRENT = 4

def read_segments():
    text = SCRIPT.read_text(encoding="utf-8")
    blocks = re.split(r"(?m)^## (VO-\d{3}) — (SRC-L\d{3}) \(source line (\d+)\)\s*$", text)
    segments = []
    for i in range(1, len(blocks), 4):
        vo_id, source_id, line_no, body = blocks[i:i+4]
        kind = re.search(r"(?m)^- Type: (.+)$", body)
        narration = re.search(r"(?m)^- Narration: (.*)$", body)
        boards = re.search(r"(?m)^- Board: (.*)$", body)
        if not narration or not kind or kind.group(1).strip() == "formatting_only":
            continue
        spoken = narration.group(1).strip()
        if not spoken:
            continue
        segments.append({
            "vo_id": vo_id, "source_id": source_id, "source_line": int(line_no),
            "board_ids": [x.strip() for x in (boards.group(1) if boards else "").split(",") if x.strip()],
            "text": spoken,
        })
    return segments

async def main():
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise SystemExit("ffmpeg and ffprobe are required")
    segments = read_segments()
    if not segments:
        raise SystemExit("No spoken narration segments found")
    OUT.mkdir(parents=True, exist_ok=True)
    semaphore = asyncio.Semaphore(MAX_CONCURRENT)
    async def synthesize(index, item):
        target = OUT / f"{index:03d}_{item['vo_id']}.mp3"
        if target.exists() and target.stat().st_size > 1000:
            return target
        async with semaphore:
            communicate = edge_tts.Communicate(item["text"], VOICE, rate=RATE, volume=VOLUME, pitch=PITCH)
            await communicate.save(str(target))
        if not target.exists() or target.stat().st_size < 1000:
            raise RuntimeError(f"TTS produced an empty segment: {item['vo_id']}")
        return target
    paths = await asyncio.gather(*(synthesize(i, item) for i, item in enumerate(segments, 1)))
    concat = OUT / "concat.txt"
    concat.write_text("".join(f"file '{p.name}'\n" for p in paths), encoding="utf-8")
    final_audio = OUT / "chapter-03-english-narration.mp3"
    subprocess.run(["ffmpeg","-hide_banner","-y","-f","concat","-safe","0","-i",str(concat),"-c:a","libmp3lame","-b:a","192k",str(final_audio)],check=True)
    timings=[]
    for item,path in zip(segments,paths):
        probe=subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","json",str(path)],text=True)
        duration=float(json.loads(probe)["format"]["duration"])
        timings.append({**item,"audio_file":path.name,"duration_seconds":duration})
    manifest={
      "voice":VOICE,"rate":RATE,"pitch":PITCH,"volume":VOLUME,
      "audio_file":str(final_audio.relative_to(ROOT)),
      "segment_count":len(segments),
      "total_duration_seconds":sum(x["duration_seconds"] for x in timings),
      "segments":timings,
      "note":"Voice is generated through Edge Neural TTS. Confirmed script coverage is separate from pronunciation listening review."
    }
    (OUT/"narration-timings.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(f"VOICE={VOICE}")
    print(f"SEGMENTS={len(segments)}")
    print(f"DURATION_SECONDS={manifest['total_duration_seconds']:.2f}")
    print(f"AUDIO={final_audio}")
    print(f"TIMINGS={OUT/'narration-timings.json'}")

if __name__ == "__main__":
    asyncio.run(main())
