#!/usr/bin/env python3
"""Download and strictly validate the free Pexels contextual b-roll manifest."""
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
manifest = json.loads((ROOT / "asset_manifest.json").read_text(encoding="utf-8"))
out = ROOT / "assets" / "stock"
out.mkdir(parents=True, exist_ok=True)
inventory = {"license": manifest["license"], "assets": []}

for item in manifest["assets"]:
    target = out / item["file"]
    if not (target.exists() and target.stat().st_size > 10000):
        cmd = [
            sys.executable, "-m", "yt_dlp", "--no-playlist", "--no-warnings",
            "--retries", "8", "--fragment-retries", "8", "--extractor-retries", "5",
            "--socket-timeout", "45", "--concurrent-fragments", "1",
            "--extractor-args", "generic:impersonate",
            "--format", "best[ext=mp4][height<=1080]/best[height<=1080]/best",
            "--merge-output-format", "mp4", "--output", str(target), item["url"],
        ]
        print("[DOWNLOAD]", item["id"], flush=True)
        try:
            subprocess.run(cmd, check=True)
        except subprocess.CalledProcessError as exc:
            raise RuntimeError(
                f"Download failed for {item['id']}. Pexels may still be blocking "
                "the runner; inspect the yt-dlp error before changing source URLs."
            ) from exc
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
