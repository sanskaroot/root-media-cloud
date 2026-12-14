#!/usr/bin/env python3
"""Detect hard visual cuts and extract silent source shots for human classification."""
from __future__ import annotations
import csv, json, subprocess, sys
from pathlib import Path
from scenedetect import open_video, SceneManager
from scenedetect.detectors import ContentDetector
from PIL import Image, ImageDraw, ImageFont

source = Path(sys.argv[1])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
clips = out / "clips"
thumbs = out / "thumbnails"
clips.mkdir(exist_ok=True)
thumbs.mkdir(exist_ok=True)

video = open_video(str(source))
manager = SceneManager()
manager.add_detector(ContentDetector(threshold=24.0, min_scene_len=12))
manager.detect_scenes(video)
scenes = manager.get_scene_list()
if not scenes:
    scenes = [(video.base_timecode, video.duration)]

rows = []
for idx, (start_tc, end_tc) in enumerate(scenes, 1):
    start = max(0.0, start_tc.get_seconds())
    end = max(start + 0.12, end_tc.get_seconds())
    duration = end - start
    clip = clips / f"source-shot-{idx:03d}.mp4"
    thumb = thumbs / f"shot-{idx:03d}.jpg"
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-ss", f"{start:.3f}", "-i", str(source), "-t", f"{duration:.3f}",
        "-map", "0:v:0", "-an", "-c:v", "libx264", "-preset", "ultrafast",
        "-crf", "22", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(clip)
    ], check=True)
    mid = start + duration / 2
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-ss", f"{mid:.3f}", "-i", str(source), "-frames:v", "1",
        "-vf", "scale=360:-1", str(thumb)
    ], check=True)
    rows.append({
        "shot": idx, "start_seconds": round(start, 3), "end_seconds": round(end, 3),
        "duration_seconds": round(duration, 3),
        "clip": str(clip.relative_to(out)), "thumbnail": str(thumb.relative_to(out)),
        "audio": "removed"
    })

(out / "shot-manifest.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
with (out / "shot-manifest.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)

# Labeled contact sheet for visual classification: 3D reconstruction vs speaker vs other.
images = []
for row in rows:
    im = Image.open(out / row["thumbnail"]).convert("RGB")
    im.thumbnail((240, 300))
    tile = Image.new("RGB", (260, 342), "#101827")
    tile.paste(im, ((260-im.width)//2, 8))
    d = ImageDraw.Draw(tile)
    d.text((10, 314), f"SHOT {row['shot']:03d} | {row['start_seconds']:.1f}-{row['end_seconds']:.1f}s", fill="white")
    images.append(tile)
cols = 4
rows_n = (len(images) + cols - 1) // cols
sheet = Image.new("RGB", (cols*260, rows_n*342), "#080d16")
for i, im in enumerate(images):
    sheet.paste(im, ((i % cols)*260, (i // cols)*342))
sheet.save(out / "shot-contact-sheet.jpg", quality=88)
print(f"Extracted {len(rows)} silent shots to {clips}")
