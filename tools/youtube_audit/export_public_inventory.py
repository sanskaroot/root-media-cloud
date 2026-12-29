#!/usr/bin/env python3
"""Read-only public YouTube uploads inventory exporter. Never downloads media."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CHANNEL_ID = "UCqQ9lHQfMtObMX8jbLmRV7w"
CHANNEL_HANDLE = "@surajsingh_1"
UPLOADS_PLAYLIST_ID = "UUqQ9lHQfMtObMX8jbLmRV7w"
PLAYLIST_URL = f"https://www.youtube.com/playlist?list={UPLOADS_PLAYLIST_ID}"

FIELDS = [
    "video_id", "title", "url", "upload_date", "timestamp",
    "duration_seconds", "view_count", "like_count", "comment_count",
    "availability", "extractor",
]


def normalize_entries(entries: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], int]:
    """Normalize public flat-playlist records and de-duplicate by video ID."""
    unique: dict[str, dict[str, Any]] = {}
    duplicates = 0
    for item in entries:
        if not isinstance(item, dict):
            continue
        video_id = item.get("id") or item.get("url")
        if not video_id:
            continue
        video_id = str(video_id).rsplit("=", 1)[-1].rsplit("/", 1)[-1]
        if video_id in unique:
            duplicates += 1
            continue
        row = {
            "video_id": video_id,
            "title": item.get("title") or "",
            "url": item.get("webpage_url") or item.get("url") or f"https://www.youtube.com/watch?v={video_id}",
            "upload_date": item.get("upload_date") or "",
            "timestamp": item.get("timestamp"),
            "duration_seconds": item.get("duration"),
            "view_count": item.get("view_count"),
            "like_count": item.get("like_count"),
            "comment_count": item.get("comment_count"),
            "availability": item.get("availability") or "public_or_unclassified",
            "extractor": item.get("extractor_key") or item.get("extractor") or "youtube",
        }
        unique[video_id] = row
    return list(unique.values()), duplicates


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", default="reports/youtube/suraj-singh/inventory")
    args = parser.parse_args()

    try:
        from yt_dlp import YoutubeDL
    except ImportError:
        print("ERROR: yt-dlp is not installed", file=sys.stderr)
        return 2

    retrieved_at = datetime.now(timezone.utc).isoformat()
    options = {
        "extract_flat": "in_playlist",
        "skip_download": True,
        "ignoreerrors": True,
        "quiet": True,
        "no_warnings": True,
        "extractor_args": {"youtube": {"skip": ["dash", "hls"]}},
    }
    try:
        with YoutubeDL(options) as ydl:
            info = ydl.extract_info(PLAYLIST_URL, download=False)
    except Exception as exc:
        print(f"ERROR: public playlist extraction failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1

    if not info:
        print("ERROR: YouTube returned no playlist metadata", file=sys.stderr)
        return 1

    entries = info.get("entries") or []
    rows, duplicate_count = normalize_entries(entries)
    expected = info.get("playlist_count")
    extractor_errors = [str(e) for e in info.get("errors", [])]
    complete = bool(rows) and not extractor_errors and (
        expected is None or len(rows) >= int(expected)
    )

    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    json_path = output / f"public-uploads-{stamp}.json"
    csv_path = output / f"public-uploads-{stamp}.csv"
    manifest_path = output / f"public-uploads-{stamp}.manifest.json"

    payload = {
        "schema_version": 1,
        "retrieved_at": retrieved_at,
        "channel": {
            "title": "SURAJ SINGH",
            "channel_id": CHANNEL_ID,
            "handle": CHANNEL_HANDLE,
            "channel_url": f"https://www.youtube.com/{CHANNEL_HANDLE}",
        },
        "source": {"type": "public_uploads_playlist", "playlist_id": UPLOADS_PLAYLIST_ID, "url": PLAYLIST_URL},
        "expected_playlist_count": expected,
        "row_count": len(entries),
        "unique_video_count": len(rows),
        "duplicate_count": duplicate_count,
        "complete": complete,
        "errors": extractor_errors,
        "videos": rows,
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with csv_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    manifest = {k: v for k, v in payload.items() if k != "videos"}
    manifest.update({"json_file": json_path.name, "csv_file": csv_path.name})
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({
        "status": "COMPLETE" if complete else "PARTIAL",
        "rows": len(entries),
        "unique_video_count": len(rows),
        "duplicate_count": duplicate_count,
        "expected_playlist_count": expected,
        "json": str(json_path),
        "csv": str(csv_path),
        "manifest": str(manifest_path),
    }, ensure_ascii=False))
    return 0 if complete else 3


if __name__ == "__main__":
    raise SystemExit(main())
