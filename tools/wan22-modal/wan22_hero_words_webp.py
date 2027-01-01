"""Batch-generate short GIF-like animated loops (MP4 + Animated WebP) for ALL 36 hero words
of the Howrah Bridge + Gutkha episode using cached Wan 2.2 T2V-A14B + 4-step LightX2V LoRA on Modal H100.

Reuses the already-cached `wan22-models` Volume (zero re-download).
Saves per-word MP4 (for Blender/FFmpeg) + looping Animated WebP (modern GIF replacement) + exact cost/time summary.

Run:
  modal run --detach tools/wan22-modal/wan22_hero_words_webp.py
"""

from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path

import modal

APP_NAME = "wan22-hero-words-gutkha"
MODEL_VOLUME_NAME = "wan22-models"
OUTPUT_VOLUME_NAME = "wan22-outputs"

LORA_HIGH_FILE = "Wan2.2-T2V-A14B-4steps-lora-250928/high_noise_model.safetensors"
LORA_LOW_FILE = "Wan2.2-T2V-A14B-4steps-lora-250928/low_noise_model.safetensors"
H100_COST_PER_SEC = 0.001192

MASTER_SUFFIX = (
    " Cinematic photorealistic vertical 9:16 macro or establishing shot, single clear focal subject, "
    "clean dark controlled background or moody studio lighting for crisp visual isolation, "
    "subtle smooth continuous motion suitable for a 2-second seamless loop, shallow depth of field, "
    "rich theatrical contrast, stable geometry. No text, no letters, no Hindi words, no subtitles, no logos, no brands, no flicker."
)

# 36 deduplicated hero visual words covering all 11 scenes of Howrah Bridge + Gutkha
HERO_WORDS: list[dict[str, str]] = [
    # Scene 01
    {
        "id": "GUTKHA-W001",
        "scene": "S01",
        "word": "कोलकाता",
        "slug": "kolkata",
        "prompt": "Atmospheric blue-hour dawn view over Kolkata heritage skyline in soft river mist, warm golden streetlamps glowing gently.",
    },
    {
        "id": "GUTKHA-W003-W004",
        "scene": "S01",
        "word": "हावड़ा ब्रिज",
        "slug": "howrah_bridge",
        "prompt": "Iconic massive riveted steel cantilever arch of Howrah Bridge rising above foggy river at blue-hour dawn, slow cinematic push-in.",
    },
    {
        "id": "GUTKHA-W005",
        "scene": "S01",
        "word": "1943",
        "slug": "era_1943",
        "prompt": "Vintage weathered monochrome sepia riveted steel bridge beam with soft drifting dust motes and warm antique backlight.",
    },
    {
        "id": "GUTKHA-W007-W008",
        "scene": "S01",
        "word": "हुगली नदी",
        "slug": "hooghly_river",
        "prompt": "Dark shimmering Hooghly river water gently rippling with golden sunrise reflections and curling morning mist.",
    },
    {
        "id": "GUTKHA-W021",
        "scene": "S01",
        "word": "लापरवाही",
        "slug": "neglect",
        "prompt": "Dramatic moody close-up of a stained neglected concrete corner in dim warm streetlight shadow, subtle drifting dust.",
    },
    # Scene 02
    {
        "id": "GUTKHA-W026-W027",
        "scene": "S02",
        "word": "cantilever bridge",
        "slug": "cantilever_bridge",
        "prompt": "Architectural side profile of colossal intersecting steel cantilever truss girders against deep twilight sky, slow smooth tracking shot.",
    },
    {
        "id": "GUTKHA-W029",
        "scene": "S02",
        "word": "डेक",
        "slug": "bridge_deck",
        "prompt": "Symmetrical perspective view along an elevated riveted steel bridge roadway deck at dawn with subtle atmospheric haze.",
    },
    {
        "id": "GUTKHA-W031-W032",
        "scene": "S02",
        "word": "steel hangers",
        "slug": "steel_hangers",
        "prompt": "Vertical industrial riveted steel bridge suspension hangers lined up in dramatic symmetry with warm rim light.",
    },
    # Scene 03
    {
        "id": "GUTKHA-W043-W045",
        "scene": "S03",
        "word": "protective steel hoods",
        "slug": "protective_steel_hood",
        "prompt": "Macro 3D industrial shot of a curved bolted protective steel hood covering the lower base of a bridge hanger joint.",
    },
    {
        "id": "GUTKHA-W050",
        "scene": "S03",
        "word": "पानी",
        "slug": "water_droplets",
        "prompt": "Macro shot of glistening clear water droplets sliding cleanly down a dark angled steel metal surface with warm rim light.",
    },
    {
        "id": "GUTKHA-W051-W052",
        "scene": "S03",
        "word": "critical joints",
        "slug": "critical_joints",
        "prompt": "Tight engineering close-up of a heavy riveted steel cross-girder bridge joint illuminated by dramatic cool side light.",
    },
    # Scene 04
    {
        "id": "GUTKHA-W058-W059",
        "scene": "S04",
        "word": "मीडिया रिपोर्टों",
        "slug": "media_reports",
        "prompt": "Stack of vintage folded matte newsprint archives on a dark wooden desk bathed in a warm angled spotlight beam.",
    },
    {
        "id": "GUTKHA-W061-W063",
        "scene": "S04",
        "word": "Kolkata Port Trust",
        "slug": "port_trust",
        "prompt": "Classic riverside maritime port dockyard iron cranes and stone pier silhouetted in misty golden morning fog.",
    },
    {
        "id": "GUTKHA-W069",
        "scene": "S04",
        "word": "पान",
        "slug": "paan_leaf",
        "prompt": "Single lush dark-green heart-shaped betel leaf resting on dark matte slate with tiny glistening dew drops.",
    },
    {
        "id": "GUTKHA-W071",
        "scene": "S04",
        "word": "गुटखे",
        "slug": "gutkha_crumbs",
        "prompt": "Macro studio shot of scattered unbranded dried crushed brown tobacco and nut granules on a dark charcoal surface, slow lighting shift.",
    },
    {
        "id": "GUTKHA-W074",
        "scene": "S04",
        "word": "थूक",
        "slug": "red_stain",
        "prompt": "Non-graphic macro of a dark reddish-brown liquid mineral stain slowly spreading across weathered grey steel plate.",
    },
    {
        "id": "GUTKHA-W079",
        "scene": "S04",
        "word": "corrode",
        "slug": "corrosion",
        "prompt": "Time-lapse macro of flaking orange-brown rust corrosion slowly spreading across riveted dark industrial steel.",
    },
    # Scene 05
    {
        "id": "GUTKHA-W090-W092",
        "scene": "S05",
        "word": "6 millimetre steel",
        "slug": "steel_6mm",
        "prompt": "Macro studio shot of a thick solid machined steel plate edge glowing softly with cool metallic rim light on dark background.",
    },
    {
        "id": "GUTKHA-W099-W100",
        "scene": "S05",
        "word": "3 millimetre",
        "slug": "steel_3mm",
        "prompt": "Macro studio shot of a visibly thin eroded rusted metal plate edge framed between gleaming brass precision caliper jaws.",
    },
    {
        "id": "GUTKHA-W102",
        "scene": "S05",
        "word": "घिस",
        "slug": "thinning_erosion",
        "prompt": "Macro close-up of pitted weathered steel edge shedding delicate rust flakes and fine metallic dust in dramatic side light.",
    },
    # Scene 06
    {
        "id": "GUTKHA-W112-W114",
        "scene": "S06",
        "word": "fibreglass covers",
        "slug": "fibreglass_cover",
        "prompt": "Sleek modern curved smooth matte-grey washable fibreglass protective shell panel catching clean studio light.",
    },
    {
        "id": "GUTKHA-W123",
        "scene": "S06",
        "word": "protection",
        "slug": "protection_shield",
        "prompt": "Clean glistening water sheet beading and effortlessly rolling off a smooth hydrophobic grey protective curved panel.",
    },
    {
        "id": "GUTKHA-W125",
        "scene": "S06",
        "word": "maintenance",
        "slug": "maintenance",
        "prompt": "Close-up of a clean blue gloved hand wiping glistening water droplets off a smooth steel cover surface with a microfiber cloth.",
    },
    # Scene 07
    {
        "id": "GUTKHA-W141",
        "scene": "S07",
        "word": "पुल",
        "slug": "intact_bridge",
        "prompt": "Strong intact towering steel arch bridge standing rock-solid against calm deep indigo twilight sky, serene stability.",
    },
    # Scene 08
    {
        "id": "GUTKHA-W153-W154",
        "scene": "S08",
        "word": "सार्वजनिक जगहों",
        "slug": "public_place",
        "prompt": "Clean sunlit Indian heritage stone walkway and arched colonnade bathed in soft morning light, calm empty space.",
    },
    {
        "id": "GUTKHA-W158",
        "slug": "tobacco",
        "scene": "S08",
        "word": "तंबाकू",
        "prompt": "Neutral scientific macro of dried shredded brown tobacco leaves resting on a dark matte slate pedestal, slow gentle orbit.",
    },
    {
        "id": "GUTKHA-W160",
        "scene": "S08",
        "word": "सुपारी",
        "slug": "supari",
        "prompt": "Neutral scientific macro of whole and halved dried areca nuts (supari) with detailed veined interiors on dark matte background.",
    },
    {
        "id": "GUTKHA-W167",
        "scene": "S08",
        "word": "कैंसरकारी खतरे",
        "slug": "cancer_risk",
        "prompt": "Dramatic abstract non-graphic scientific 3D visualization of dark-red glowing microscopic cells slowly pulsing against deep black.",
    },
    # Scene 09
    {
        "id": "GUTKHA-W173-W175",
        "scene": "S09",
        "word": "oral submucous fibrosis",
        "slug": "oral_fibrosis",
        "prompt": "Clean respectful non-graphic 3D medical illustration of smooth pink soft tissue cross-section slowly tightening with pale fibrous bands.",
    },
    {
        "id": "GUTKHA-W183",
        "scene": "S09",
        "word": "ऊतक",
        "slug": "tissue_fibers",
        "prompt": "Clean scientific macro 3D animation of translucent pink-white collagen fiber strands drawing tightly together on dark background.",
    },
    # Scene 10
    {
        "id": "GUTKHA-W203-W205",
        "scene": "S10",
        "word": "Quitline",
        "slug": "quitline_phone",
        "prompt": "Minimal modern matte-white desk telephone resting in a calm serene clinic room softly lit by cool daylight.",
    },
    {
        "id": "GUTKHA-W211",
        "scene": "S10",
        "word": "डॉक्टर",
        "slug": "doctor_stethoscope",
        "prompt": "Calm respectful close-up of a sleek dark medical stethoscope coiled neatly on a warm sunlit wooden clinic desk.",
    },
    {
        "id": "GUTKHA-W213",
        "scene": "S10",
        "word": "counselling",
        "slug": "counselling",
        "prompt": "Warm peaceful sunlit consultation table with two simple ceramic tea cups and gentle soft plant shadows swaying.",
    },
    # Scene 11
    {
        "id": "GUTKHA-W224-W225",
        "scene": "S11",
        "word": "साझा विरासत",
        "slug": "shared_heritage",
        "prompt": "Radiant golden sunrise beams piercing through the majestic steel truss arches of Howrah Bridge over glistening river water.",
    },
    {
        "id": "GUTKHA-W228",
        "scene": "S11",
        "word": "शरीर",
        "slug": "healthy_vitality",
        "prompt": "Serene luminous golden particles rising gently like a breath of clean fresh morning air against a calm dark blue horizon.",
    },
    {
        "id": "GUTKHA-W239",
        "scene": "S11",
        "word": "संदेश",
        "slug": "message_beacon",
        "prompt": "Single warm glowing golden lantern beacon rising peacefully over a calm twilight river horizon, gentle hopeful motion.",
    },
]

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
def render_hero_words(
    items: list[dict[str, str]],
    width: int = 352,
    height: int = 640,
    num_frames: int = 33,  # ~2.06s @ 16fps (4k+1 required by Wan 2.2)
    fps_native: int = 16,
    steps: int = 4,
    guidance_scale: float = 1.0,
    flow_shift: float = 3.0,
    seed_base: int = 300,
    run_id: str = "gutkha_hero_words_36_webp",
) -> dict:
    import torch
    from diffusers import AutoencoderKLWan, WanPipeline
    from diffusers.schedulers.scheduling_unipc_multistep import UniPCMultistepScheduler
    from diffusers.utils import export_to_video

    wall_start = time.time()
    out_dir = Path(f"/outputs/{run_id}")
    mp4_dir = out_dir / "mp4"
    webp_dir = out_dir / "webp"
    mp4_dir.mkdir(parents=True, exist_ok=True)
    webp_dir.mkdir(parents=True, exist_ok=True)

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

    # Determine which items still need rendering (resume-safe)
    pending_items = []
    skipped_stats = []
    for i, item in enumerate(items):
        stem = f"{i+1:02d}_{item['id']}_{item['slug']}"
        mp4_path = mp4_dir / f"{stem}.mp4"
        webp_path = webp_dir / f"{stem}.webp"
        if mp4_path.exists() and mp4_path.stat().st_size > 0 and webp_path.exists() and webp_path.stat().st_size > 0:
            skipped_stats.append({
                "index": i + 1,
                "id": item["id"],
                "scene": item["scene"],
                "word": item["word"],
                "slug": item["slug"],
                "mp4_file": f"mp4/{mp4_path.name}",
                "webp_file": f"webp/{webp_path.name}",
                "skipped_existing": True,
                "mp4_kb": round(mp4_path.stat().st_size / 1024, 1),
                "webp_kb": round(webp_path.stat().st_size / 1024, 1),
            })
        else:
            pending_items.append((i, item, mp4_path, webp_path))

    print(f"[hero] Resume check: {len(skipped_stats)} already done (skipping), {len(pending_items)} pending", flush=True)

    # Encode only pending prompts up front, then offload text_encoder to free ~11.4 GB VRAM
    t_enc0 = time.time()
    pipe.text_encoder.to("cuda")
    embeds = []
    for _, item, _, _ in pending_items:
        full_prompt = item["prompt"] + MASTER_SUFFIX
        pe, _ = pipe.encode_prompt(
            prompt=full_prompt,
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
    print(f"[hero] Model loaded & {len(pending_items)} pending prompts encoded in {load_sec:.1f}s (encode={encode_sec:.1f}s)", flush=True)

    stats = list(skipped_stats)
    new_stats = []
    for (i, item, mp4_path, webp_path), pe in zip(pending_items, embeds):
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

        export_to_video(frames, str(mp4_path), fps=fps_native)
        t_gen = time.time() - t0

        # Convert to looping Animated WebP (modern GIF replacement: full 24-bit color, tiny size)
        t_wp0 = time.time()
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(mp4_path),
                "-vcodec", "libwebp",
                "-filter:v", f"fps={fps_native}",
                "-lossless", "0",
                "-compression_level", "4",
                "-q:v", "72",
                "-loop", "0",
                "-preset", "picture",
                "-an",
                str(webp_path),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        t_webp = time.time() - t_wp0
        dt = time.time() - t0

        rec = {
            "index": i + 1,
            "id": item["id"],
            "scene": item["scene"],
            "word": item["word"],
            "slug": item["slug"],
            "mp4_file": f"mp4/{mp4_path.name}",
            "webp_file": f"webp/{webp_path.name}",
            "skipped_existing": False,
            "gen_seconds": round(t_gen, 2),
            "webp_seconds": round(t_webp, 2),
            "total_seconds": round(dt, 2),
            "cost_usd": round(dt * H100_COST_PER_SEC, 5),
            "mp4_kb": round(mp4_path.stat().st_size / 1024, 1),
            "webp_kb": round(webp_path.stat().st_size / 1024, 1),
        }
        stats.append(rec)
        new_stats.append(rec)
        print(
            f"[hero] {i+1:02d}/{len(items)} {item['slug']} | gen={t_gen:.2f}s webp={t_webp:.2f}s "
            f"| mp4={rec['mp4_kb']}KB webp={rec['webp_kb']}KB | ~${rec['cost_usd']:.4f}",
            flush=True,
        )

    stats.sort(key=lambda r: r["index"])
    total_mp4_kb = sum(r["mp4_kb"] for r in stats)
    total_webp_kb = sum(r["webp_kb"] for r in stats)

    total_sec = time.time() - wall_start
    total_usd = total_sec * H100_COST_PER_SEC
    avg_gen = sum(r["gen_seconds"] for r in new_stats) / len(new_stats) if new_stats else 0.0
    avg_total = sum(r["total_seconds"] for r in new_stats) / len(new_stats) if new_stats else 0.0

    summary = {
        "run_id": run_id,
        "episode": "howrah-bridge-gutkha-3d",
        "native_resolution": f"{width}x{height}",
        "num_frames": num_frames,
        "clip_duration_sec": round(num_frames / fps_native, 2),
        "fps": fps_native,
        "steps": steps,
        "num_hero_words": len(items),
        "skipped_existing_count": len(skipped_stats),
        "newly_rendered_count": len(new_stats),
        "load_and_encode_seconds": round(load_sec, 2),
        "encode_seconds": round(encode_sec, 2),
        "avg_gen_seconds_per_word": round(avg_gen, 2),
        "avg_total_seconds_per_word": round(avg_total, 2),
        "resume_gpu_seconds": round(total_sec, 2),
        "resume_gpu_cost_usd": round(total_usd, 4),
        "cost_per_word_usd_marginal": round(avg_total * H100_COST_PER_SEC, 5),
        "estimated_full_36_total_usd": round((load_sec + 36 * avg_total) * H100_COST_PER_SEC, 4),
        "total_mp4_mb": round(total_mp4_kb / 1024, 2),
        "total_webp_mb": round(total_webp_kb / 1024, 2),
        "peak_vram_gb": round(torch.cuda.max_memory_allocated() / 1e9, 2),
        "items": stats,
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    outputs_vol.commit()
    print("=== SUMMARY ===", flush=True)
    print(json.dumps({k: v for k, v in summary.items() if k != "items"}, indent=2), flush=True)
    return summary


@app.local_entrypoint()
def main(run_id: str = "gutkha_hero_words_36_webp"):
    res = render_hero_words.remote(items=HERO_WORDS, run_id=run_id)
    print("=== COMPLETE ===")
    print(json.dumps({k: v for k, v in res.items() if k != "items"}, indent=2))
