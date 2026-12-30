#!/usr/bin/env python3
"""Download and strictly validate the free Pexels contextual b-roll manifest."""
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urlparse

from curl_cffi import requests

ROOT = Path(__file__).resolve().parent
manifest = json.loads((ROOT / "asset_manifest.json").read_text(encoding="utf-8"))
out = ROOT / "assets" / "stock"
out.mkdir(parents=True, exist_ok=True)
inventory = {"license": manifest["license"], "assets": []}


def download_pexels(item, target):
    # Use Pexels' official download redirect, not yt-dlp's generic HTML-page scraper.
    match = re.search(r"/(?:video|videos)/[^/?#]*?(\d+)(?:/|$)", item["url"])
    if not match:
        match = re.search(r"(\d+)(?:/|$)", urlparse(item["url"]).path)
    if not match:
        raise RuntimeError(f"Cannot extract Pexels video ID for {item['id']}: {item['url']}")

    video_id = match.group(1)
    download_url = f"https://www.pexels.com/download/video/{video_id}/"
    partial = target.with_suffix(target.suffix + ".part")
    try:
        with requests.get(
            download_url,
            impersonate="chrome",
            allow_redirects=True,
            stream=True,
            timeout=(30, 180),
        ) as response:
            response.raise_for_status()
            final = urlparse(response.url)
            content_type = response.headers.get("content-type", "").split(";", 1)[0].lower()
            if final.scheme != "https" or final.hostname != "videos.pexels.com":
                raise RuntimeError(
                    f"Unexpected Pexels redirect for {item['id']}: "
                    f"HTTP {response.status_code}, host={final.hostname}, url={response.url}"
                )
            if content_type not in {"video/mp4", "application/octet-stream"}:
                raise RuntimeError(
                    f"Non-video response for {item['id']}: HTTP {response.status_code}, "
                    f"content-type={content_type}, host={final.hostname}"
                )
            with partial.open("wb") as handle:
                for chunk in response.iter_content(chunk_size=1024 * 1024):
                    if chunk:
                        handle.write(chunk)
        if not partial.exists() or partial.stat().st_size <= 10000:
            raise RuntimeError(f"Pexels returned an empty/short MP4 for {item['id']}")
        partial.replace(target)
    except Exception as exc:
        partial.unlink(missing_ok=True)
        raise RuntimeError(
            f"Official Pexels download endpoint failed for {item['id']} "
            f"(video_id={video_id}): {exc}"
        ) from exc


for item in manifest["assets"]:
    target = out / item["file"]
    if not (target.exists() and target.stat().st_size > 10000):
        print("[DOWNLOAD]", item["id"], flush=True)
        download_pexels(item, target)
    if not target.exists() or target.stat().st_size < 10000:
        raise RuntimeError("Download missing or too small: " + item["id"])
    probe = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration,size:stream=codec_type,codec_name,width,height",
        "-of", "json", str(target)
    ], text=True))
    if not any(s.get("codec_type") == "video" for s in probe.get("streams", [])):
        raise RuntimeError("No video stream: " + item["id"])
    inventory["assets"].append({
        **item, "bytes": target.stat().st_size, "probe": probe
    })
    print("[VERIFIED]", item["id"], target.stat().st_size, flush=True)

(ROOT / "assets" / "asset_inventory.json").write_text(
    json.dumps(inventory, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print("[ASSETS] all six contextual b-roll files downloaded and ffprobed")
