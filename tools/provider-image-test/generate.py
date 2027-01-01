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
    "Create a premium cinematic landscape photograph of a peaceful alpine lake at sunrise, "
    "distant snow-capped mountains reflected in perfectly calm water, pine forest along the "
    "shore, soft golden morning light, natural colors, realistic photography, elegant "
    "composition, no people, no animals, no text, no watermark, square image."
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


def fail(provider, status, reason_code, diagnostics=None):
    data = load_manifest()
    data["providers"][provider] = {
        "status": "failed",
        "http_status": status,
        "reason_code": reason_code,
        "diagnostics": diagnostics or {},
    }
    MANIFEST.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"{provider.upper()}_STATUS=FAILED")
    print(f"{provider.upper()}_HTTP_STATUS={status}")
    print(f"{provider.upper()}_REASON={reason_code}")
    raise SystemExit(1)


def sanitized_gemini_error(response):
    """Keep only bounded, non-secret quota diagnostics; never persist raw provider JSON."""
    safe = {}
    try:
        error = response.json().get("error", {})
        if isinstance(error, dict):
            status = error.get("status")
            message = error.get("message")
            if isinstance(status, str):
                safe["provider_status"] = status[:80]
            if isinstance(message, str):
                safe["message"] = " ".join(message.split())[:800]
            details = error.get("details", [])
            if isinstance(details, list):
                reasons, metrics = [], []
                for item in details[:12]:
                    if not isinstance(item, dict):
                        continue
                    reason = item.get("reason")
                    if isinstance(reason, str) and reason not in reasons:
                        reasons.append(reason[:100])
                    metadata = item.get("metadata", {})
                    if isinstance(metadata, dict):
                        metric = metadata.get("quotaMetric")
                        if isinstance(metric, str) and metric not in metrics:
                            metrics.append(metric[:160])
                if reasons:
                    safe["reasons"] = reasons[:6]
                if metrics:
                    safe["quota_metrics"] = metrics[:4]
    except (ValueError, TypeError):
        safe["diagnostic_parse"] = "UNAVAILABLE"
    retry = response.headers.get("Retry-After")
    if retry and len(retry) <= 40:
        safe["retry_after"] = retry
    return safe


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
        fail("gemini", response.status_code, "PROVIDER_HTTP_ERROR",
             sanitized_gemini_error(response))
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
    # Switched from black-forest-labs/flux.2-klein-4b (globally returning CONTENT_FILTERED on NIM since Dec 19, 2026)
    model = "stabilityai/stable-diffusion-3-medium"
    url = "https://ai.api.nvidia.com/v1/genai/stabilityai/stable-diffusion-3-medium"
    payload = {
        "prompt": PROMPT,
        "cfg_scale": 5,
        "aspect_ratio": "1:1",
        "seed": 42,
        "steps": 30,
        "negative_prompt": "blurry, watermark, text, distorted",
        "mode": "text-to-image",
        "model": "sd3",
        "output_format": "jpeg",
    }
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
        fail("nvidia", response.status_code, "PROVIDER_HTTP_ERROR", {"model": model})
    try:
        body = response.json()
        if "artifacts" in body and body["artifacts"]:
            art = body["artifacts"][0]
            finish = art.get("finishReason", "SUCCESS")
            if finish != "SUCCESS":
                fail("nvidia", response.status_code, f"FINISH_{str(finish)[:80]}",
                     {"model": model, "finish_reason": str(finish)[:80]})
            raw = base64.b64decode(art["base64"], validate=True)
        elif "image" in body and isinstance(body["image"], str):
            finish = body.get("finish_reason", "SUCCESS")
            if finish != "SUCCESS":
                fail("nvidia", response.status_code, f"FINISH_{str(finish)[:80]}",
                     {"model": model, "finish_reason": str(finish)[:80]})
            raw = base64.b64decode(body["image"], validate=True)
        else:
            fail("nvidia", response.status_code, "INVALID_IMAGE_RESPONSE_NO_IMAGE_FIELD",
                 {"model": model, "keys": sorted(body.keys())[:10]})
    except SystemExit:
        raise
    except Exception as exc:
        fail("nvidia", response.status_code, f"INVALID_IMAGE_RESPONSE_{type(exc).__name__}",
             {"model": model})
    save_result("nvidia", model, raw, "jpg", elapsed, response.status_code)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("provider", choices=["gemini", "nvidia"])
    args = parser.parse_args()
    (gemini if args.provider == "gemini" else nvidia)()
