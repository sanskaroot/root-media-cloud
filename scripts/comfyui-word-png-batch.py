#!/usr/bin/env python3
"""Generate word-occurrence PNGs through an already-running local ComfyUI API.

Requires an API-format workflow exported from the user's ComfyUI fork.
No provider keys are handled here. The workflow/model selection remains user-owned.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import uuid
from pathlib import Path
from typing import Any

import requests
from PIL import Image

SCENE_GUIDANCE = {
    "S01": "photorealistic cinematic Kolkata riverfront at blue hour, Howrah Bridge steel truss, humid dawn haze",
    "S02": "macro engineering visualization of a monumental cantilever bridge and steel hanger assemblies",
    "S03": "extreme macro of a protective steel hood covering a structural hanger-base joint, water beading away",
    "S04": "historical engineering reenactment, paan and gutkha stained protective steel surface with restrained corrosion detail, no person spitting",
    "S05": "precision metallurgical cross-section of a weathered steel protective cover, industrial measurement environment",
    "S06": "washable fibreglass protective cover fitted to a bridge hanger base, clean maintenance engineering scene",
    "S07": "accurate structural close-up of bridge protective hood, sober documentary engineering visualization",
    "S08": "public-health documentary visual metaphor about tobacco and areca nut harm, non-graphic, dignified",
    "S09": "clinical oral-health education visualization, non-graphic anatomical concept, neutral medical lighting",
    "S10": "supportive tobacco cessation counselling environment, calm Indian clinic, no readable signage",
    "S11": "Howrah Bridge as shared civic heritage above the Hooghly, hopeful cinematic dawn atmosphere",
}

def slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9_-]+", "-", value).strip("-") or "word"

def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

def set_node_text(workflow: dict, node_id: str, text: str) -> None:
    if node_id not in workflow:
        raise KeyError(f"Prompt node id {node_id!r} not found in workflow")
    inputs = workflow[node_id].get("inputs", {})
    # Support common CLIPTextEncode and primitive text nodes.
    if "text" not in inputs:
        raise KeyError(f"Node {node_id!r} has no 'text' input; export an API workflow and choose its positive prompt node")
    inputs["text"] = text

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--manifest", default="videos/howrah-bridge-gutkha-3d/word-png-inventory.json")
    ap.add_argument("--workflow", required=True, help="ComfyUI API-format workflow JSON")
    ap.add_argument("--prompt-node", required=True, help="Node ID of the positive text prompt input")
    ap.add_argument("--output-node", required=True, help="Node ID of the final SaveImage output")
    ap.add_argument("--base-url", default=os.environ.get("COMFYUI_URL", "http://127.0.0.1:8188"))
    ap.add_argument("--out-root", default=".")
    ap.add_argument("--limit", type=int, default=3, help="Pilot defaults to 3; use 245 only after visual QC")
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("--width", type=int, default=720, help="Required output width; default 720")
    ap.add_argument("--height", type=int, default=1280, help="Required output height; default 1280")
    ap.add_argument("--require-alpha", action="store_true", help="Reject outputs without a real alpha channel")
    ap.add_argument("--allow-opaque", action="store_true", help="Explicitly permit opaque PNGs (not the target deliverable)")
    args = ap.parse_args()

    if args.require_alpha and args.allow_opaque:
        ap.error("Choose either --require-alpha or --allow-opaque, not both")
    if not args.require_alpha and not args.allow_opaque:
        ap.error("Choose --require-alpha for target transparent PNGs, or --allow-opaque for a clearly marked visual pilot")

    base = args.base_url.rstrip("/")
    session = requests.Session()
    ping = session.get(base + "/system_stats", timeout=15)
    ping.raise_for_status()

    manifest_path = Path(args.manifest)
    manifest = load_json(manifest_path)
    entries = manifest.get("entries", [])
    if not entries:
        raise RuntimeError("Manifest has no entries")
    entries = entries[: max(1, args.limit)]

    template = load_json(Path(args.workflow))
    out_root = Path(args.out_root)
    completed = []
    for entry in entries:
        asset_id = entry["asset_id"]
        token = entry["text_exact"]
        scene = entry["scene_id"]
        guidance = SCENE_GUIDANCE.get(scene, "cinematic photorealistic documentary visual")
        positive = (
            f"{guidance}. Create a premium, realistic, painterly cinematic visual asset "
            f"that visually supports the spoken Hindi/English word {token!r} in this scene. "
            "Single clear focal subject, rich physical materials, controlled cinematic lighting, "
            "high detail, portrait 9:16 composition, clean negative space for later Blender typography. "
            "Do not render letters, captions, logos, watermarks, or UI text."
        )
        workflow = json.loads(json.dumps(template))
        set_node_text(workflow, args.prompt_node, positive)
        client_id = str(uuid.uuid4())
        queued = session.post(base + "/prompt", json={"prompt": workflow, "client_id": client_id}, timeout=30)
        queued.raise_for_status()
        prompt_id = queued.json().get("prompt_id")
        if not prompt_id:
            raise RuntimeError(f"ComfyUI did not return prompt_id for {asset_id}: {queued.text[:500]}")

        deadline = time.time() + args.timeout
        history = None
        while time.time() < deadline:
            h = session.get(base + f"/history/{prompt_id}", timeout=30)
            h.raise_for_status()
            data = h.json()
            if prompt_id in data:
                history = data[prompt_id]
                break
            time.sleep(2)
        if history is None:
            raise TimeoutError(f"Timed out waiting for {asset_id} ({prompt_id})")

        outputs = history.get("outputs", {})
        node_output = outputs.get(str(args.output_node))
        if not node_output or not node_output.get("images"):
            raise RuntimeError(f"Output node {args.output_node} returned no images for {asset_id}")
        image_meta = node_output["images"][0]
        image_response = session.get(base + "/view", params={
            "filename": image_meta["filename"],
            "subfolder": image_meta.get("subfolder", ""),
            "type": image_meta.get("type", "output"),
        }, timeout=120)
        image_response.raise_for_status()

        dest = out_root / "assets" / "comfyui" / "gutkha" / "words" / f"{asset_id}.png"
        dest.parent.mkdir(parents=True, exist_ok=True)
        temp = dest.with_suffix(".tmp")
        temp.write_bytes(image_response.content)
        with Image.open(temp) as im:
            im.load()
            if im.format != "PNG":
                raise RuntimeError(f"{asset_id}: ComfyUI returned {im.format}, not PNG")
            if im.size != (args.width, args.height):
                raise RuntimeError(f"{asset_id}: expected {args.width}x{args.height}, got {im.size}; fix workflow output size")
            has_alpha = "A" in im.getbands()
            if args.require_alpha and not has_alpha:
                raise RuntimeError(f"{asset_id}: output has no alpha channel; use an alpha-capable workflow")
            if args.require_alpha and has_alpha and im.getchannel("A").getextrema() == (255, 255):
                raise RuntimeError(f"{asset_id}: alpha channel is fully opaque; transparent pixels are required")
            if not has_alpha and not args.allow_opaque:
                raise RuntimeError(f"{asset_id}: opaque output rejected")
        temp.replace(dest)
        completed.append({"asset_id": asset_id, "path": str(dest).replace("\\", "/"), "prompt_id": prompt_id})
        print(f"PASS {asset_id} {dest}")

    report = out_root / "comfyui-word-png-pilot-report.json"
    report.write_text(json.dumps({
        "manifest": str(manifest_path).replace("\\", "/"),
        "base_url": base,
        "count": len(completed),
        "assets": completed,
        "alpha_required": args.require_alpha,
        "note": "Only files listed here were generated and verified by this run."
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"REPORT {report}")
    return 0

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr)
        raise SystemExit(1)
