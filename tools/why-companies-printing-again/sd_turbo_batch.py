#!/usr/bin/env python3
"""SD-Turbo + TAESD cinematic scene batch for the printing-again explainer."""
import gc, hashlib, json, os, time, traceback
from pathlib import Path
import torch
from PIL import Image
from diffusers import DiffusionPipeline, AutoencoderTiny

SCENES = [
("01_digital_future", "A vast futuristic data center with glowing server racks, flowing blue digital data streams, cinematic documentary realism, dramatic depth, premium editorial photography, no text, no logos, 16:9 composition."),
("02_printer_revival", "A high-end office laser printer producing a crisp sheet of paper, close-up paper emerging into warm corporate office light, cinematic macro photography, realistic detail, no text, no logos."),
("03_cyber_threat", "Abstract cyber attack visual, dark global network grid with red warning pulses moving between secure data nodes, cinematic realistic 3D visualization, sophisticated financial documentary aesthetic, no text."),
("04_banking_disruption", "Modern bank lobby with a digital service status screen softly out of focus, a concerned customer waiting at a counter, realistic editorial documentary photography, restrained mood, no readable text, no logos."),
("05_global_finance_network", "Nighttime aerial view of a global financial city connected by subtle luminous data routes, dark blue atmosphere, cyber resilience documentary visual, cinematic wide composition, no text."),
("06_critical_documents", "Carefully arranged bank statements, property deed papers, insurance folder and identity documents on a wooden desk, premium realistic still-life photography, no readable personal data, no legible text."),
("07_secure_backup", "Hands placing important paper documents into a secure fireproof document box beside an encrypted external backup drive, warm practical lighting, realistic cinematic photography, no brand logos, no readable text."),
("08_digital_and_paper", "Elegant balanced still life of a secure document folder and laptop showing abstract encrypted backup symbols, calm hopeful lighting, visual metaphor for paper plus digital resilience, cinematic premium photography, no text.")
]
OUT = Path("output/why-companies-printing-again/sd-turbo")
OUT.mkdir(parents=True, exist_ok=True)
torch.set_num_threads(2)
torch.set_num_interop_threads(1)
if torch.cuda.is_available():
    raise RuntimeError("CPU-only job unexpectedly detected CUDA")
manifest = {"model":"stabilityai/sd-turbo","vae":"madebyollin/taesd","device":"CPU","dtype":"float32","resolution":"512x512","steps":1,"guidance_scale":0.0,"scenes":[],"status":"starting"}
mp = OUT/"manifest-sd-turbo.json"
mp.write_text(json.dumps(manifest,indent=2)+"\n")
start=time.perf_counter()
try:
    pipe=DiffusionPipeline.from_pretrained("stabilityai/sd-turbo",torch_dtype=torch.float32,use_safetensors=True)
    pipe.vae=AutoencoderTiny.from_pretrained("madebyollin/taesd",torch_dtype=torch.float32)
    pipe.to("cpu"); pipe.set_progress_bar_config(disable=True); pipe.enable_attention_slicing("max")
    manifest["model_load_seconds"]=round(time.perf_counter()-start,3)
    for idx,(key,prompt) in enumerate(SCENES,1):
        t=time.perf_counter()
        result=pipe(prompt=prompt,width=512,height=512,num_inference_steps=1,guidance_scale=0.0,generator=torch.Generator(device="cpu").manual_seed(7100+idx))
        path=OUT/f"{key}.png"; result.images[0].save(path,format="PNG")
        with Image.open(path) as im: im.verify()
        with Image.open(path) as im:
            assert im.format=="PNG" and im.size==(512,512)
        h=hashlib.sha256(path.read_bytes()).hexdigest()
        manifest["scenes"].append({"scene":idx,"key":key,"file":path.name,"bytes":path.stat().st_size,"sha256":h,"elapsed_seconds":round(time.perf_counter()-t,3),"qc":"PASS"})
        manifest["images_generated"]=len(manifest["scenes"])
        manifest["status"]="in_progress"
        mp.write_text(json.dumps(manifest,indent=2)+"\n")
        print(f"SCENE_{idx}_PASS {path.name}",flush=True)
        del result; gc.collect()
    manifest["status"]="GREEN"; manifest["batch_seconds"]=round(time.perf_counter()-start,3)
except Exception as e:
    manifest["status"]="FAILED"; manifest["error_type"]=type(e).__name__; manifest["error"]=str(e)[:2000]; manifest["traceback"]=traceback.format_exc()[-4000:]
    raise
finally:
    manifest["finished_utc"]=time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())
    mp.write_text(json.dumps(manifest,indent=2)+"\n")
