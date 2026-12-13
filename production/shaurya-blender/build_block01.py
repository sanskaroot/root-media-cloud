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
campus='<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#b9d9d6"/><stop offset="1" stop-color="#f7e4bd"/></linearGradient><linearGradient id="facade" x2="1" y2="1"><stop stop-color="#fff7e7"/><stop offset="1" stop-color="#c8b991"/></linearGradient><linearGradient id="glass" x2="1" y2="1"><stop stop-color="#77a99a"/><stop offset="1" stop-color="#244e3d"/></linearGradient></defs><rect width="1280" height="720" fill="url(#sky)"/><circle cx="1050" cy="120" r="58" fill="#f3c86c"/><path d="M0 465Q250 400 520 460T1280 430V720H0Z" fill="#7cad70"/><path d="M0 570Q300 510 650 560T1280 535V720H0Z" fill="#427d50"/><path d="M0 650H1280" stroke="#f2d18a" stroke-width="8"/><path d="M120 610L640 490 1160 610" fill="none" stroke="#e8d9b1" stroke-width="20"/>'+''.join(f'<path d="M{x} 450l100 -95 210 0 95 95v150H{x}Z" fill="url(#facade)" stroke="#b38a48" stroke-width="6"/><path d="M{x+28} 475h360v115H{x+28}Z" fill="url(#glass)" stroke="#e5c477" stroke-width="3"/>'+''.join(f'<rect x="{x+45+k*48}" y="488" width="24" height="82" rx="3" fill="#d7e7d9" opacity=".9"/>' for k in range(7))+f'<path d="M{x} 450l100 -95h210l95 95" fill="none" stroke="#f7edcf" stroke-width="8"/>' for x in (70,430,790))+'<g fill="#2e7046"><circle cx="60" cy="470" r="42"/><circle cx="1210" cy="450" r="48"/><circle cx="1160" cy="520" r="30"/></g>'
soldier='<circle cx="0" cy="-90" r="24" fill="#244c36"/><path d="M-35 -60H35L48 65H-48Z" fill="#315f3d" stroke="#e7bd62" stroke-width="4"/><path d="M-25 60L-35 150M25 60L35 150" stroke="#244c36" stroke-width="18"/>'
army='<rect width="1280" height="720" fill="#e7d7ae"/><path d="M0 480L300 360 600 470 900 340 1280 470V720H0Z" fill="#819b66"/>'+''.join(f'<g transform="translate({x} 480)">{soldier}</g>' for x in (260,420,580,740,900,1060))
battle='<rect width="1280" height="720" fill="#e8c998"/><circle cx="980" cy="150" r="85" fill="#f4d89a"/><path d="M0 470L200 390 400 460 650 350 880 460 1080 370 1280 450V720H0Z" fill="#9d8c62"/><path d="M0 560Q400 500 800 560T1280 530V720H0Z" fill="#657a50"/>'+''.join(f'<g transform="translate({x} 500)"><circle cy="-30" r="15" fill="#384a38"/><path d="M-20 -10H20L28 55H-28Z" fill="#384a38"/></g>' for x in (260,360,460,820,920))
battle='<defs><linearGradient id="bsky" x2="0" y2="1"><stop stop-color="#edc58b"/><stop offset="1" stop-color="#f5e4c4"/></linearGradient></defs><rect width="1280" height="720" fill="url(#bsky)"/><circle cx="1000" cy="150" r="78" fill="#f3d69a"/><path d="M0 455L180 380 330 450 520 350 700 445 890 360 1080 440 1280 365V720H0Z" fill="#a38e64"/><path d="M0 555Q300 500 620 555T1280 530V720H0Z" fill="#687b51"/>'+''.join(f'<g transform="translate({x} 510)"><circle cy="-28" r="13" fill="#3c4d39"/><path d="M-17 -10H17L24 50H-24Z" fill="#3c4d39"/></g>' for x in (230,300,370,800,870,940))+'<path d="M0 605Q400 570 800 610T1280 590" fill="none" stroke="#d4ad6c" stroke-width="8"/>'
india='<defs><linearGradient id="land" x2="1" y2="1"><stop stop-color="#4b9560"/><stop offset="1" stop-color="#245b3c"/></linearGradient></defs><rect width="1280" height="720" fill="#dce9d7"/><path d="M505 125L575 105 640 130 685 175 745 190 785 225 835 235 865 270 825 300 790 330 805 370 780 410 760 460 730 510 705 565 680 635 650 595 635 550 610 505 580 470 555 430 535 385 515 345 500 300 510 260 490 220 505 175Z" fill="url(#land)" stroke="#e8b75c" stroke-width="10"/><path d="M505 125L575 105 640 130 685 175 745 190 785 225 835 235 865 270 825 300 790 330 805 370 780 410 760 460 730 510 705 565 680 635 650 595 635 550 610 505 580 470 555 430 535 385 515 345 500 300 510 260 490 220 505 175Z" fill="none" stroke="#fff0c6" stroke-width="4" stroke-dasharray="12 9"/><path d="M560 175Q650 245 660 330T685 540" fill="none" stroke="#f0ad4b" stroke-width="8"/><path d="M875 240L930 215 960 245 930 275 885 270Z" fill="#4b9560" stroke="#e8b75c" stroke-width="6"/><circle cx="660" cy="330" r="16" fill="#f4c86c" stroke="#fff" stroke-width="6"/>'
scenes=''.join([scene("campus",campus),scene("army",army),scene("headquarters",headquarters),scene("battle",battle),scene("map",india),scene("defence",defenders)])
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
const beats=[["campus",0.05,4.63],["army",4.63,5.49],["headquarters",5.32,6.73],["battle",6.73,7.89],["map",7.89,9.72],["defence",9.72,10]];
beats.forEach(([id,a,b],i)=>{let e=document.getElementById(id);tl.set(e,{opacity:1},a);tl.to(e,{scale:1,duration:b-a,ease:"none"},a);if(i<4)tl.to(e,{opacity:0,duration:.12},b-.12);});
const words=__WORD_DATA__;
words.forEach(w=>{let e=document.getElementById(w.id);tl.set(e,{display:"block",opacity:0},w.start);tl.to(e,{opacity:1,duration:.04},w.start);tl.to(e,{opacity:0,duration:.04},Math.max(w.start,w.end-.04));tl.set(e,{display:"none"},w.end);});
tl.play(0);
</script></body></html>'''
doc=doc.replace("__SCENES__",scenes).replace("__WORDS__",word_html).replace("__WORD_DATA__",word_data)
out=ROOT/"motion-film/blocks/compositions/block-01.html";out.parent.mkdir(parents=True,exist_ok=True);out.write_text(doc,encoding="utf-8")
print(json.dumps({"result":"BUILT","word_tokens":len(words),"scene_beats":6,"duration":10,"resolution":"1280x720","fps":30,"audio":False}))
