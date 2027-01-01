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
GUIDANCE_SCALE = float(os.environ.get("IMAGE_GUIDANCE_SCALE", "1.0"))

def sha(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024), b""): h.update(chunk)
    return h.hexdigest()

def run():
    before=time.time()
    output_dir = FASTSD / "results"
    output_dir.mkdir(parents=True, exist_ok=True)
    existing = {p.resolve(): (p.stat().st_mtime_ns, p.stat().st_size) for p in output_dir.rglob("*") if p.is_file()}
    command=[
        sys.executable, "src/app.py",
        "--use_openvino",
        "--openvino_lcm_model_id", MODEL,
        "--prompt", PROMPT,
        "--image_width", str(W), "--image_height", str(H),
        "--inference_steps", str(STEPS),
        "--guidance_scale", str(GUIDANCE_SCALE),
        "--seed", str(SEED),
        "--use_safety_checker",
        "--interactive",
    ]
    env=os.environ.copy()
    env.setdefault("DEVICE","CPU")
    print("[FastSD] Model:",MODEL,flush=True)
    print("[FastSD] Command:", " ".join(command),flush=True)
    # FastSD's non-interactive app.py path calls generate_text_to_image()
    # but never calls context.save_images(). Its interactive CLI does both.
    # Drive that supported CLI path non-interactively to persist the PNG/JPEG.
    cli_input=f"1\n{PROMPT}\nexit\n10\n"
    proc=subprocess.run(command,cwd=FASTSD,env=env,input=cli_input,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    print(proc.stdout,flush=True)
    if proc.returncode:
        raise RuntimeError(f"FastSD exited {proc.returncode}")
    match=re.search(r"Output path\s*:\s*(.+)",proc.stdout)
    search_root=Path(match.group(1).strip()) if match else output_dir
    if not search_root.is_absolute(): search_root=FASTSD/search_root
    # FastSD may save JPEG by default; discover any new image and normalize it to PNG.
    candidates=[]
    seen=set()
    # FastSD's printed output directory can differ from the effective save
    # directory resolved by its settings/path helper. Search its complete
    # runtime tree plus the checked-out workspace for newly written images.
    roots = (search_root, output_dir, FASTSD, ROOT, Path(os.environ.get("RUNNER_TEMP", FASTSD.parent)))
    for root in roots:
        if not root.exists():
            continue
        for p in root.rglob("*"):
            if not p.is_file() or p.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp", ".bmp"}:
                continue
            try:
                stat=p.stat()
                rp=p.resolve()
            except OSError:
                continue
            if rp in seen:
                continue
            seen.add(rp)
            old=existing.get(rp)
            if stat.st_mtime >= before - 2 and (old is None or (stat.st_mtime_ns, stat.st_size) != old):
                # Ignore tiny thumbnails/cache fragments; a real 512px render is larger.
                if stat.st_size >= 10_000:
                    candidates.append(p)
    if not candidates:
        image_inventory = []
        for root in roots:
            if root.exists():
                image_inventory.extend(
                    f"{p} ({p.stat().st_size} bytes)"
                    for p in root.rglob("*")
                    if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".bmp"}
                )
        raise FileNotFoundError(
            f"FastSD exited successfully but no new image was found. "
            f"Reported output={search_root}; searched roots={roots}; "
            f"existing results before run={len(existing)}; image inventory={image_inventory[-30:]}"
        )
    source=max(candidates,key=lambda p:p.stat().st_mtime_ns)
    png=OUT/"sanskaroot-cpu-hero.png"
    from PIL import Image
    with Image.open(source) as im:
        im.load()
        if im.size != (W,H):
            raise RuntimeError(f"Expected {W}x{H} from FastSD, got {im.size} ({source.name})")
        if im.mode not in ("RGB","RGBA"):
            im=im.convert("RGB")
        im.save(png,format="PNG",optimize=True)
    with Image.open(png) as im:
        im.verify()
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
        "resolution":f"{W}x{H}","steps":STEPS,"guidance_scale":GUIDANCE_SCALE,
        "png":{"file":png.name,"bytes":png.stat().st_size,"sha256":sha(png)},
        "webp":{"file":webp.name,"bytes":webp.stat().st_size,"sha256":sha(webp),"ffprobe":meta},
        "generation_and_encode_seconds":round(time.time()-before,2),
        "motion_type":"camera-only zoom; no subject animation"
    }
    (OUT/"image_webp_qc.json").write_text(json.dumps(qc,indent=2,ensure_ascii=False))
    print(json.dumps(qc,indent=2,ensure_ascii=False),flush=True)

if __name__=="__main__":
    run()
