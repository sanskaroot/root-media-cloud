#!/usr/bin/env python3
"""Generate one real FastSD CPU/OpenVINO PNG and a zoom-only animated WebP."""
from __future__ import annotations
import hashlib, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FASTSD = Path(os.environ["FASTSD_DIR"]).resolve()
OUT = Path(os.environ.get("OUT_DIR", "image-output")).resolve()
OUT.mkdir(parents=True, exist_ok=True)
MODEL = os.environ.get("OPENVINO_MODEL", "rupeshs/flux2-klein-4b-int4-ov")
PROMPT = os.environ.get(
    "IMAGE_PROMPT",
    "Premium cinematic documentary still, macro close-up of whole dried areca nuts and dried tobacco leaves arranged as a scientific educational exhibit on a dark charcoal stone surface, dramatic controlled studio lighting, crisp realistic botanical textures, subtle amber and warning-red rim light, sophisticated editorial composition, photorealistic, no people, no consumption, no packaging, no logos, no text, square composition"
)
SEED = int(os.environ.get("IMAGE_SEED", "20270101"))
W = int(os.environ.get("IMAGE_WIDTH", "512"))
H = int(os.environ.get("IMAGE_HEIGHT", "512"))
STEPS = int(os.environ.get("IMAGE_STEPS", "4"))

def sha(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024), b""): h.update(chunk)
    return h.hexdigest()

def run():
    before=time.time()
    command=[
        sys.executable, "src/app.py",
        "--use_openvino",
        "--openvino_lcm_model_id", MODEL,
        "--prompt", PROMPT,
        "--image_width", str(W), "--image_height", str(H),
        "--inference_steps", str(STEPS),
        "--guidance_scale", "1.0",
        "--seed", str(SEED),
        "--use_safety_checker",
    ]
    env=os.environ.copy()
    env.setdefault("DEVICE","CPU")
    print("[FastSD] Model:",MODEL,flush=True)
    print("[FastSD] Command:", " ".join(command),flush=True)
    proc=subprocess.run(command,cwd=FASTSD,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    print(proc.stdout,flush=True)
    if proc.returncode:
        raise RuntimeError(f"FastSD exited {proc.returncode}")
    match=re.search(r"Output path\s*:\s*(.+)",proc.stdout)
    search_root=Path(match.group(1).strip()) if match else FASTSD
    if not search_root.is_absolute(): search_root=FASTSD/search_root
    candidates=[p for p in search_root.rglob("*.png") if p.is_file() and p.stat().st_mtime >= before-2]
    if not candidates:
        candidates=[p for p in FASTSD.rglob("*.png") if p.is_file() and p.stat().st_mtime >= before-2]
    if not candidates:
        raise FileNotFoundError("FastSD completed but no new PNG was found in its reported output directory")
    source=max(candidates,key=lambda p:p.stat().st_mtime)
    png=OUT/"sanskaroot-cpu-hero.png"
    shutil.copy2(source,png)
    from PIL import Image
    with Image.open(png) as im:
        im.verify()
    with Image.open(png) as im:
        if im.size != (W,H): raise RuntimeError(f"Expected {W}x{H}, got {im.size}")
        if im.mode not in ("RGB","RGBA"): raise RuntimeError(f"Unexpected PNG mode {im.mode}")
    webp=OUT/"sanskaroot-cpu-hero-zoom.webp"
    vf=f"zoompan=z='min(zoom+0.002,1.15)':d=75:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps=25"
    subprocess.run([
        "ffmpeg","-hide_banner","-y","-i",str(png),"-vf",vf,
        "-an","-c:v","libwebp","-loop","0","-q:v","80","-compression_level","6",
        "-preset","picture",str(webp)
    ],check=True)
    probe=subprocess.run([
        "ffprobe","-v","error","-select_streams","v:0",
        "-show_entries","stream=codec_name,width,height,nb_frames,duration",
        "-show_entries","format=duration,size","-of","json",str(webp)
    ],check=True,text=True,capture_output=True)
    meta=json.loads(probe.stdout)
    qc={
        "engine":"FastSD CPU / OpenVINO",
        "model":MODEL,"device":"CPU","seed":SEED,"prompt":PROMPT,
        "resolution":f"{W}x{H}","steps":STEPS,
        "png":{"file":png.name,"bytes":png.stat().st_size,"sha256":sha(png)},
        "webp":{"file":webp.name,"bytes":webp.stat().st_size,"sha256":sha(webp),"ffprobe":meta},
        "generation_and_encode_seconds":round(time.time()-before,2),
        "motion_type":"camera-only zoom; no subject animation"
    }
    (OUT/"image_webp_qc.json").write_text(json.dumps(qc,indent=2,ensure_ascii=False))
    print(json.dumps(qc,indent=2,ensure_ascii=False),flush=True)

if __name__=="__main__":
    run()
