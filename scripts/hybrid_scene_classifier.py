#!/usr/bin/env python3
"""Deterministic scene-mode classifier and contract validator for Hybrid Film Production v1."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

MODES = {"still", "image_motion", "blender_animation", "hybrid"}
TOP_KEYS = {"schema_version", "film_id", "fps", "proxy", "scenes"}
SCENE_KEYS = {
    "scene_id", "order", "duration_seconds", "setting", "subject_motion",
    "layered_elements", "camera_move", "text", "audio", "transition",
    "assets", "review_state"
}
ASSET_KEYS = {"asset_id", "kind", "width", "height", "sha256"}
SHA_RE = re.compile(r"^[a-f0-9]{64}$")


def _fail(message: str) -> None:
    raise ValueError(message)


def classify_scene(scene: dict[str, Any]) -> str:
    """Choose the least expensive mode that preserves the declared storytelling."""
    if scene["subject_motion"]:
        return "blender_animation"
    if scene["layered_elements"]:
        return "hybrid"
    if scene["camera_move"] != "static" or scene["text"]["animated"] or scene["transition"] != "cut":
        return "image_motion"
    return "still"


def scene_cache_key(scene: dict[str, Any], render_settings: dict[str, Any]) -> str:
    payload = {"scene": scene, "render_settings": render_settings}
    canonical = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def validate_film(film: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(film, dict) or set(film) != TOP_KEYS:
        _fail(f"film keys must be exactly: {sorted(TOP_KEYS)}")
    if film["schema_version"] != "1.0.0":
        _fail("schema_version must be 1.0.0")
    if not isinstance(film["film_id"], str) or not film["film_id"].strip():
        _fail("film_id must be a non-empty string")
    fps = film["fps"]
    if type(fps) is not int or fps != 24:
        _fail("fps must be integer 24 for the hybrid proxy")
    proxy = film["proxy"]
    if not isinstance(proxy, dict) or set(proxy) != {"width", "height"}:
        _fail("proxy must contain exactly width and height")
    if proxy != {"width": 854, "height": 480}:
        _fail("first-minute proxy must be 854x480")
    scenes = film["scenes"]
    if not isinstance(scenes, list) or not scenes:
        _fail("scenes must be a non-empty array")

    seen_ids, seen_orders = set(), set()
    total_frames = 0
    output = []
    for index, scene in enumerate(scenes, 1):
        if not isinstance(scene, dict) or set(scene) != SCENE_KEYS:
            _fail(f"scene {index}: keys must be exactly {sorted(SCENE_KEYS)}")
        sid, order = scene["scene_id"], scene["order"]
        if not isinstance(sid, str) or not re.fullmatch(r"scene-[0-9]{2}", sid):
            _fail(f"scene {index}: invalid scene_id")
        if sid in seen_ids:
            _fail(f"duplicate scene_id: {sid}")
        if type(order) is not int or order < 1 or order in seen_orders:
            _fail(f"{sid}: order must be a unique positive integer")
        seen_ids.add(sid); seen_orders.add(order)
        duration = scene["duration_seconds"]
        if type(duration) not in (int, float) or duration <= 0:
            _fail(f"{sid}: duration_seconds must be positive")
        frames_float = duration * fps
        if abs(frames_float - round(frames_float)) > 1e-9:
            _fail(f"{sid}: duration must resolve to a whole frame at {fps}fps")
        frames = round(frames_float)
        total_frames += frames
        if not isinstance(scene["setting"], str) or not scene["setting"].strip():
            _fail(f"{sid}: setting is required")
        if type(scene["subject_motion"]) is not bool or type(scene["layered_elements"]) is not bool:
            _fail(f"{sid}: subject_motion and layered_elements must be booleans")
        if scene["camera_move"] not in {"static", "pan", "zoom", "push_in", "pull_out", "tilt", "parallax"}:
            _fail(f"{sid}: unsupported camera_move")
        text = scene["text"]
        if not isinstance(text, dict) or set(text) != {"copy", "language", "animated"}:
            _fail(f"{sid}: text must contain copy, language, animated")
        if not isinstance(text["copy"], list) or type(text["animated"]) is not bool:
            _fail(f"{sid}: invalid text cue")
        if text["language"] not in {"hi-IN", "en-IN", "none"}:
            _fail(f"{sid}: unsupported text language")
        audio = scene["audio"]
        if not isinstance(audio, list) or any(not isinstance(x, str) or not x.strip() for x in audio):
            _fail(f"{sid}: audio must be an array of non-empty cue strings")
        if scene["transition"] not in {"cut", "fade", "crossfade", "wipe"}:
            _fail(f"{sid}: unsupported transition")
        if scene["review_state"] not in {"draft", "pending_review", "approved"}:
            _fail(f"{sid}: invalid review_state")
        assets = scene["assets"]
        if not isinstance(assets, list) or not assets:
            _fail(f"{sid}: at least one source asset is required")
        for asset in assets:
            if not isinstance(asset, dict) or set(asset) != ASSET_KEYS:
                _fail(f"{sid}: asset keys must be exactly {sorted(ASSET_KEYS)}")
            if not isinstance(asset["asset_id"], str) or not asset["asset_id"]:
                _fail(f"{sid}: asset_id is required")
            if asset["kind"] not in {"still", "layer", "video", "audio"}:
                _fail(f"{sid}: invalid asset kind")
            if type(asset["width"]) is not int or type(asset["height"]) is not int or min(asset["width"], asset["height"]) < 1:
                _fail(f"{sid}: asset dimensions must be positive integers")
            if not isinstance(asset["sha256"], str) or not SHA_RE.fullmatch(asset["sha256"]):
                _fail(f"{sid}: asset sha256 must be 64 lowercase hex characters")
        mode = classify_scene(scene)
        output.append({
            "scene_id": sid, "order": order, "mode": mode,
            "duration_frames": frames,
            "cache_key": scene_cache_key(scene, {"fps": fps, "proxy": proxy, "mode": mode})
        })

    if sorted(seen_orders) != list(range(1, len(scenes) + 1)):
        _fail("scene order must be contiguous starting at 1")
    if total_frames != 1440:
        _fail(f"first-minute proxy must total 1440 frames; got {total_frames}")
    if not any(s["text"]["language"] == "hi-IN" and s["text"]["copy"] for s in scenes):
        _fail("first-minute proxy must include at least one Hindi text cue")
    if not any(s["audio"] for s in scenes):
        _fail("first-minute proxy must include at least one audio cue")
    if len(scenes) < 2 or not any(s["transition"] != "cut" for s in scenes[1:]):
        _fail("first-minute proxy must include at least one non-cut transition")

    return {
        "valid": True,
        "film_id": film["film_id"],
        "fps": fps,
        "proxy": proxy,
        "duration_frames": total_frames,
        "duration_seconds": total_frames / fps,
        "scene_count": len(output),
        "mode_counts": {mode: sum(1 for x in output if x["mode"] == mode) for mode in sorted(MODES)},
        "scenes": output
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("film_json", type=Path)
    args = parser.parse_args()
    try:
        film = json.loads(args.film_json.read_text(encoding="utf-8"))
        print(json.dumps(validate_film(film), ensure_ascii=False, indent=2))
        return 0
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(json.dumps({"valid": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
