#!/usr/bin/env python3
"""CPU Diffusers pilot: create individual transparent word-art PNGs from the canonical inventory."""
from __future__ import annotations
import argparse, json, os, sys
from pathlib import Path
import torch
from PIL import Image, ImageDraw, ImageFont
from diffusers import AutoPipelineForText2Image
from rembg import remove, new_session

MODEL_ID = "Lykon/dreamshaper-8"
SCENES = {
    "S01": "Howrah Bridge spanning the Hooghly River in Kolkata, monumental steel cantilever truss, river reflections, humid Bengal dawn, historically grounded architecture",
    "S02": "macro engineering view of a monumental cantilever bridge deck and steel hanger assemblies, precise structural details",
    "S03": "extreme macro of a protective steel hood covering a bridge hanger-base joint, water beads on weathered metal",
    "S04": "documentary close-up of a protective steel cover with restrained surface corrosion, no people, no spitting",
    "S05": "precision metallurgical cross-section of a weathered steel protective cover, industrial measurement setting",
    "S06": "washable fibreglass protective cover fitted around a bridge hanger base, clean engineering maintenance scene",
    "S07": "accurate structural close-up of a bridge protective hood, sober documentary engineering visualization",
    "S08": "public-health documentary still life of tobacco and areca nut beside a stained public surface, non-graphic",
    "S09": "non-graphic clinical oral-health educational anatomical illustration, dignified medical visualization",
    "S10": "supportive tobacco cessation counselling in a calm Indian clinic, compassionate doctor and adult patient",
    "S11": "Howrah Bridge as shared civic heritage above the Hooghly River, hopeful cinematic sunrise",
}
STYLE = "museum-grade photorealistic fine-art documentary painting, premium editorial art direction, physically accurate materials, cinematic natural light, rich but restrained color grading, volumetric atmosphere, exquisite detail, strong subject separation, no text, no letters, no typography, no watermark"
NEGATIVE = "low quality, blurry, malformed structure, distorted bridge, duplicate objects, oversaturated, cartoon, anime, text, letters, logo, watermark, frame, border"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inventory", default="videos/howrah-bridge-gutkha-3d/word-png-inventory.json")
    ap.add_argument("--limit", type=int, default=3)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--output-root", default=".")
    args = ap.parse_args()
    data = json.loads(Path(args.inventory).read_text(encoding="utf-8"))
    entries = data["entries"][args.start:args.start + args.limit]
    if len(entries) != args.limit:
        raise SystemExit(f"Inventory range invalid: requested {args.limit}, found {len(entries)}")
    if data["canvas"] != {"width": 720, "height": 1280, "orientation": "portrait", "background": "transparent"}:
        raise SystemExit("Unexpected inventory canvas; refusing to render")
    torch.set_num_threads(max(1, min(4, os.cpu_count() or 2)))
    pipe = AutoPipelineForText2Image.from_pretrained(
        MODEL_ID, torch_dtype=torch.float32, variant="fp16",
        use_safetensors=True, low_cpu_mem_usage=True
    )
    pipe = pipe.to("cpu")
    pipe.enable_attention_slicing("max")
    pipe.enable_vae_slicing()
    cutout_session = new_session("u2net")
    font_path = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf"
    latin_font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    if not Path(font_path).exists():
        font_path = latin_font_path
    out_root = Path(args.output_root)
    report = []
    for item in entries:
        asset_id, token, scene = item["asset_id"], item["text_exact"], item["scene_id"]
        seed = 20270101 + int(asset_id.rsplit("W", 1)[1])
        prompt = f"{SCENES[scene]}, {STYLE}. One clear central subject, portrait composition, visually meaningful to the Hindi narration."
        generator = torch.Generator(device="cpu").manual_seed(seed)
        with torch.inference_mode():
            source = pipe(
                prompt=prompt, negative_prompt=NEGATIVE, width=512, height=768,
                num_inference_steps=12, guidance_scale=6.5, generator=generator
            ).images[0].convert("RGB")
        cutout = remove(source, session=cutout_session).convert("RGBA").resize((720, 1280), Image.Resampling.LANCZOS)
        alpha = cutout.getchannel("A")
        amin, amax = alpha.getextrema()
        transparent = sum(1 for p in alpha.getdata() if p < 16)
        if amin >= 16 or amax < 240 or transparent < (720 * 1280 * 0.01):
            raise RuntimeError(f"{asset_id}: background removal did not produce usable transparency (alpha={amin,amax}, transparent={transparent})")
        overlay = Image.new("RGBA", (720, 1280), (0, 0, 0, 0))
        draw = ImageDraw.Draw(overlay)
        font_size = 112
        font = ImageFont.truetype(font_path, font_size)
        max_width = 650
        while draw.textbbox((0, 0), token, font=font, stroke_width=3)[2] > max_width and font_size > 42:
            font_size -= 4
            font = ImageFont.truetype(font_path, font_size)
        bbox = draw.textbbox((0, 0), token, font=font, stroke_width=3)
        x = (720 - (bbox[2] - bbox[0])) // 2 - bbox[0]
        y = 1030 - (bbox[3] - bbox[1]) // 2 - bbox[1]
        draw.text((x + 3, y + 6), token, font=font, fill=(0, 0, 0, 210), stroke_width=7, stroke_fill=(0, 0, 0, 190))
        draw.text((x, y), token, font=font, fill=(255, 246, 218, 255), stroke_width=3, stroke_fill=(92, 55, 20, 255))
        final = Image.alpha_composite(cutout, overlay)
        target = out_root / item["png_path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        final.save(target, format="PNG", optimize=True)
        with Image.open(target) as check:
            check.load()
            if check.format != "PNG" or check.size != (720, 1280) or check.mode != "RGBA":
                raise RuntimeError(f"{asset_id}: final PNG validation failed")
            amin2, amax2 = check.getchannel("A").getextrema()
            if amin2 >= 16 or amax2 < 240:
                raise RuntimeError(f"{asset_id}: final alpha validation failed: {amin2,amax2}")
        report.append({"asset_id": asset_id, "text": token, "path": str(target), "bytes": target.stat().st_size, "alpha_extrema": [amin2, amax2]})
        print("PILOT_PNG_PASS " + json.dumps(report[-1], ensure_ascii=False), flush=True)
        del source, cutout, overlay, final
    print("PILOT_SUMMARY " + json.dumps({"generated": len(report), "model": MODEL_ID, "results": report}, ensure_ascii=False), flush=True)

if __name__ == "__main__":
    main()
