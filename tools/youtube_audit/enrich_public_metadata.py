#!/usr/bin/env python3
"""Bounded, metadata-only enrichment for a slice of a public YouTube uploads playlist."""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CHANNEL_ID = "UCqQ9lHQfMtObMX8jbLmRV7w"
UPLOADS_PLAYLIST_ID = "UUqQ9lHQfMtObMX8jbLmRV7w"
VIDEO_ID_RE = re.compile(r"^[A-Za-z0-9_-]{11}$")
MAX_LIMIT = 50
REQUEST_DELAY_SECONDS = 1.5
SOCKET_TIMEOUT_SECONDS = 20


def find_inventory_json(inventory_dir: Path) -> Path:
    """Return the sole primary inventory JSON, excluding its companion manifest."""
    candidates = sorted(
        path for path in inventory_dir.glob("public-uploads-*.json")
        if not path.name.endswith(".manifest.json")
    )
    if len(candidates) != 1:
        raise ValueError(
            f"Expected exactly one primary inventory JSON, found {len(candidates)}"
        )
    return candidates[0]


def select_slice(videos: list[dict[str, Any]], offset: int, limit: int) -> list[dict[str, Any]]:
    if offset < 0:
        raise ValueError("offset must be >= 0")
    if limit < 1 or limit > MAX_LIMIT:
        raise ValueError(f"limit must be between 1 and {MAX_LIMIT}")
    return videos[offset : offset + limit]


def _metadata(info: dict[str, Any]) -> dict[str, Any]:
    return {
        "upload_date": info.get("upload_date") or "",
        "timestamp": info.get("timestamp"),
        "duration_seconds": info.get("duration"),
        "view_count": info.get("view_count"),
        "like_count": info.get("like_count"),
        "comment_count": info.get("comment_count"),
        "availability": info.get("availability") or "public_or_unclassified",
        "extractor": info.get("extractor_key") or info.get("extractor") or "youtube",
    }


def enrich_rows(
    rows: list[dict[str, Any]],
    ydl_factory,
    *,
    sleep_fn=time.sleep,
    delay_seconds: float = REQUEST_DELAY_SECONDS,
) -> list[dict[str, Any]]:
    """Fetch metadata sequentially. Each row is retained even when enrichment fails."""
    results: list[dict[str, Any]] = []
    options = {
        "skip_download": True,
        "simulate": True,
        "ignoreerrors": False,
        "quiet": True,
        "no_warnings": True,
        "socket_timeout": SOCKET_TIMEOUT_SECONDS,
        "retries": 1,
        "extractor_retries": 1,
        "fragment_retries": 0,
        "skip_unavailable_fragments": True,
    }
    with ydl_factory(options) as ydl:
        for index, row in enumerate(rows):
            result = dict(row)
            video_id = str(row.get("video_id") or "")
            result["enrichment_status"] = "invalid_video_id"
            result["error_type"] = ""
            if VIDEO_ID_RE.fullmatch(video_id):
                try:
                    info = ydl.extract_info(
                        f"https://www.youtube.com/watch?v={video_id}",
                        download=False,
                    )
                    if not isinstance(info, dict):
                        result["enrichment_status"] = "no_metadata_returned"
                    else:
                        result.update(_metadata(info))
                        result["enrichment_status"] = "success"
                except Exception as exc:  # keep the failure type, never dump response/body
                    result["enrichment_status"] = "error"
                    result["error_type"] = type(exc).__name__
            results.append(result)
            if index + 1 < len(rows) and delay_seconds > 0:
                sleep_fn(delay_seconds)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--limit", type=int, default=50)
    parser.add_argument("--output-dir", type=Path, default=Path("reports/youtube/suraj-singh/enrichment"))
    args = parser.parse_args()

    if args.offset < 0 or not 1 <= args.limit <= MAX_LIMIT:
        parser.error(f"--offset must be >= 0 and --limit must be 1..{MAX_LIMIT}")

    try:
        from yt_dlp import YoutubeDL
    except ImportError:
        print("ERROR: yt-dlp is not installed", file=sys.stderr)
        return 2

    payload = json.loads(args.inventory.read_text(encoding="utf-8"))
    if payload.get("channel", {}).get("channel_id") != CHANNEL_ID:
        print("ERROR: inventory channel ID mismatch; refusing enrichment", file=sys.stderr)
        return 2
    if payload.get("source", {}).get("playlist_id") != UPLOADS_PLAYLIST_ID:
        print("ERROR: inventory playlist ID mismatch; refusing enrichment", file=sys.stderr)
        return 2

    videos = payload.get("videos")
    if not isinstance(videos, list):
        print("ERROR: inventory videos must be a list", file=sys.stderr)
        return 2
    ids = [str(row.get("video_id") or "") for row in videos if isinstance(row, dict)]
    if len(ids) != len(videos) or len(set(ids)) != len(ids):
        print("ERROR: inventory contains malformed rows or duplicate video IDs", file=sys.stderr)
        return 2
    if payload.get("complete") is not True or payload.get("errors"):
        print("ERROR: source inventory is not marked complete or contains extraction errors", file=sys.stderr)
        return 2
    expected_count = payload.get("expected_playlist_count")
    if expected_count is not None and int(expected_count) != len(videos):
        print("ERROR: source inventory count does not match expected playlist count", file=sys.stderr)
        return 2
    selected = select_slice(videos, args.offset, args.limit)
    if not selected:
        print("ERROR: selected slice is empty; check offset", file=sys.stderr)
        return 2

    retrieved_at = datetime.now(timezone.utc).isoformat()
    rows = enrich_rows(selected, YoutubeDL)
    successful = sum(r["enrichment_status"] == "success" for r in rows)
    errors = sum(r["enrichment_status"] == "error" for r in rows)
    invalid = sum(r["enrichment_status"] == "invalid_video_id" for r in rows)
    date_count = sum(bool(r.get("upload_date")) for r in rows)
    timestamp_count = sum(r.get("timestamp") is not None for r in rows)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    output_path = args.output_dir / f"public-metadata-offset-{args.offset}-limit-{args.limit}-{stamp}.json"
    result = {
        "schema_version": 1,
        "retrieved_at": retrieved_at,
        "channel_id": CHANNEL_ID,
        "source": "public_uploads_playlist_video_metadata",
        "source_playlist_id": UPLOADS_PLAYLIST_ID,
        "offset": args.offset,
        "requested_limit": args.limit,
        "selected_count": len(selected),
        "completed_count": len(rows),
        "successful_count": successful,
        "error_count": errors,
        "invalid_id_count": invalid,
        "upload_date_present": date_count,
        "timestamp_present": timestamp_count,
        "media_downloaded": False,
        "transcripts_downloaded": False,
        "videos": rows,
    }
    output_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": "COMPLETE" if successful == len(rows) else "PARTIAL",
        "output": str(output_path),
        "offset": args.offset,
        "selected": len(selected),
        "successful": successful,
        "errors": errors,
        "invalid_ids": invalid,
        "upload_dates_present": date_count,
        "timestamps_present": timestamp_count,
        "media_downloaded": False,
    }, ensure_ascii=False))
    return 0 if successful == len(rows) else 3


if __name__ == "__main__":
    raise SystemExit(main())
