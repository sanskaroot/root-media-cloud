import json, os, time
from pathlib import Path
from optimum.intel.openvino import OVStableDiffusionPipeline

MODEL_DIR = "models/sdxs-512-0.9-openvino"
OUT = Path("output/sdxs-10prompt")
OUT.mkdir(parents=True, exist_ok=True)

prompts = [
"Cinematic photorealistic sunrise over the Himalayas, layered mountain silhouettes, golden atmospheric haze, natural colors, wide composition, no text, no watermark.",
"A highly detailed Bengal tiger standing in a misty green forest, natural wildlife photography, soft morning light, realistic fur, no text, no watermark.",
"A beautiful ancient Indian stepwell in Rajasthan, intricate sandstone geometry, warm late-afternoon sunlight, architectural photography, no people, no text.",
"A futuristic Indian smart city at blue hour, clean sustainable architecture, electric public transport, cinematic realism, no logos, no text.",
"A macro photograph of a honeybee on a purple flower, crisp pollen detail, shallow depth of field, natural daylight, no text, no watermark.",
"A small traditional fishing boat on a calm Kerala backwater, coconut palms reflected in water, monsoon-cloud light, cinematic landscape photography, no text.",
"A realistic red fox in a snowy pine forest, winter morning light, detailed fur, wildlife photography, no text, no watermark.",
"An elegant glass perfume bottle on a dark stone pedestal, premium studio product photography, controlled reflections, dramatic softbox lighting, no brand, no text.",
"A joyful Indian classical dancer in a graceful Bharatanatyam pose, richly detailed traditional costume, stage lighting, respectful cultural portrait, no text.",
"A dramatic view of Earth from low orbit with blue atmosphere and sunrise, scientifically inspired photorealism, crisp detail, no labels, no text."
]
(OUT/"prompts.json").write_text(json.dumps(prompts, indent=2)+"\n")

load_start=time.perf_counter()
pipe=OVStableDiffusionPipeline.from_pretrained(
    MODEL_DIR,
    ov_config={"CACHE_DIR": str(Path("models/ov-cache").resolve())},
)
model_load_seconds=time.perf_counter()-load_start

rows=[]
batch_start=time.perf_counter()
for i,prompt in enumerate(prompts,1):
    t=time.perf_counter()
    result=pipe(prompt=prompt,width=512,height=512,num_inference_steps=1,guidance_scale=1.0)
    path=OUT/f"sdxs-prompt-{i:02d}.png"
    result.images[0].save(path,format="PNG")
    elapsed=time.perf_counter()-t
    rows.append({"index":i,"file":path.name,"inference_and_save_seconds":round(elapsed,3),"bytes":path.stat().st_size})
    print(f"PROMPT_{i:02d}_SECONDS={elapsed:.3f}",flush=True)

batch_seconds=time.perf_counter()-batch_start
timing={
    "model":"rupeshs/sdxs-512-0.9-openvino",
    "device":"OpenVINO CPU",
    "resolution":"512x512",
    "inference_steps":1,
    "guidance_scale":1.0,
    "model_load_seconds":round(model_load_seconds,3),
    "batch_generation_seconds":round(batch_seconds,3),
    "image_count":len(rows),
    "images":rows,
}
(OUT/"timing.json").write_text(json.dumps(timing,indent=2)+"\n")
import hashlib
(OUT/"sha256.txt").write_text("\\n".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}" for p in sorted(OUT.glob("*.png")))+"\\n")
print(json.dumps(timing,indent=2))
