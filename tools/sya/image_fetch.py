#!/usr/bin/env python3
"""Fetch no-key Pollinations Classic images for private SYA test runs only.

Commercial/public reuse stays blocked until the exact model and provider rights
are reviewed. Prompts must not contain private or sensitive information.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ENDPOINT = "https://image.pollinations.ai/prompt/"
MIN_INTERVAL_SECONDS = 45
MAX_RESPONSE_BYTES = 15 * 1024 * 1024
ALLOWED_TYPES = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp"}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def fetch_image(prompt: str, destination: Path, *, timeout: int = 120, opener=urllib.request.urlopen) -> dict:
    clean = " ".join(prompt.split())
    if not clean or len(clean) > 1000:
        raise ValueError("Image prompt must contain 1–1,000 characters")
    query = urllib.parse.urlencode({"width": 768, "height": 432})
    url = ENDPOINT + urllib.parse.quote(clean, safe="") + "?" + query
    request = urllib.request.Request(url, headers={"User-Agent": "Sanskaroot-SYA-private-test/1.0"})
    with opener(request, timeout=timeout) as response:
        content_type = response.headers.get("Content-Type", "").split(";")[0].strip().lower()
        if content_type not in ALLOWED_TYPES:
            raise RuntimeError(f"Unexpected image content type: {content_type or 'missing'}")
        data = response.read(MAX_RESPONSE_BYTES + 1)
    if len(data) < 1024 or len(data) > MAX_RESPONSE_BYTES:
        raise RuntimeError("Image response is empty or exceeds the 15 MB limit")
    if content_type == "image/jpeg" and not data.startswith(b"\xff\xd8\xff"):
        raise RuntimeError("JPEG signature check failed")
    if content_type == "image/png" and not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise RuntimeError("PNG signature check failed")
    if content_type == "image/webp" and not (data.startswith(b"RIFF") and data[8:12] == b"WEBP"):
        raise RuntimeError("WebP signature check failed")
    destination.parent.mkdir(parents=True, exist_ok=True)
    suffix = ALLOWED_TYPES[content_type]
    output = destination.with_suffix(suffix)
    output.write_bytes(data)
    return {
        "path": output.as_posix(),
        "bytes": len(data),
        "sha256": sha256_bytes(data),
        "mime_type": content_type,
        "provider": "pollinations-classic",
        "rights_status": "pending_model_license_review",
        "usage_scope": "private_test_only",
        "prompt": clean,
    }


def generate(manifest_path: Path, output_dir: Path, *, private_test_only: bool = False, interval_seconds: int = MIN_INTERVAL_SECONDS) -> dict:
    if not private_test_only:
        raise ValueError("AI image generation is restricted to private test runs until rights review passes")
    if interval_seconds < MIN_INTERVAL_SECONDS:
        raise ValueError("Pollinations Classic requests must be spaced at least 45 seconds apart")
    source = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(source, list) or not 1 <= len(source) <= 6:
        raise ValueError("Manifest must contain 1–6 scene prompts")
    assets = []
    for index, item in enumerate(source):
        if not isinstance(item, dict) or not isinstance(item.get("scene_id"), str):
            raise ValueError("Each prompt needs a scene_id and prompt")
        if index:
            time.sleep(interval_seconds)
        assets.append(fetch_image(str(item.get("prompt", "")), output_dir / item["scene_id"]))
    return {
        "schema_version": "1.0",
        "provider": "pollinations-classic",
        "result": "pass",
        "usage_scope": "private_test_only",
        "commercial_rights_status": "pending",
        "assets": assets,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--receipt", required=True)
    parser.add_argument("--private-test-only", action="store_true", required=True)
    args = parser.parse_args()
    try:
        receipt = generate(Path(args.manifest), Path(args.output_dir), private_test_only=args.private_test_only)
        Path(args.receipt).write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"result": receipt["result"], "asset_count": len(receipt["assets"]), "usage_scope": receipt["usage_scope"]}))
        return 0
    except Exception as exc:
        print(f"SYA_IMAGE_FAILED: {type(exc).__name__}: {str(exc)[:180]}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
