# BLOCK01-PRODUCTION: 10.000s / 300 frames / 1280x720 / 30fps / silent; word order locked to manifest.
#!/usr/bin/env python3
from pathlib import Path
import json, html
ROOT=Path(__file__).resolve().parents[2]
m=json.loads((ROOT/"production/shaurya-blender/block01-word-map.json").read_text(encoding="utf-8"))
assert len(m["words"])==15 and m["duration_seconds"]==10
words=m["words"]
def scene(id,svg):
 return f'<div class="scene" id="{id}"><svg viewBox="0 0 1280 720" aria-label="{id}">{svg}</svg></div>'
campus='<rect width="1280" height="720" fill="#c8e0d5"/><circle cx="1050" cy="130" r="65" fill="#f2c66e"/><path d="M0 520Q320 440 640 510T1280 480V720H0Z" fill="#74a66f"/><path d="M0 620H1280" stroke="#f5d88b" stroke-width="10"/>'+''.join(f'<path d="M{x} 470l110 -115 110 115v145H{x}Z" fill="#f3ead3" stroke="#b88a42" stroke-width="7"/><path d="M{x+30} 490h160v100H{x+30}Z" fill="#477c67"/>' for x in (120,450,780))
soldier='<circle cx="0" cy="-90" r="24" fill="#244c36"/><path d="M-35 -60H35L48 65H-48Z" fill="#315f3d" stroke="#e7bd62" stroke-width="4"/><path d="M-25 60L-35 150M25 60L35 150" stroke="#244c36" stroke-width="18"/>'
army='<rect width="1280" height="720" fill="#e7d7ae"/><path d="M0 480L300 360 600 470 900 340 1280 470V720H0Z" fill="#819b66"/>'+''.join(f'<g transform="translate({x} 480)">{soldier}</g>' for x in (260,420,580,740,900,1060))
battle='<rect width="1280" height="720" fill="#e8c998"/><circle cx="980" cy="150" r="85" fill="#f4d89a"/><path d="M0 470L200 390 400 460 650 350 880 460 1080 370 1280 450V720H0Z" fill="#9d8c62"/><path d="M0 560Q400 500 800 560T1280 530V720H0Z" fill="#657a50"/>'+''.join(f'<g transform="translate({x} 500)"><circle cy="-30" r="15" fill="#384a38"/><path d="M-20 -10H20L28 55H-28Z" fill="#384a38"/></g>' for x in (260,360,460,820,920))
india='<rect width="1280" height="720" fill="#dce9d5"/><path d="M600 80L710 120 770 185 850 230 875 310 825 380 800 455 740 560 700 640 650 560 610 490 565 420 530 350 545 260 580 190Z" fill="#3b8150" stroke="#eebc5e" stroke-width="10"/><path d="M600 80L710 120 770 185 850 230 875 310 825 380 800 455 740 560 700 640 650 560 610 490 565 420 530 350 545 260 580 190Z" fill="none" stroke="#fff1c7" stroke-width="4" stroke-dasharray="10 10"/><path d="M610 180Q700 260 695 360T710 560" fill="none" stroke="#e8a94c" stroke-width="8"/>'
defenders='<rect width="1280" height="720" fill="#d9e8d6"/><path d="M0 500Q350 410 700 480T1280 450V720H0Z" fill="#77a36c"/>'+''.join(f'<g transform="translate({x} 500)">{soldier}</g>' for x in (250,410,570,730,890,1050))
scenes=''.join([scene("campus",campus),scene("army",army),scene("battle",battle),scene("map",india),scene("defence",defenders)])
word_html=''.join(f'<span class="word" id="{w["id"]}">{html.escape(w["normalized_hindi_suggestion"])}</span>' for w in words)
word_data=json.dumps([{"id":w["id"],"start":w["start_seconds"],"end":min(10,w["end_seconds"])} for w in words],ensure_ascii=False)
doc='''<!doctype html><html lang="hi"><head><meta charset="utf-8"><script src="assets/gsap.min.js"></script><style>
@font-face{font-family:Deva;src:url('assets/noto-sans-devanagari.woff2')}
*{box-sizing:border-box}html,body,#root{margin:0;width:1280px;height:720px;overflow:hidden;background:#e8e2ce}
#root{position:relative;background:#dfe8d4}.scene{position:absolute;inset:0;opacity:0;transform:scale(1.05)}svg{width:100%;height:100%}
.wordbar{position:absolute;left:58px;right:58px;bottom:40px;height:112px;padding:20px 28px;border-left:7px solid #d18b34;background:linear-gradient(90deg,#123c2cF2,#123c2cA8,transparent);color:#fff7e6}
.word{display:none;font:800 46px/1.3 Deva,sans-serif;text-shadow:0 3px 10px #0005}.word.active{display:block}
.eyebrow{position:absolute;z-index:8;left:60px;top:24px;font:700 15px monospace;letter-spacing:.22em;color:#214d35}
</style></head><body><div id="root" data-composition-id="shaurya-block-01" data-width="1280" data-height="720" data-fps="30" data-start="0" data-duration="10">
<div class="eyebrow">SHAURYA BHAWAN · BLOCK 01 · 10 SEC</div>__SCENES__<div class="wordbar">__WORDS__</div></div>
<script>
const tl=gsap.timeline({paused:true});\nwindow.__timelines=window.__timelines||{};window.__timelines["shaurya-block-01"]=tl;
const beats=[["campus",0.05,2.8],["army",2.8,4.8],["battle",4.8,6.4],["map",6.4,8.2],["defence",8.2,10]];
beats.forEach(([id,a,b],i)=>{let e=document.getElementById(id);tl.set(e,{opacity:1},a);tl.to(e,{scale:1,duration:b-a,ease:"none"},a);if(i<4)tl.to(e,{opacity:0,duration:.12},b-.12);});
const words=__WORD_DATA__;
words.forEach(w=>{let e=document.getElementById(w.id);tl.set(e,{display:"block",opacity:0},w.start);tl.to(e,{opacity:1,duration:.04},w.start);tl.to(e,{opacity:0,duration:.04},Math.max(w.start,w.end-.04));tl.set(e,{display:"none"},w.end);});
tl.play(0);
</script></body></html>'''
doc=doc.replace("__SCENES__",scenes).replace("__WORDS__",word_html).replace("__WORD_DATA__",word_data)
out=ROOT/"motion-film/blocks/compositions/block-01.html";out.parent.mkdir(parents=True,exist_ok=True);out.write_text(doc,encoding="utf-8")
print(json.dumps({"result":"BUILT","word_tokens":len(words),"scene_beats":5,"duration":10,"resolution":"1280x720","fps":30,"audio":False}))
