#!/usr/bin/env python3
"""Create curated, silent selects from the registered Khan Sir reconstruction source."""
from __future__ import annotations
import csv, json, subprocess, sys
from pathlib import Path

source = Path(sys.argv[1])
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
# Human-reviewed candidate shots; exclude speaker-only shots 002, 006 and 013.
selects = [
    (1, 0.000, 5.167, "SUV road hook"),
    (3, 9.783, 12.250, "Bihar Patna map"),
    (5, 12.700, 23.233, "Fortuner road and vehicle"),
    (7, 29.050, 35.467, "Night highway follow"),
    (8, 35.467, 44.900, "Aerial highway"),
    (10, 45.117, 47.500, "Injured passenger reconstruction"),
    (11, 47.500, 50.750, "Rescue arrival"),
    (12, 50.750, 55.983, "Hospital reconstruction"),
]
rows = []
for n, (shot, start, end, label) in enumerate(selects, 1):
    dest = out / f"select-{n:02d}-source-shot-{shot:03d}.mp4"
    subprocess.run([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-ss", f"{start:.3f}", "-i", str(source), "-t", f"{end-start:.3f}",
        "-map", "0:v:0", "-an", "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(dest)
    ], check=True)
    rows.append({"select": n, "source_shot": shot, "start_seconds": start,
                 "end_seconds": end, "duration_seconds": round(end-start, 3),
                 "label": label, "file": dest.name, "audio": "removed",
                 "speaker_only_shot": False})
with (out / "selects.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
(out / "selects.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
print(f"Created {len(rows)} curated silent selects; total {sum(r['duration_seconds'] for r in rows):.3f}s")
