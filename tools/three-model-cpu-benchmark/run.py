#!/usr/bin/env python3
"""Controlled CPU-only comparison of SDXS DreamShaper, SD-Turbo+TAESD and Hyper-SDXL."""
from __future__ import annotations

import argparse
import gc
import hashlib
import json
import os
import resource
import sys
import time
import traceback
from pathlib import Path

import torch
from PIL import Image
from diffusers import (
    AutoencoderTiny,
    DDIMScheduler,
    DiffusionPipeline,
    StableDiffusionPipeline,
)

PROMPTS = {
    "sdxs": (
        "A tiny red vintage delivery bicycle parked beside a cheerful yellow flower stall on a narrow "
        "Amsterdam canal street, early morning sunlight, charming European travel photography, "
        "crisp realistic details, natural colors, no people, no text, no watermark."
    ),
    "turbo": (
        "A majestic snow leopard resting on a dark rocky ledge in the Himalayas, distant misty mountain "
        "ridges behind it, soft overcast daylight, wildlife documentary photography, realistic fur "
        "texture, natural composition, no text, no watermark."
    ),
    "hyper_sdxl": (
        "An elegant futuristic glass greenhouse in the middle of a lush tropical garden after rain, "
        "warm interior lights glowing through the glass, reflective stone pathway, cinematic "
        "architectural photography, intricate botanical detail, no people, no text, no watermark."
    ),
}
SEEDS = (42, 43, 44, 45, 46)
WIDTH = 512
HEIGHT = 512
DTYPE = torch.float32
ROOT = Path("output/three-model-cpu")


def configure_cpu() -> None:
    torch.set_num_threads(int(os.environ.get("TORCH_NUM_THREADS", "2")))
    try:
        torch.set_num_interop_threads(1)
    except RuntimeError:
        pass
    if torch.cuda.is_available():
        raise RuntimeError("GPU unexpectedly available; this benchmark must remain CPU-only.")


def load_pipeline(model_key: str):
    started = time.perf_counter()

    if model_key == "sdxs":
        model_id = "IDKiro/sdxs-512-dreamshaper"
        pipe = StableDiffusionPipeline.from_pretrained(
            model_id,
            torch_dtype=DTYPE,
            use_safetensors=True,
        )
        # The official SDXS demo uses the model's bundled TAESD decoder.
        pipe.vae = AutoencoderTiny.from_pretrained(
            model_id,
            subfolder="vae",
            torch_dtype=DTYPE,
        )
        steps = 1
        guidance = 0.0
        adapter = "bundled TAESD VAE"

    elif model_key == "turbo":
        model_id = "stabilityai/sd-turbo"
        pipe = DiffusionPipeline.from_pretrained(
            model_id,
            torch_dtype=DTYPE,
            use_safetensors=True,
        )
        # TAESD is documented for Stable Diffusion 2.1-family pipelines.
        pipe.vae = AutoencoderTiny.from_pretrained(
            "madebyollin/taesd",
            torch_dtype=DTYPE,
        )
        steps = 1
        guidance = 0.0
        adapter = "madebyollin/taesd"

    elif model_key == "hyper_sdxl":
        model_id = "stabilityai/stable-diffusion-xl-base-1.0"
        pipe = DiffusionPipeline.from_pretrained(
            model_id,
            torch_dtype=DTYPE,
            variant="fp16",
            use_safetensors=True,
        )
        pipe.load_lora_weights(
            "ByteDance/Hyper-SD",
            weight_name="Hyper-SDXL-2steps-lora.safetensors",
        )
        pipe.fuse_lora()
        pipe.scheduler = DDIMScheduler.from_config(
            pipe.scheduler.config,
            timestep_spacing="trailing",
        )
        steps = 2
        guidance = 0.0
        adapter = "ByteDance/Hyper-SD / Hyper-SDXL-2steps-lora.safetensors"

    else:
        raise ValueError(f"Unknown model key: {model_key}")

    pipe.to("cpu")
    pipe.set_progress_bar_config(disable=True)
    pipe.enable_attention_slicing("max")
    if hasattr(pipe, "enable_vae_slicing"):
        pipe.enable_vae_slicing()

    return pipe, {
        "model_id": model_id,
        "adapter_or_vae": adapter,
        "device": "CPU",
        "dtype": str(DTYPE),
        "width": WIDTH,
        "height": HEIGHT,
        "steps": steps,
        "guidance_scale": guidance,
        "pipeline_load_seconds": round(time.perf_counter() - started, 3),
    }


def image_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_png(path: Path) -> tuple[int, int]:
    with Image.open(path) as image:
        image.verify()
    with Image.open(path) as image:
        if image.format != "PNG":
            raise ValueError(f"{path.name}: expected PNG, got {image.format}")
        if image.size != (WIDTH, HEIGHT):
            raise ValueError(f"{path.name}: expected {WIDTH}x{HEIGHT}, got {image.size}")
        return image.size


def run(model_key: str) -> int:
    configure_cpu()
    output = ROOT / model_key
    output.mkdir(parents=True, exist_ok=True)
    manifest_path = output / f"manifest-{model_key}.json"
    prompt = PROMPTS[model_key]
    (output / f"prompt-{model_key}.txt").write_text(prompt + "\n", encoding="utf-8")

    manifest = {
        "benchmark": "three-model-cpu-image-benchmark",
        "model_key": model_key,
        "prompt": prompt,
        "seeds": list(SEEDS),
        "resolution": f"{WIDTH}x{HEIGHT}",
        "device": "CPU",
        "status": "starting",
        "images": [],
        "errors": [],
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    try:
        pipe, model_info = load_pipeline(model_key)
        manifest.update(model_info)
        print(
            f"MODEL_LOADED={model_key} LOAD_SECONDS={model_info['pipeline_load_seconds']}",
            flush=True,
        )
    except Exception as exc:
        manifest["status"] = "model_load_failed"
        manifest["errors"].append({
            "stage": "model_load",
            "type": type(exc).__name__,
            "message": str(exc)[:1600],
        })
        manifest["traceback_tail"] = traceback.format_exc()[-5000:]
        manifest["finished_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        print(f"MODEL_LOAD_FAILED={model_key} TYPE={type(exc).__name__}", flush=True)
        return 2

    batch_started = time.perf_counter()
    for seed in SEEDS:
        file_path = output / f"{model_key}_seed_{seed}.png"
        inference_started = time.perf_counter()
        try:
            generator = torch.Generator(device="cpu").manual_seed(seed)
            with torch.inference_mode():
                result = pipe(
                    prompt=prompt,
                    width=WIDTH,
                    height=HEIGHT,
                    num_inference_steps=manifest["steps"],
                    guidance_scale=manifest["guidance_scale"],
                    generator=generator,
                )
            inference_seconds = time.perf_counter() - inference_started
            save_started = time.perf_counter()
            result.images[0].save(file_path, format="PNG", optimize=False)
            save_seconds = time.perf_counter() - save_started
            dimensions = validate_png(file_path)
            row = {
                "seed": seed,
                "file": file_path.name,
                "width": dimensions[0],
                "height": dimensions[1],
                "bytes": file_path.stat().st_size,
                "inference_seconds": round(inference_seconds, 3),
                "save_seconds": round(save_seconds, 3),
                "inference_plus_save_seconds": round(inference_seconds + save_seconds, 3),
                "sha256": image_sha256(file_path),
                "qc": "PASS",
            }
            manifest["images"].append(row)
            print(
                f"{model_key.upper()}_SEED_{seed}_SECONDS={inference_seconds:.3f} "
                f"SAVE_SECONDS={save_seconds:.3f} FILE={file_path.name}",
                flush=True,
            )
            del result
        except Exception as exc:
            manifest["errors"].append({
                "seed": seed,
                "stage": "inference_or_image_qc",
                "type": type(exc).__name__,
                "message": str(exc)[:1600],
            })
            print(
                f"{model_key.upper()}_SEED_{seed}_FAILED={type(exc).__name__}",
                flush=True,
            )
        finally:
            gc.collect()

        manifest["images_generated"] = len(manifest["images"])
        manifest["batch_elapsed_seconds"] = round(time.perf_counter() - batch_started, 3)
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    manifest["batch_generation_seconds"] = round(time.perf_counter() - batch_started, 3)
    manifest["process_max_rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    manifest["status"] = "success" if len(manifest["images"]) == len(SEEDS) else "partial"
    manifest["finished_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    del pipe
    gc.collect()
    print(
        f"MODEL_RESULT={model_key} STATUS={manifest['status']} "
        f"IMAGES={len(manifest['images'])}/5 "
        f"LOAD_SECONDS={manifest.get('pipeline_load_seconds', 'NA')} "
        f"BATCH_SECONDS={manifest['batch_generation_seconds']}",
        flush=True,
    )
    return 0 if manifest["status"] == "success" else 3


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", choices=("sdxs", "turbo", "hyper_sdxl"), required=True)
    args = parser.parse_args()
    sys.exit(run(args.model))
