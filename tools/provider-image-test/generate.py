#!/usr/bin/env python3
"""One-image provider smoke test. Never prints secrets or raw provider error bodies."""
import argparse
import base64
import json
import os
import sys
import time
from pathlib import Path

import requests
from PIL import Image
from io import BytesIO

PROMPT = (
    "Create a premium cinematic editorial photograph of a majestic Bengal tiger "
    "standing on a mossy rock beside a misty forest stream at dawn, natural anatomy, "
    "realistic fur detail, soft golden light filtering through trees, layered depth, "
    "beautiful composition, no text, no watermark, square image."
)
OUT = Path("provider-image-test")
OUT.mkdir(parents=True, exist_ok=True)
MANIFEST = OUT / "manifest.json"


def load_manifest():
    if MANIFEST.exists():
        return json.loads(MANIFEST.read_text(encoding="utf-8"))
    return {"prompt": PROMPT, "providers": {}}


def save_result(provider, model, image_bytes, suffix, elapsed, http_status):
    image = Image.open(BytesIO(image_bytes)).convert("RGB")
    path = OUT / f"{provider}.{suffix}"
    image.save(path, format="PNG" if suffix == "png" else "JPEG", quality=95)
    data = load_manifest()
    data["providers"][provider] = {
        "status": "success",
        "model": model,
        "http_status": http_status,
        "duration_seconds": round(elapsed, 3),
        "width": image.width,
        "height": image.height,
        "file": str(path),
        "bytes": path.stat().st_size,
    }
    MANIFEST.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"{provider.upper()}_STATUS=SUCCESS")
    print(f"{provider.upper()}_MODEL={model}")
    print(f"{provider.upper()}_HTTP_STATUS={http_status}")
    print(f"{provider.upper()}_GENERATION_SECONDS={elapsed:.3f}")
    print(f"{provider.upper()}_IMAGE={path} {image.width}x{image.height}")


def fail(provider, status, reason_code):
    data = load_manifest()
    data["providers"][provider] = {
        "status": "failed",
        "http_status": status,
        "reason_code": reason_code,
    }
    MANIFEST.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"{provider.upper()}_STATUS=FAILED")
    print(f"{provider.upper()}_HTTP_STATUS={status}")
    print(f"{provider.upper()}_REASON={reason_code}")
    raise SystemExit(1)


def gemini():
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        fail("gemini", 0, "MISSING_SECRET")
    model = "gemini-3.1-flash-image"
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    payload = {
        "contents": [{"role": "user", "parts": [{"text": PROMPT}]}],
        "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "1:1"}},
    }
    start = time.monotonic()
    try:
        response = requests.post(
            url, headers={"x-goog-api-key": key, "Content-Type": "application/json"},
            json=payload, timeout=240,
        )
    except requests.RequestException as exc:
        fail("gemini", 0, type(exc).__name__)
    elapsed = time.monotonic() - start
    if response.status_code != 200:
        # Do not print or persist provider response text; it may echo sensitive metadata.
        fail("gemini", response.status_code, "PROVIDER_HTTP_ERROR")
    try:
        body = response.json()
        parts = body["candidates"][0]["content"]["parts"]
        image_part = next(p for p in parts if "inlineData" in p or "inline_data" in p)
        blob = image_part.get("inlineData", image_part.get("inline_data"))
        raw = base64.b64decode(blob["data"], validate=True)
    except Exception as exc:
        fail("gemini", response.status_code, f"INVALID_IMAGE_RESPONSE_{type(exc).__name__}")
    save_result("gemini", model, raw, "png", elapsed, response.status_code)


def nvidia():
    key = os.environ.get("NVIDIA_API_KEY")
    if not key:
        fail("nvidia", 0, "MISSING_SECRET")
    model = "black-forest-labs/flux.2-klein-4b"
    url = "https://ai.api.nvidia.com/v1/genai/black-forest-labs/flux.2-klein-4b"
    payload = {"prompt": PROMPT, "width": 1024, "height": 1024, "steps": 4, "samples": 1}
    start = time.monotonic()
    try:
        response = requests.post(
            url, headers={"Authorization": f"Bearer {key}", "Accept": "application/json",
                          "Content-Type": "application/json"},
            json=payload, timeout=240,
        )
    except requests.RequestException as exc:
        fail("nvidia", 0, type(exc).__name__)
    elapsed = time.monotonic() - start
    if response.status_code != 200:
        fail("nvidia", response.status_code, "PROVIDER_HTTP_ERROR")
    try:
        body = response.json()
        raw = base64.b64decode(body["artifacts"][0]["base64"], validate=True)
        finish = body["artifacts"][0].get("finishReason", "UNKNOWN")
        if finish != "SUCCESS":
            fail("nvidia", response.status_code, f"FINISH_{finish}")
    except SystemExit:
        raise
    except Exception as exc:
        fail("nvidia", response.status_code, f"INVALID_IMAGE_RESPONSE_{type(exc).__name__}")
    save_result("nvidia", model, raw, "jpg", elapsed, response.status_code)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("provider", choices=["gemini", "nvidia"])
    args = parser.parse_args()
    (gemini if args.provider == "gemini" else nvidia)()
