#!/usr/bin/env python3
"""Validate the registered raw source and cut 21 sequential, non-overlapping scene clips."""
import json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "assets" / "raw" / "videoplayback.2.mp4"
OUT = ROOT / "assets" / "raw" / "cuts"
OUT.mkdir(parents=True, exist_ok=True)

def probe(path):
    data=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(path)],text=True))
    video=next(s for s in data["streams"] if s["codec_type"]=="video")
    return float(data["format"]["duration"]), video

if not SRC.is_file() or SRC.stat().st_size < 100000:
    raise SystemExit("Registered raw footage is missing or unexpectedly small")
duration, video=probe(SRC)
if duration < 21:
    raise SystemExit(f"Raw footage too short for 21 scene cuts: {duration:.2f}s")
# Keep the full source intact; make 21 equal-duration sequential editorial cuts.
slot=duration/21.0
cuts=[]
for i in range(21):
    start=i*slot
    target=OUT/f"raw_{i+1:02d}.mp4"
    subprocess.run(["ffmpeg","-y","-v","error","-ss",f"{start:.3f}","-i",str(SRC),
        "-t",f"{slot:.3f}","-an","-vf","scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280",
        "-r","30","-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p",
        "-movflags","+faststart",str(target)],check=True)
    subprocess.run(["ffmpeg","-v","error","-i",str(target),"-f","null","-"],check=True)
    d,_=probe(target)
    cuts.append({"file":f"assets/raw/cuts/{target.name}","source_start":round(start,3),
                 "source_duration":round(d,3),"bytes":target.stat().st_size})
manifest={"source":"assets/raw/videoplayback.2.mp4","source_duration":duration,
          "source_bytes":SRC.stat().st_size,"source_video_codec":video.get("codec_name"),
          "source_width":video.get("width"),"source_height":video.get("height"),
          "method":"21 sequential equal-duration cuts; no content-aware claims",
          "cuts":cuts}
(ROOT/"assets/raw/raw_footage_manifest.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
print(json.dumps(manifest,indent=2))
