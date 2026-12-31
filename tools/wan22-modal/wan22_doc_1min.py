"""1-minute (12x5s) Wan 2.2 T2V-A14B + LightX2V 4-step LoRA cinematic documentary batch on Modal H100.

Reuses the already-cached `wan22-models` Volume (zero re-download).
Generates 12 single-subject vertical 352x640 clips (16 is the required divisor for Wan 2.2),
stitches them, and masters a 1080x1920 @ 30fps H.264 MP4 with gentle Lanczos upscaling.

Run:
  modal run --detach tools/wan22-modal/wan22_doc_1min.py
"""

from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path

import modal

APP_NAME = "wan22-doc-1min-360p"
MODEL_VOLUME_NAME = "wan22-models"
OUTPUT_VOLUME_NAME = "wan22-outputs"

LORA_HIGH_FILE = "Wan2.2-T2V-A14B-4steps-lora-250928/high_noise_model.safetensors"
LORA_LOW_FILE = "Wan2.2-T2V-A14B-4steps-lora-250928/low_noise_model.safetensors"
H100_COST_PER_SEC = 0.001192

MASTER_SUFFIX = (
    " Premium photorealistic cinematic documentary shot, vertical 9:16 composition, "
    "strong single main subject, clean silhouette, large clearly defined details, "
    "professional volumetric lighting with subtle rim light and deep controlled shadows, "
    "physically realistic slow smooth camera movement, natural organic motion, stable geometry, "
    "theatrical documentary color grading with deep blacks, controlled highlights, natural greens, "
    "and warm golden accents. No blur, no flicker, no distortion, no CGI look, no text, no subtitles, no logos."
)

SCENES = [
    "Macro vertical shot of a single lush green plant leaf in a dark misty greenhouse, soft golden sunrise rim light revealing crisp leaf veins, very slow push-in.",
    "Macro vertical shot of a single crystal-clear water droplet slowly sliding down the tip of a dark green leaf against a softly blurred dark background, warm backlight.",
    "Close-up vertical shot of dark fertile soil splitting slowly as a single tiny glowing green sprout emerges upward, soft volumetric morning mist, gentle tilt up.",
    "Medium vertical shot of a focused Indian scientist in a clean dark lab gently inspecting a small potted green seedling under warm overhead spotlight, calm deliberate motion.",
    "Macro vertical shot of a precision stainless-steel laboratory needle slowly lowering toward a single glistening drop of clear liquid on a glass slide, dramatic side lighting.",
    "Close-up vertical shot of a vintage brass analog scientific gauge needle gently swinging upward on a dark instrument panel, soft amber glow, subtle dolly in.",
    "Macro vertical shot of glowing golden pollen particles drifting softly above a single opening botanical flower against a deep dark background, shallow depth of field.",
    "Close-up vertical shot of delicate white plant roots slowly spreading inside clear water in a tall glass beaker, crisp studio backlighting, serene scientific mood.",
    "Medium vertical shot of a sleek modern laboratory microscope silhouetted against warm golden rim light in a dark research studio, slow smooth arc camera movement.",
    "Macro vertical shot of fine sunlight rays piercing through thick dark emerald forest canopy, single fern frond gently swaying in soft breeze, rich documentary contrast.",
    "Close-up vertical shot of a glass test tube containing deep natural emerald liquid catching warm golden highlights, slow gentle bubble rising inside, dark background.",
    "Wide vertical cinematic closing shot of a thriving young green sapling standing illuminated by a single warm shaft of golden sunlight in a quiet dark atrium, slow pull-back.",
]

PROMPTS = [s + MASTER_SUFFIX for s in SCENES]

gpu_image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("ffmpeg")
    .pip_install(
        "torch>=2.5.1",
        "diffusers>=0.35.0",
        "transformers>=4.49.0",
        "accelerate>=1.4.0",
        "peft>=0.14.0",
        "safetensors",
        "sentencepiece",
        "ftfy",
        "imageio",
        "imageio-ffmpeg",
        "numpy",
    )
    .env({"TOKENIZERS_PARALLELISM": "false"})
)

app = modal.App(APP_NAME)
models_vol = modal.Volume.from_name(MODEL_VOLUME_NAME, create_if_missing=False)
outputs_vol = modal.Volume.from_name(OUTPUT_VOLUME_NAME, create_if_missing=True)


@app.function(
    image=gpu_image,
    gpu="H100",
    volumes={"/models": models_vol, "/outputs": outputs_vol},
    memory=65536,
    timeout=1800,
)
def render_1min_doc(
    prompts: list[str],
    width: int = 352,
    height: int = 640,
    num_frames: int = 81,
    fps_native: int = 16,
    steps: int = 4,
    guidance_scale: float = 1.0,
    flow_shift: float = 3.0,
    seed_base: int = 100,
    run_id: str = "doc_1min_360p_to_1080p",
) -> dict:
    import torch
    from diffusers import AutoencoderKLWan, WanPipeline
    from diffusers.schedulers.scheduling_unipc_multistep import UniPCMultistepScheduler
    from diffusers.utils import export_to_video

    wall_start = time.time()
    out_dir = Path(f"/outputs/{run_id}")
    out_dir.mkdir(parents=True, exist_ok=True)

    base_dir = "/models/Wan2.2-T2V-A14B-Diffusers"
    high_p = Path(f"/models/Wan2.2-Lightning/{LORA_HIGH_FILE}")
    low_p = Path(f"/models/Wan2.2-Lightning/{LORA_LOW_FILE}")

    t_load0 = time.time()
    vae = AutoencoderKLWan.from_pretrained(base_dir, subfolder="vae", torch_dtype=torch.float32)
    pipe = WanPipeline.from_pretrained(base_dir, vae=vae, torch_dtype=torch.bfloat16)
    pipe.scheduler = UniPCMultistepScheduler.from_config(pipe.scheduler.config, flow_shift=flow_shift)

    pipe.load_lora_weights(str(high_p.parent), weight_name=high_p.name, adapter_name="high", load_into_transformer_2=False)
    pipe.load_lora_weights(str(low_p.parent), weight_name=low_p.name, adapter_name="low", load_into_transformer_2=True)
    pipe.set_adapters(["high", "low"], adapter_weights=[1.0, 1.0])

    # Encode all 12 prompts up front, then offload text_encoder to free ~11.4 GB VRAM
    t_enc0 = time.time()
    pipe.text_encoder.to("cuda")
    embeds = []
    for p in prompts:
        pe, _ = pipe.encode_prompt(
            prompt=p,
            do_classifier_free_guidance=False,
            num_videos_per_prompt=1,
            max_sequence_length=512,
            device=torch.device("cuda"),
            dtype=torch.bfloat16,
        )
        embeds.append(pe.detach())
    pipe.text_encoder.to("cpu")
    torch.cuda.empty_cache()
    encode_sec = time.time() - t_enc0

    pipe.transformer.to("cuda")
    if getattr(pipe, "transformer_2", None) is not None:
        pipe.transformer_2.to("cuda")
    pipe.vae.to("cuda")
    load_sec = time.time() - t_load0

    clip_paths = []
    clip_stats = []
    for i, pe in enumerate(embeds):
        t0 = time.time()
        gen = torch.Generator(device="cuda").manual_seed(seed_base + i)
        frames = pipe(
            prompt_embeds=pe,
            height=height,
            width=width,
            num_frames=num_frames,
            num_inference_steps=steps,
            guidance_scale=guidance_scale,
            generator=gen,
        ).frames[0]
        cp = out_dir / f"clip_{i+1:02d}.mp4"
        export_to_video(frames, str(cp), fps=fps_native)
        dt = time.time() - t0
        clip_paths.append(str(cp))
        clip_stats.append({
            "clip": i + 1,
            "file": cp.name,
            "seconds": round(dt, 2),
            "cost_usd": round(dt * H100_COST_PER_SEC, 4),
            "size_mb": round(cp.stat().st_size / (1024 * 1024), 2),
        })
        print(f"[doc] Clip {i+1}/12 done in {dt:.1f}s (~${dt*H100_COST_PER_SEC:.4f})", flush=True)

    # Concatenate raw 352x640 clips
    concat_txt = out_dir / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p}'" for p in clip_paths) + "\n")
    raw_mp4 = out_dir / "wan22_doc_raw_352x640.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", str(raw_mp4),
        ],
        check=True,
    )

    # Master upscale to 1080x1920 @ 30fps (gentle unsharp, no ringing/oversharpening)
    master_mp4 = out_dir / "wan22_doc_master_1080x1920_30fps.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", str(raw_mp4),
            "-vf", "fps=30,scale=1080:1920:flags=lanczos,unsharp=3:3:0.35:3:3:0.0",
            "-c:v", "libx264", "-preset", "slow", "-crf", "18",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            str(master_mp4),
        ],
        check=True,
    )

    total_sec = time.time() - wall_start
    total_usd = total_sec * H100_COST_PER_SEC
    summary = {
        "run_id": run_id,
        "native_resolution": f"{width}x{height}",
        "master_resolution": "1080x1920",
        "native_fps": fps_native,
        "master_fps": 30,
        "num_clips": len(prompts),
        "steps": steps,
        "load_and_encode_seconds": round(load_sec, 2),
        "encode_seconds": round(encode_sec, 2),
        "avg_render_seconds_per_clip": round(sum(c["seconds"] for c in clip_stats) / len(clip_stats), 2),
        "total_gpu_seconds": round(total_sec, 2),
        "total_gpu_cost_usd": round(total_usd, 4),
        "raw_file": raw_mp4.name,
        "raw_size_mb": round(raw_mp4.stat().st_size / (1024 * 1024), 2),
        "master_file": master_mp4.name,
        "master_size_mb": round(master_mp4.stat().st_size / (1024 * 1024), 2),
        "peak_vram_gb": round(torch.cuda.max_memory_allocated() / 1e9, 2),
        "clips": clip_stats,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    outputs_vol.commit()
    print(json.dumps(summary, indent=2), flush=True)
    return summary


@app.local_entrypoint()
def main(run_id: str = "doc_1min_360p_to_1080p"):
    res = render_1min_doc.remote(prompts=PROMPTS, run_id=run_id)
    print("=== COMPLETE ===")
    print(json.dumps(res, indent=2))
