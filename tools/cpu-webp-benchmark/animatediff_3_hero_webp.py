"""AnimateDiff-Lightning (4-step) + SD1.5 CPU 3-word Animated WebP + MP4 benchmark on GitHub Actions.

Uses public Hugging Face checkpoints (no API keys, ₹0 cost):
  - Base SD1.5: Lykon/dreamshaper-8
  - Motion adapter: ByteDance/AnimateDiff-Lightning (animatediff_lightning_4step_diffusers.safetensors)

Generates the same 3 hero words as the Blender & Wan 2.2 benchmarks:
  1. howrah_bridge
  2. protective_steel_hood
  3. tobacco_supari
"""

from __future__ import annotations

import json
import os
import subprocess
import time
from pathlib import Path

import torch
from diffusers import AnimateDiffPipeline, EulerDiscreteScheduler, MotionAdapter
from diffusers.utils import export_to_video
from huggingface_hub import hf_hub_download
from safetensors.torch import load_file

OUT_DIR = Path(os.environ.get("OUT_DIR", "benchmark-output/animatediff"))
WIDTH = int(os.environ.get("RENDER_W", "256"))
HEIGHT = int(os.environ.get("RENDER_H", "448"))
FRAMES = int(os.environ.get("RENDER_FRAMES", "16"))
FPS = int(os.environ.get("RENDER_FPS", "8"))
STEPS = int(os.environ.get("DIFF_STEPS", "4"))

BASE_MODEL = "Lykon/dreamshaper-8"
LIGHTNING_REPO = "ByteDance/AnimateDiff-Lightning"
LIGHTNING_CKPT = f"animatediff_lightning_{STEPS}step_diffusers.safetensors"

PROMPTS = [
    (
        "adiff_01_howrah_bridge",
        "हावड़ा ब्रिज",
        "Iconic massive riveted steel cantilever arch bridge rising above misty river at blue-hour dawn, cinematic photorealistic, warm golden lamps, slow push-in, no text",
    ),
    (
        "adiff_02_protective_steel_hood",
        "protective steel hoods",
        "Industrial macro shot of a curved bolted protective steel hood covering a bridge hanger joint, metallic rim light, dark moody background, subtle orbit, no text",
    ),
    (
        "adiff_03_tobacco_supari",
        "तंबाकू / सुपारी",
        "Neutral scientific macro of whole and halved dried areca nuts and dried shredded brown tobacco leaves on a dark matte slate pedestal, slow gentle rotation, no text, no logos",
    ),
]


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    t_all = time.time()

    t_load0 = time.time()
    print(f"[adiff] Downloading/loading {LIGHTNING_REPO}/{LIGHTNING_CKPT} + {BASE_MODEL} on CPU...", flush=True)
    adapter = MotionAdapter().to("cpu", torch.float32)
    adapter.load_state_dict(load_file(hf_hub_download(LIGHTNING_REPO, LIGHTNING_CKPT), device="cpu"))
    pipe = AnimateDiffPipeline.from_pretrained(BASE_MODEL, motion_adapter=adapter, torch_dtype=torch.float32)
    pipe.scheduler = EulerDiscreteScheduler.from_config(
        pipe.scheduler.config, timestep_spacing="trailing", beta_schedule="linear"
    )
    pipe.to("cpu")
    load_sec = time.time() - t_load0
    print(f"[adiff] Loaded in {load_sec:.1f}s", flush=True)

    items = []
    for idx, (slug, word, prompt) in enumerate(PROMPTS):
        t0 = time.time()
        print(f"[adiff] Generating {idx+1}/{len(PROMPTS)}: {slug} ({WIDTH}x{HEIGHT}, {FRAMES}f, {STEPS} steps)...", flush=True)
        gen = torch.Generator(device="cpu").manual_seed(42 + idx)
        out = pipe(
            prompt=prompt,
            negative_prompt="blurry, distorted, text, watermark, logo, cartoon",
            num_frames=FRAMES,
            width=WIDTH,
            height=HEIGHT,
            guidance_scale=1.0,
            num_inference_steps=STEPS,
            generator=gen,
        )
        frames = out.frames[0]
        mp4_path = OUT_DIR / f"{slug}.mp4"
        webp_path = OUT_DIR / f"{slug}.webp"
        export_to_video(frames, str(mp4_path), fps=FPS)
        t_gen = time.time() - t0

        subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(mp4_path),
                "-vcodec", "libwebp", "-filter:v", f"fps={FPS}",
                "-lossless", "0", "-compression_level", "4",
                "-q:v", "75", "-loop", "0", "-preset", "picture", "-an",
                str(webp_path),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        dt = time.time() - t0
        rec = {
            "slug": slug,
            "word": word,
            "gen_seconds": round(t_gen, 2),
            "total_seconds": round(dt, 2),
            "mp4_kb": round(mp4_path.stat().st_size / 1024, 1),
            "webp_kb": round(webp_path.stat().st_size / 1024, 1),
        }
        items.append(rec)
        print(f"[adiff] Done {slug} in {dt:.1f}s | mp4={rec['mp4_kb']}KB webp={rec['webp_kb']}KB", flush=True)

    summary = {
        "engine": "AnimateDiff-Lightning 4-step (SD1.5) CPU",
        "resolution": f"{WIDTH}x{HEIGHT}",
        "frames": FRAMES,
        "fps": FPS,
        "duration_sec": round(FRAMES / FPS, 2),
        "steps": STEPS,
        "cost_usd": 0.0,
        "load_seconds": round(load_sec, 2),
        "total_seconds": round(time.time() - t_all, 2),
        "avg_seconds_per_clip": round(sum(i["total_seconds"] for i in items) / len(items), 2),
        "items": items,
    }
    (OUT_DIR / "animatediff_benchmark.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps(summary, indent=2, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
