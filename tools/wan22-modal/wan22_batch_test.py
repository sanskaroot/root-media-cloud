"""Wan 2.2 T2V-A14B + LightX2V 4-step Lightning LoRA batch test on Modal H100.

Workflow:
  1. `download_models` runs on CPU only (cheap) and caches weights on a Modal Volume.
  2. `generate_batch` runs on H100, encodes prompts up front, frees text_encoder from VRAM,
     renders 3 vertical 352x640 (5.06s, 81 frames @ 16fps) historical/mythological clips,
     stitches them into one 15s MP4 with ffmpeg, and returns exact timings & cost.

Run:
  modal run tools/wan22-modal/wan22_batch_test.py
"""

from __future__ import annotations

import json
import os
import subprocess
import time
from pathlib import Path

import modal

APP_NAME = "wan22-lightning-batch-test"
MODEL_VOLUME_NAME = "wan22-models"
OUTPUT_VOLUME_NAME = "wan22-outputs"

BASE_REPO = "Wan-AI/Wan2.2-T2V-A14B-Diffusers"
LORA_REPO = "lightx2v/Wan2.2-Lightning"
LORA_HIGH_FILE = "Wan2.2-T2V-A14B-4steps-lora-250928/high_noise_model.safetensors"
LORA_LOW_FILE = "Wan2.2-T2V-A14B-4steps-lora-250928/low_noise_model.safetensors"

H100_COST_PER_SEC = 0.001192  # Official Modal H100 SXM5 rate (USD/sec)

DEFAULT_PROMPTS = [
    (
        "Cinematic epic vertical wide shot of an ancient Indian royal kingdom at golden sunrise, "
        "grand sandstone palace spires and fluttering saffron banners rising through soft morning mist, "
        "slow majestic crane camera push forward, warm volumetric sunbeams, ultra-detailed mythological cinema."
    ),
    (
        "Dramatic vertical medium shot of a noble ancient Indian warrior in ornate bronze and gold armor "
        "standing on a rocky cliff overlooking a vast torch-lit battlefield at dusk, crimson cape flowing in the wind, "
        "slow dolly-in camera movement, glowing embers drifting in the air, epic cinematic lighting."
    ),
    (
        "Mystical vertical cinematic shot of an ancient Himalayan temple sanctuary glowing with hundreds of brass oil lamps "
        "at twilight, swirling incense smoke and falling snow drifting slowly past carved stone pillars, "
        "gentle upward tilt camera motion, rich gold and deep indigo color palette, serene legendary atmosphere."
    ),
]

download_image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("huggingface_hub>=0.30.0", "hf-xet")
    .env({"HF_XET_HIGH_PERFORMANCE": "1"})
)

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
models_vol = modal.Volume.from_name(MODEL_VOLUME_NAME, create_if_missing=True)
outputs_vol = modal.Volume.from_name(OUTPUT_VOLUME_NAME, create_if_missing=True)


@app.function(
    image=download_image,
    volumes={"/models": models_vol},
    cpu=4,
    memory=8192,
    timeout=3600,
)
def download_models() -> dict:
    """Download Wan2.2-T2V-A14B-Diffusers + LightX2V 4-step LoRAs on CPU only."""
    from huggingface_hub import hf_hub_download, snapshot_download

    t0 = time.time()
    base_dir = Path("/models/Wan2.2-T2V-A14B-Diffusers")
    lora_dir = Path("/models/Wan2.2-Lightning")
    base_dir.mkdir(parents=True, exist_ok=True)
    lora_dir.mkdir(parents=True, exist_ok=True)

    print(f"[download] Ensuring {BASE_REPO} in {base_dir} ...", flush=True)
    snapshot_download(
        repo_id=BASE_REPO,
        local_dir=str(base_dir),
        ignore_patterns=["assets/*", "*.mp4", "*.png", "*.jpg"],
    )
    models_vol.commit()

    print(f"[download] Ensuring LoRAs from {LORA_REPO} ...", flush=True)
    high_path = hf_hub_download(
        repo_id=LORA_REPO,
        filename=LORA_HIGH_FILE,
        local_dir=str(lora_dir),
    )
    low_path = hf_hub_download(
        repo_id=LORA_REPO,
        filename=LORA_LOW_FILE,
        local_dir=str(lora_dir),
    )

    models_vol.commit()
    elapsed = time.time() - t0
    print(f"[download] Complete in {elapsed:.1f}s", flush=True)
    return {
        "base_dir": str(base_dir),
        "high_lora": high_path,
        "low_lora": low_path,
        "download_seconds": round(elapsed, 2),
    }


@app.function(
    image=gpu_image,
    gpu="H100",
    volumes={"/models": models_vol, "/outputs": outputs_vol},
    memory=65536,
    timeout=1800,
)
def generate_batch(
    prompts: list[str],
    width: int = 352,
    height: int = 640,
    num_frames: int = 81,
    fps: int = 16,
    num_inference_steps: int = 4,
    guidance_scale: float = 1.0,
    flow_shift: float = 3.0,
    seed_base: int = 42,
    run_id: str = "test_run",
) -> dict:
    """Generate a batch of clips on a single warm H100 and stitch them with ffmpeg."""
    import torch
    from diffusers import AutoencoderKLWan, WanPipeline
    from diffusers.schedulers.scheduling_unipc_multistep import UniPCMultistepScheduler
    from diffusers.utils import export_to_video

    wall_start = time.time()
    out_dir = Path(f"/outputs/{run_id}")
    out_dir.mkdir(parents=True, exist_ok=True)

    base_dir = "/models/Wan2.2-T2V-A14B-Diffusers"
    high_lora = f"/models/Wan2.2-Lightning/{LORA_HIGH_FILE}"
    low_lora = f"/models/Wan2.2-Lightning/{LORA_LOW_FILE}"

    print(f"[gpu] Loading pipeline from {base_dir} ...", flush=True)
    t_load0 = time.time()
    vae = AutoencoderKLWan.from_pretrained(
        base_dir,
        subfolder="vae",
        torch_dtype=torch.float32,
    )
    pipe = WanPipeline.from_pretrained(
        base_dir,
        vae=vae,
        torch_dtype=torch.bfloat16,
    )
    pipe.scheduler = UniPCMultistepScheduler.from_config(
        pipe.scheduler.config,
        flow_shift=flow_shift,
    )

    high_p = Path(high_lora)
    low_p = Path(low_lora)
    pipe.load_lora_weights(
        str(high_p.parent),
        weight_name=high_p.name,
        adapter_name="high",
        load_into_transformer_2=False,
    )
    pipe.load_lora_weights(
        str(low_p.parent),
        weight_name=low_p.name,
        adapter_name="low",
        load_into_transformer_2=True,
    )
    pipe.set_adapters(["high", "low"], adapter_weights=[1.0, 1.0])
    lora_loaded = True
    print("[gpu] Loaded LightX2V 4-step high+low LoRAs.", flush=True)

    # Encode all prompts on GPU first, then move text_encoder to CPU to save ~11.4 GB VRAM
    print(f"[gpu] Encoding {len(prompts)} prompts ...", flush=True)
    t_enc0 = time.time()
    pipe.text_encoder.to("cuda")
    prompt_embeds_list = []
    for p in prompts:
        pe, _ = pipe.encode_prompt(
            prompt=p,
            do_classifier_free_guidance=False,
            num_videos_per_prompt=1,
            max_sequence_length=512,
            device=torch.device("cuda"),
            dtype=torch.bfloat16,
        )
        prompt_embeds_list.append(pe.detach())
    pipe.text_encoder.to("cpu")
    torch.cuda.empty_cache()
    encode_seconds = time.time() - t_enc0
    print(f"[gpu] Prompts encoded in {encode_seconds:.1f}s. Moving denoisers to CUDA ...", flush=True)

    pipe.transformer.to("cuda")
    if getattr(pipe, "transformer_2", None) is not None:
        pipe.transformer_2.to("cuda")
    pipe.vae.to("cuda")
    if hasattr(pipe, "enable_vae_tiling"):
        pipe.enable_vae_tiling()
    elif hasattr(pipe.vae, "enable_tiling"):
        pipe.vae.enable_tiling()

    load_seconds = time.time() - t_load0
    print(
        f"[gpu] Ready in {load_seconds:.1f}s | VRAM alloc={torch.cuda.memory_allocated()/1e9:.1f}GB "
        f"reserved={torch.cuda.memory_reserved()/1e9:.1f}GB",
        flush=True,
    )

    clip_stats = []
    clip_paths = []
    for i, pe in enumerate(prompt_embeds_list):
        t_clip0 = time.time()
        gen = torch.Generator(device="cuda").manual_seed(seed_base + i)
        print(f"[gpu] Generating clip {i+1}/{len(prompts)} ({width}x{height}, {num_frames}f, {num_inference_steps} steps) ...", flush=True)
        output = pipe(
            prompt_embeds=pe,
            height=height,
            width=width,
            num_frames=num_frames,
            num_inference_steps=num_inference_steps,
            guidance_scale=guidance_scale,
            generator=gen,
        ).frames[0]

        clip_path = out_dir / f"clip_{i+1:02d}.mp4"
        export_to_video(output, str(clip_path), fps=fps)
        dt = time.time() - t_clip0
        size_mb = clip_path.stat().st_size / (1024 * 1024)
        clip_paths.append(str(clip_path))
        clip_stats.append({
            "clip": i + 1,
            "path": clip_path.name,
            "seconds": round(dt, 2),
            "cost_usd": round(dt * H100_COST_PER_SEC, 4),
            "size_mb": round(size_mb, 2),
        })
        print(
            f"[gpu] Clip {i+1} done in {dt:.1f}s (~${dt * H100_COST_PER_SEC:.4f}) | {size_mb:.2f} MB",
            flush=True,
        )

    # Stitch clips into one MP4 using ffmpeg
    concat_list = out_dir / "concat.txt"
    concat_list.write_text("\n".join(f"file '{p}'" for p in clip_paths) + "\n")
    stitched_path = out_dir / f"wan22_short_{run_id}.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "concat", "-safe", "0",
            "-i", str(concat_list),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
            str(stitched_path),
        ],
        check=True,
    )

    total_seconds = time.time() - wall_start
    total_cost_usd = total_seconds * H100_COST_PER_SEC
    avg_render_sec = sum(c["seconds"] for c in clip_stats) / len(clip_stats)

    summary = {
        "run_id": run_id,
        "resolution": f"{width}x{height}",
        "num_frames_per_clip": num_frames,
        "fps": fps,
        "duration_per_clip_sec": round((num_frames - 1) / fps, 2),
        "num_clips": len(prompts),
        "num_inference_steps": num_inference_steps,
        "guidance_scale": guidance_scale,
        "flow_shift": flow_shift,
        "lora_loaded": lora_loaded,
        "load_and_encode_seconds": round(load_seconds, 2),
        "encode_seconds": round(encode_seconds, 2),
        "avg_render_seconds_per_clip": round(avg_render_sec, 2),
        "total_gpu_seconds": round(total_seconds, 2),
        "total_gpu_cost_usd": round(total_cost_usd, 4),
        "stitched_file": stitched_path.name,
        "stitched_size_mb": round(stitched_path.stat().st_size / (1024 * 1024), 2),
        "clips": clip_stats,
        "peak_vram_gb": round(torch.cuda.max_memory_allocated() / 1e9, 2),
        "projected_1min_12clips_usd": round((load_seconds + 12 * avg_render_sec) * H100_COST_PER_SEC, 4),
        "projected_videos_per_30usd_warm": int((30.0 / H100_COST_PER_SEC) // avg_render_sec),
    }

    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2))
    outputs_vol.commit()

    # Return bytes directly so entrypoint can save them locally too
    file_bytes = {stitched_path.name: stitched_path.read_bytes()}
    for p in clip_paths:
        pp = Path(p)
        file_bytes[pp.name] = pp.read_bytes()

    return {"summary": summary, "files": file_bytes}


@app.local_entrypoint()
def main(
    skip_download: bool = False,
    width: int = 352,
    height: int = 640,
    steps: int = 4,
    num_frames: int = 81,
    run_id: str = "mini_3clips_360p",
):
    if not skip_download:
        print("=== Step 1: Downloading models on CPU into Modal Volume ===")
        dl_info = download_models.remote()
        print(json.dumps(dl_info, indent=2))

    print(f"=== Step 2: Running H100 batch ({len(DEFAULT_PROMPTS)} clips, {width}x{height}, {steps} steps) ===")
    res = generate_batch.remote(
        prompts=DEFAULT_PROMPTS,
        width=width,
        height=height,
        num_frames=num_frames,
        num_inference_steps=steps,
        run_id=run_id,
    )

    local_out = Path(__file__).parent / "outputs" / run_id
    local_out.mkdir(parents=True, exist_ok=True)
    for name, data in res["files"].items():
        (local_out / name).write_bytes(data)

    (local_out / "summary.json").write_text(json.dumps(res["summary"], indent=2))
    print("=== DONE ===")
    print(json.dumps(res["summary"], indent=2))
    print(f"Saved outputs to: {local_out}")
