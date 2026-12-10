#!/usr/bin/env python3
"""Deterministic offline validation for the committed jungle scene source."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SCENE = ROOT / "motion-graphics/hyperframes-pilot/jungle-intro/index.html"

def validate(text: str) -> None:
    if not text or len(text.encode("utf-8")) > 30_000:
        raise ValueError("scene is empty or exceeds 30 KB")
    low = text.lower()
    required = (
        "<!doctype html", 'id="root"', 'data-composition-id="root"',
        'data-start="0"', 'data-width="1280"', 'data-height="720"',
        'data-duration="20"', "./node_modules/gsap/dist/gsap.min.js",
        "gsap.timeline", "window.__timelines.root", "sanskaroot kids",
        "</html>", "</script>",
    )
    missing = [item for item in required if item.lower() not in low]
    if missing:
        raise ValueError("missing required markers: " + ", ".join(missing))
    forbidden = (
        r"https?://", r"@import\s", r"\bfetch\s*\(",
        r"\bXMLHttpRequest\b", r"\bWebSocket\b", r"\beval\s*\(",
        r"\bimport\s*\(", r"<\s*(iframe|object|embed)\b",
        r"\bon[a-z]+\s*=", r"javascript\s*:",
        r"(?i)gh[pousr]_[A-Za-z0-9]{20,}",
        r"(?i)github_pat_[A-Za-z0-9_]{20,}",
        r"(?i)Bearer\s+[A-Za-z0-9._~+/-]{16,}",
    )
    for pattern in forbidden:
        if re.search(pattern, text, re.I):
            raise ValueError("forbidden network, executable, event-handler, or credential pattern")
    if "SANSKAROOT KIDS" not in text:
        raise ValueError("exact end title missing")
    if not all(marker in text for marker in ('id="rabbit"', 'id="lion"', 'id="sparkles"')):
        raise ValueError("required original characters/effects missing")
    # Keep SVG base positioning on outer groups; GSAP must animate inner wrappers.
    for marker in ('<g id="rabbit" transform="translate(390 420)"><g id="rabbit-motion">', '<g id="lion" transform="translate(875 420)"><g id="lion-motion">', 'tl.from("#rabbit-motion"', 'tl.from("#lion-motion"'):
        if marker not in text:
            raise ValueError("character SVG base transform / GSAP motion wrapper boundary missing")

def main() -> int:
    try:
        source = SCENE.read_text(encoding="utf-8")
        validate(source)
    except Exception as exc:
        print(f"SCENE_VALIDATION: FAIL — {exc}")
        return 1
    print("SCENE_VALIDATION: PASS")
    print(f"SCENE_BYTES: {SCENE.stat().st_size}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
