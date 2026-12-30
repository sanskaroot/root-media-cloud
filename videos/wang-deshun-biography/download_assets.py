#!/usr/bin/env python3
"""Download only Pexels Free-license contextual b-roll listed in asset_manifest.json."""
import json, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
manifest=json.loads((ROOT/"asset_manifest.json").read_text(encoding="utf-8"))
out=ROOT/"assets"/"stock";out.mkdir(parents=True,exist_ok=True)
for item in manifest["assets"]:
    target=out/item["file"]
    if target.exists() and target.stat().st_size>10000:
        print("[REUSE]",item["id"],target.stat().st_size);continue
    cmd=["yt-dlp","--no-playlist","--no-warnings","--format","best[height<=1080]/best",
         "--merge-output-format","mp4","--output",str(target),item["url"]]
    print("[DOWNLOAD]",item["id"],item["url"],flush=True)
    subprocess.run(cmd,check=True)
    if not target.exists() or target.stat().st_size<10000:
        raise RuntimeError("Download missing or too small: "+item["id"])
    subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_type,width,height","-of","json",str(target)],check=True)
print("[ASSETS] all contextual b-roll downloaded and probed")
