import time
from pathlib import Path
from optimum.intel.openvino import OVStableDiffusionPipeline

model_dir = "models/sdxs-512-0.9-openvino"
out = Path("output/sdxs-gif")
out.mkdir(parents=True, exist_ok=True)
prompt = (
    "A cinematic photorealistic Himalayan mountain valley at sunrise, "
    "golden sunlight spilling over layered snowy peaks, soft atmospheric mist, "
    "a calm alpine lake in the foreground, highly detailed natural landscape, "
    "balanced composition, no text, no watermark"
)
start = time.perf_counter()
pipe = OVStableDiffusionPipeline.from_pretrained(
    model_dir,
    ov_config={"CACHE_DIR": str(Path("models/ov-cache").resolve())},
)
load_seconds = time.perf_counter() - start
gen_start = time.perf_counter()
image = pipe(prompt=prompt, width=512, height=512, num_inference_steps=1, guidance_scale=1.0).images[0]
image.save(out / "sdxs-gif-keyframe.png", format="PNG")
generation_seconds = time.perf_counter() - gen_start
(out / "timing.txt").write_text(
    f"model_load_seconds={load_seconds:.3f}\\n"
    f"keyframe_generation_and_save_seconds={generation_seconds:.3f}\\n"
    "animation=3-second subtle push-in camera move, 24 fps\\n"
)
print(f"MODEL_LOAD_SECONDS={load_seconds:.3f}")
print(f"KEYFRAME_GENERATION_AND_SAVE_SECONDS={generation_seconds:.3f}")
