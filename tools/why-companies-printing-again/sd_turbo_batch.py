#!/usr/bin/env python3
"""SD-Turbo + TAESD: visual-beat coverage batch for the complete narration."""
import gc, hashlib, json, os, time, traceback
from pathlib import Path
import torch
from PIL import Image
from diffusers import DiffusionPipeline, AutoencoderTiny

SCENES = [
  [
    "01_digital_future",
    "A cinematic wide shot of a person standing before a breathtaking futuristic digital city made of luminous data streams, immense scale, premium technology documentary cinematography, realistic volumetric light, no text, no logos."
  ],
  [
    "02_digital_promise",
    "Close-up of a glowing laptop and smartphone on a clean desk, abstract digital future reflected in glass, optimistic cool blue light, cinematic realistic commercial photography, no readable text."
  ],
  [
    "03_data_everywhere",
    "Visual metaphor of billions of data points flowing through a global network, luminous particles and connected nodes wrapping around Earth, photorealistic 3D documentary visualization, no text."
  ],
  [
    "04_paper_returns",
    "A single crisp sheet emerging from a modern office laser printer, dramatic macro shot, paper fibres and subtle warm light, premium realistic photography, no text or logos."
  ],
  [
    "05_critical_printout",
    "Corporate professional collecting a freshly printed confidential-looking report from a printer, hands and paper in focus, modern office background, cinematic documentary photography, no legible text."
  ],
  [
    "06_cyber_attack",
    "Dark data centre under a cyber threat, red alert reflections across server racks, tense but realistic cinematic lighting, no hackers, no text, no logos."
  ],
  [
    "07_system_failure",
    "Modern banking operations room with several computer monitors showing abstract offline indicators, staff silhouettes in background, restrained documentary realism, no readable text."
  ],
  [
    "08_bank_access_blocked",
    "Close-up of a person's hand holding a smartphone with a generic banking app loading failure symbol, shallow depth of field, no brand, no readable text."
  ],
  [
    "09_cloud_account_locked",
    "Laptop displaying a generic cloud account access denied symbol, user unable to reach files, cinematic desk scene, no text, no logos."
  ],
  [
    "10_documents_out_of_reach",
    "Person looking at a laptop with abstract broken connection symbol while important files are inaccessible, emotional but understated realistic photography, no readable text."
  ],
  [
    "11_xerox_printer",
    "Professional high-volume multifunction office printer in a busy corporate print room, crisp paper stack, premium product documentary photography, no visible brand logo."
  ],
  [
    "12_stock_market_surge",
    "Financial market trading screen with a sharply rising abstract stock chart, business district reflections, cinematic macro photography, no company names or legible text."
  ],
  [
    "13_market_volatility",
    "Close-up of stock chart reflected in an analyst's glasses, dynamic market lights, realistic finance documentary image, no readable text."
  ],
  [
    "14_digital_trust",
    "A human hand resting on a glowing glass screen filled with abstract data icons, visual metaphor for trust in digital systems, cinematic close-up, no text."
  ],
  [
    "15_trust_fragility",
    "A glowing digital network represented as delicate glass threads with one connection breaking, sophisticated photorealistic 3D metaphor, dark background, no text."
  ],
  [
    "16_bangladesh_banking",
    "Dhaka Bangladesh city skyline at dusk with modern bank district and subtle digital network overlay, respectful documentary establishing shot, no bank logos, no text."
  ],
  [
    "17_portugal_banking",
    "Lisbon Portugal skyline and contemporary financial district, subtle abstract cyber network overlay, cinematic documentary establishing shot, no logos, no text."
  ],
  [
    "18_france_finance",
    "Paris France financial district at blue hour, modern glass office towers and restrained cyber-risk visual overlay, cinematic editorial photography, no logos, no text."
  ],
  [
    "19_india_banking",
    "Indian urban bank branch exterior with customers entering, contemporary Indian city atmosphere, realistic documentary photography, no readable signage or logos."
  ],
  [
    "20_global_cyber_risk",
    "Earth at night with glowing financial network connections across continents and a few red disrupted nodes, cinematic 3D global cyber resilience visualization, no text."
  ],
  [
    "21_pause_reflect",
    "A person sitting quietly at a desk, looking thoughtfully toward camera, soft window light, intimate premium documentary portrait, uncluttered frame."
  ],
  [
    "22_bank_statement",
    "Neatly arranged printed bank statements on a wooden desk beside a pen and calculator, close-up editorial still life, all personal information blurred and unreadable."
  ],
  [
    "23_property_documents",
    "Official-looking property deed papers, house keys and a small architectural house model on a desk, realistic premium still life, no readable names or text."
  ],
  [
    "24_insurance_documents",
    "Insurance policy folder and paperwork beside a family photograph and glasses, warm home lighting, realistic cinematic still life, no readable text."
  ],
  [
    "25_identity_records",
    "A secure folder containing generic identity cards and important records, close-up, all identifying details abstract and unreadable, premium documentary photography."
  ],
  [
    "26_financial_records",
    "Organized financial files, receipts, statements and a calculator in a home office, overhead cinematic composition, no readable personal data."
  ],
  [
    "27_safe_copy_question",
    "Person checking a carefully organized document folder at home, thoughtful hands turning pages, warm natural light, cinematic realistic photography."
  ],
  [
    "28_digital_convenience",
    "Person comfortably paying bills and organizing files on a laptop and smartphone at home, clean modern setting, natural realistic photography, no logos or readable text."
  ],
  [
    "29_hidden_dependency",
    "Single user surrounded by multiple screens and cloud icons, visual metaphor of dependence on connected systems, cinematic wide composition, no text."
  ],
  [
    "30_risk_invisible",
    "A subtle digital warning glow reflected on a calm office desk with laptop and phone, tension beneath an ordinary scene, cinematic close-up, no text."
  ],
  [
    "31_paper_archive",
    "Rows of neatly labelled but unreadable paper folders in a secure records archive, dramatic perspective, warm controlled lighting, realistic photography."
  ],
  [
    "32_document_protection",
    "Hands placing vital documents into a fire-resistant lockable document safe, close-up detail, reassuring warm light, premium realistic photography."
  ],
  [
    "33_digital_backup",
    "Encrypted external backup drive connected to a laptop showing abstract shield and lock symbols, modern secure workspace, cinematic macro photography, no brand."
  ],
  [
    "34_two_layer_resilience",
    "Paper document folder beside a secure external backup drive and laptop, balanced composition symbolizing dual protection, cinematic still life, no text."
  ],
  [
    "35_access_when_needed",
    "A person retrieving a protected document folder and opening a laptop during a power outage with a small emergency lamp, calm prepared atmosphere, realistic cinematic scene."
  ],
  [
    "36_final_message",
    "Wide hopeful image of a person at a desk with organized paper records, laptop and secure backup drive, sunrise through window, balanced digital and physical resilience, cinematic closing frame."
  ]
]
OUT = Path("output/why-companies-printing-again/sd-turbo")
OUT.mkdir(parents=True, exist_ok=True)
torch.set_num_threads(2)
try: torch.set_num_interop_threads(1)
except RuntimeError: pass
if torch.cuda.is_available(): raise RuntimeError("CPU-only job unexpectedly detected CUDA")
def directory_size_mb(path: Path) -> int:
    if not path.exists():
        return 0
    total = 0
    for item in path.rglob("*"):
        if item.is_file():
            try:
                total += item.stat().st_size
            except OSError:
                pass
    return total // (1024 * 1024)

hf_cache = Path(os.environ.get("HF_HUB_CACHE", str(Path.home() / ".cache/huggingface/hub")))
manifest={"model":"stabilityai/sd-turbo","vae":"madebyollin/taesd","device":"CPU","dtype":"float32","resolution":"512x512","steps":1,"guidance_scale":0.0,"scene_count":len(SCENES),"scenes":[],"status":"starting","model_cache_status":os.environ.get("RMC_HF_CACHE_STATUS","UNSPECIFIED"),"model_cache_size_mb_start":directory_size_mb(hf_cache)}
mp=OUT/"manifest-sd-turbo.json"
mp.write_text(json.dumps(manifest,indent=2)+"\n")
start=time.perf_counter()
try:
    pipe=DiffusionPipeline.from_pretrained("stabilityai/sd-turbo",torch_dtype=torch.float32,use_safetensors=True)
    pipe.vae=AutoencoderTiny.from_pretrained("madebyollin/taesd",torch_dtype=torch.float32)
    pipe.to("cpu"); pipe.set_progress_bar_config(disable=True); pipe.enable_attention_slicing("max")
    manifest["model_load_seconds"]=round(time.perf_counter()-start,3)
    manifest["model_cache_size_mb_after_load"]=directory_size_mb(hf_cache)
    for idx,(key,prompt) in enumerate(SCENES,1):
        t=time.perf_counter()
        result=pipe(prompt=prompt,width=512,height=512,num_inference_steps=1,guidance_scale=0.0,generator=torch.Generator(device="cpu").manual_seed(7100+idx))
        path=OUT/f"{key}.png"; result.images[0].save(path,format="PNG")
        with Image.open(path) as im: im.verify()
        with Image.open(path) as im:
            assert im.format=="PNG" and im.size==(512,512)
        h=hashlib.sha256(path.read_bytes()).hexdigest()
        manifest["scenes"].append({"scene":idx,"key":key,"file":path.name,"prompt":prompt,"bytes":path.stat().st_size,"sha256":h,"elapsed_seconds":round(time.perf_counter()-t,3),"qc":"PASS"})
        manifest["images_generated"]=len(manifest["scenes"]); manifest["status"]="in_progress"
        mp.write_text(json.dumps(manifest,indent=2)+"\n")
        print(f"SCENE_{idx:02d}_PASS {path.name}",flush=True)
        del result; gc.collect()
    manifest["status"]="GREEN"
except Exception as e:
    manifest["status"]="FAILED"; manifest["error_type"]=type(e).__name__; manifest["error"]=str(e)[:2000]; manifest["traceback"]=traceback.format_exc()[-4000:]
    raise
finally:
    manifest["batch_seconds"]=round(time.perf_counter()-start,3)
    manifest["model_cache_size_mb_final"]=directory_size_mb(hf_cache)
    manifest["finished_utc"]=time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())
    mp.write_text(json.dumps(manifest,indent=2)+"\n")
