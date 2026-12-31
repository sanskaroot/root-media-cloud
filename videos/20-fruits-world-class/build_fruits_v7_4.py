#!/usr/bin/env python3
"""20 Fruits educational film — registered Explainer Engine v7.4 project adapter."""
import argparse, asyncio, json, os, re, subprocess, sys, time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
REPO=ROOT.parents[1]
VOICE=REPO/"explainer-engine-v6"/"voice-clone-modal"
sys.path.insert(0,str(VOICE))
from clone_client import call_modal_clone, master_broadcast_voice

FRUITS=[
("Strawberry","स्ट्रॉबेरी","S-T-R-A-W-B-E-R-R-Y","#E83D62","berry"),
("Cherry","चेरी","C-H-E-R-R-Y","#C51F3A","round"),
("Lychee","लीची","L-Y-C-H-E-E","#F2B8A8","round"),
("Kiwi","कीवी","K-I-W-I","#8B9A42","oval"),
("Mango","आम","M-A-N-G-O","#F5A623","mango"),
("Guava","अमरूद","G-U-A-V-A","#82B86A","round"),
("Apple","सेब","A-P-P-L-E","#E53E42","apple"),
("Banana","केला","B-A-N-A-N-A","#F5D34F","banana"),
("Pineapple","अनानास","P-I-N-E-A-P-P-L-E","#D99A24","pineapple"),
("Papaya","पपीता","P-A-P-A-Y-A","#F18A45","papaya"),
("Pomegranate","अनार","P-O-M-E-G-R-A-N-A-T-E","#B92C50","pomegranate"),
("Pear","नाशपाती","P-E-A-R","#A9C85A","pear"),
("Coconut","नारियल","C-O-C-O-N-U-T","#8C684B","coconut"),
("Peach","आड़ू","P-E-A-C-H","#F3A18F","peach"),
("Java Plum","जामुन","J-A-V-A, P-L-U-M","#51406F","oval"),
("Custard Apple","सीताफल","C-U-S-T-A-R-D, A-P-P-L-E","#A6B76C","custard"),
("Orange","संतरा","O-R-A-N-G-E","#F28C28","orange"),
("Grapes","अंगूर","G-R-A-P-E-S","#7C55A8","grapes"),
("Watermelon","तरबूज","W-A-T-E-R-M-E-L-O-N","#3A9D68","watermelon"),
("Muskmelon","खरबूजा","M-U-S-K-M-E-L-O-N","#D7A84C","muskmelon"),
]
def run(cmd): subprocess.run(cmd,check=True)
def dur(p):
 return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(p)],text=True).strip())
def narration(name,hi,spell):
 if name=="Cherry": return f"अब देखो ये प्यारी लाल Cherry। इसकी spelling है {spell}। Cherry को हिंदी में चेरी कहते हैं। These are cherries. Cherry!"
 if name=="Grapes": return f"ये हैं छोटे-छोटे Grapes। इसकी spelling है {spell}। Grapes को हिंदी में अंगूर कहते हैं। These are grapes. अंगूर!"
 article="an" if name[0].lower() in "aeiou" else "a"
 return f"बच्चों, यह है {name}। इसकी spelling है {spell}। {name} को हिंदी में {hi} कहते हैं। This is {article} {name.lower()}. {hi}!"
def svgfruit(i,kind,color):
 # Each fruit has its own silhouette and seed/texture treatment; all artwork is original vector.
 shape={
 "berry":'<path d="M180 90 Q250 45 320 90 L292 270 Q250 335 208 270Z"/>',
 "banana":'<path d="M120 130 Q180 310 350 250 Q320 340 210 330 Q110 300 80 150Z"/>',
 "pineapple":'<path d="M175 110 L150 280 Q250 340 350 280 L325 110Z"/>',
 "mango":'<path d="M245 65 C380 80 360 270 245 315 C120 280 115 105 245 65Z"/>',
 "pear":'<path d="M250 65 C220 125 205 155 170 205 C95 315 185 355 250 345 C340 350 405 290 330 205 C295 160 280 120 275 65Z"/>',
 "apple":'<path d="M250 100 C180 45 85 105 105 220 C125 360 225 345 250 320 C285 350 385 350 400 215 C415 105 315 50 250 100Z"/>',
 "papaya":'<path d="M105 245 Q90 100 250 65 Q410 100 395 245 Q250 390 105 245Z"/>',
 "watermelon":'<path d="M90 270 Q250 40 410 270 Q250 385 90 270Z"/>',
 "grapes":'<g>'+''.join(f'<circle cx="{205+(j%3)*55}" cy="{120+(j//3)*48}" r="48"/>' for j in range(10))+'</g>',
 "coconut":'<ellipse cx="250" cy="210" rx="145" ry="165"/>',
 "orange":'<circle cx="250" cy="210" r="145"/>',
 "peach":'<path d="M250 90 C170 35 90 115 120 245 C150 360 350 360 380 245 C410 115 330 35 250 90Z"/>',
 "pomegranate":'<path d="M160 100 L210 65 L250 100 L290 65 L340 100 Q395 260 250 350 Q105 260 160 100Z"/>',
 "custard":'<path d="M250 55 Q390 100 370 245 Q340 360 250 350 Q160 360 130 245 Q110 100 250 55Z"/>',
 "muskmelon":'<ellipse cx="250" cy="210" rx="150" ry="160"/>',
 "oval":'<ellipse cx="250" cy="210" rx="125" ry="165"/>',
 "round":'<circle cx="250" cy="210" r="145"/>',
 }[kind]
 extra=""
 if kind in ("pineapple","mango","apple","pear","peach","orange","coconut","papaya","muskmelon"):
  extra='<path d="M250 82 Q235 25 280 18 Q305 55 265 92" fill="#39834B" stroke="#245D37" stroke-width="8"/>'
 if kind=="pineapple":
  extra='<path d="M250 120 Q170 40 160 20 Q235 42 250 110 Q265 42 340 20 Q330 75 250 120 M250 120 Q220 20 240 0 Q270 50 250 120" fill="#39834B" stroke="#245D37" stroke-width="8"/>'
 if kind=="watermelon":
  extra='<path d="M140 270 Q250 115 360 270" fill="none" stroke="#F4E6A1" stroke-width="16"/>'
 seeds=""
 if kind in ("watermelon","papaya","kiwi","pomegranate","custard","muskmelon"):
  seeds=''.join(f'<ellipse cx="{205+(j%4)*30}" cy="{170+(j//4)*34}" rx="6" ry="11" fill="#3A2C25"/>' for j in range(8))
 if kind=="kiwi": extra+='<ellipse cx="250" cy="210" rx="105" ry="135" fill="#A7C96B" stroke="#6B8B3B" stroke-width="12"/><ellipse cx="250" cy="210" rx="28" ry="38" fill="#F7F1D4"/>'
 return f'<svg viewBox="0 0 500 420" width="610" height="500" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="g{i}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#fff" stop-opacity=".38"/><stop offset="1" stop-color="#111" stop-opacity=".12"/></linearGradient></defs><g fill="{color}" stroke="#754B35" stroke-width="9" stroke-linejoin="round">{shape}</g>{extra}<path d="M175 150 Q200 110 230 125" fill="none" stroke="#fff" stroke-width="17" stroke-linecap="round" opacity=".55"/>{seeds}</svg>'
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("--generate-tts",action="store_true"); args=ap.parse_args()
 url=os.getenv("MODAL_VOICE_URL","").strip(); key=os.getenv("MODAL_VOICE_API_KEY","").strip()
 if not url or not key: raise SystemExit("Maya2 Native v4 secrets missing; refusing voice substitution.")
 ad=ROOT/"assets"/"audio"; sd=ad/"segments"; sd.mkdir(parents=True,exist_ok=True)
 lines=[("Hello प्यारे बच्चों! आज हम सीखेंगे बीस फलों के नाम — English में भी और हिंदी में भी। तैयार हो? चलो शुरू करते हैं!",None)]
 lines += [(narration(n,h,s),(n,h,s)) for n,h,s,_,_ in FRUITS]
 lines += [("शाबाश बच्चों! आज हमने सीखे बीस फलों के नाम English और हिंदी में। एक बार फिर बोलो — बहुत खूब! मिलते हैं अगले मज़ेदार पाठ में। Bye-bye!",None)]
 wavs=[]
 for i,(txt,meta) in enumerate(lines):
  p=sd/f"{i:02d}.wav"
  print(f"[MAYA2_NATIVE_V4] segment {i+1}/{len(lines)}")
  data=call_modal_clone(url=url,api_key=key,text=txt,voice_name="suraj_maya2",language_id="hi",exaggeration=0.45,cfg_weight=0.55,temperature=0.65,seed=42)
  p.write_bytes(data); wavs.append(p)
  time.sleep(.25)
 concat=ad/"voice_concat.txt"; concat.write_text("".join(f"file '{p.resolve()}'\n" for p in wavs),encoding="utf-8")
 raw=ad/"voice_raw.wav"; run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(concat),"-c","copy",str(raw)])
 voice=ad/"voice_mastered.wav"; master_broadcast_voice(raw,voice,speed=1.0)
 total=dur(voice)
 # Gentle original synthetic music bed, intentionally low under the cloned narration.
 run(["ffmpeg","-y","-v","error","-f","lavfi","-i","sine=frequency=440:sample_rate=48000","-f","lavfi","-i","sine=frequency=554.37:sample_rate=48000","-filter_complex","[0:a]volume=0.025[a];[1:a]volume=0.018[b];[a][b]amix=inputs=2,afade=t=in:d=2,afade=t=out:st="+str(max(0,total-3)) +":d=3","-t",str(total),"-c:a","aac","-b:a","128k",str(ad/"bgm.m4a")])
 # Narration timing segments are measured from actual generated audio, not guessed.
 segments=[]; cursor=0.0
 for i,(txt,meta) in enumerate(lines):
  d=dur(wavs[i]); segments.append({"id":f"fruit_{i:02d}","text":txt,"start":round(cursor,3),"end":round(cursor+d,3),"duration":round(d,3),"fruit":i-1 if 1<=i<=20 else None}); cursor+=d
 data={"total_duration":round(total,3),"segments":segments,"fruits":[{"name":n,"hindi":h,"spelling":s,"color":c,"kind":k,"svg":svgfruit(i,k,c)} for i,(n,h,s,c,k) in enumerate(FRUITS)]}
 (ROOT/"reel_data.json").write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
 (ROOT/"voice_manifest.json").write_text(json.dumps({"provider":"Maya2 Native v4","voice":"suraj_maya2","segments":len(wavs),"duration_seconds":round(total,3)},indent=2),encoding="utf-8")
 # HTML composition is 1920x1080; scene rendering is driven by the v7.4 GSAP master timeline.
 html='''<!doctype html><html lang="hi"><head><meta charset="utf-8"><title>20 Fruits — Explainer Engine v7.4</title><style>
*{box-sizing:border-box}html,body{margin:0;width:1920px;height:1080px;overflow:hidden;font-family:"Noto Sans Devanagari","Arial",sans-serif;background:#fff}
#stage{position:relative;width:1920px;height:1080px;overflow:hidden;background:linear-gradient(135deg,#fffef9,#f4f9ff)}
#top{position:absolute;left:95px;right:95px;top:48px;display:flex;justify-content:space-between;font-size:25px;font-weight:800;color:#334155}
#board{position:absolute;left:95px;top:145px;width:820px;height:770px;border:5px solid #e2e8f0;border-radius:35px;background:#fff;box-shadow:0 25px 70px #1e293b16;padding:55px}
#art{position:absolute;right:120px;top:175px;width:700px;height:580px;display:flex;align-items:center;justify-content:center}
#name{font-size:76px;font-weight:900;color:#172033;margin-top:25px}#spell{font-family:Arial;font-size:43px;font-weight:800;letter-spacing:5px;color:#171717;margin-top:30px}#hindi{font-size:54px;font-weight:800;color:#2463d6;margin-top:28px}
#caption{position:absolute;left:100px;right:100px;bottom:55px;text-align:center;font-size:37px;font-weight:800;color:#16233a}
#demo{position:absolute;right:150px;bottom:170px;padding:18px 30px;border-radius:30px;background:#fff5d6;color:#8a4b00;font-size:26px;font-weight:800}
#count{font-family:Arial;color:#64748b}
</style></head><body><div id="stage"><div id="top"><span>SANSKAROOT • LITTLE LEARNERS</span><span id="count">20 FRUITS • ENGLISH + हिंदी</span></div><section id="board"><div style="font-size:25px;color:#64748b;font-weight:800">LET’S LEARN A NEW FRUIT</div><div id="name"></div><div id="spell"></div><div id="hindi"></div></section><div id="art"></div><div id="demo">LOOK • SAY • REMEMBER</div><div id="caption"></div></div><script src="../../explainer-engine-v7/meta-muse-v7-4/node_modules/gsap/dist/gsap.min.js"></script><script src="fruit_engine.js"></script></body></html>'''
 html=html.replace('<div id="stage">', f'<div id="stage" class="clip" data-composition-id="meta-muse-v7-4" data-width="1920" data-height="1080" data-duration="{total:.3f}">')
 (ROOT/"index.html").write_text(html,encoding="utf-8")
 print(f"[VOICE] Maya2 Native v4 ready: {total:.2f}s; scenes=22")
if __name__=="__main__": main()
