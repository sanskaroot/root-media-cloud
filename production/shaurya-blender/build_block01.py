#!/usr/bin/env python3
"""Build a 10s silent, word-locked premium motion composition for Block 01."""
from pathlib import Path
import json, html
ROOT=Path(__file__).resolve().parents[2]
manifest=json.loads((ROOT/"production/shaurya-blender/block01-word-map.json").read_text(encoding="utf-8"))
words=manifest["words"]
assert len(words)==15 and manifest["duration_seconds"]==10

def scene(name, art):
    return f'<section class="scene" id="{name}"><svg viewBox="0 0 1280 720" role="img" aria-label="{name}">{art}</svg></section>'

campus = """<defs>
<linearGradient id="skyA" x2="0" y2="1"><stop stop-color="#c7e8dc"/><stop offset=".58" stop-color="#f4e5bd"/><stop offset="1" stop-color="#f7d6a0"/></linearGradient>
<linearGradient id="glassA" x2="1" y2="1"><stop stop-color="#9bcfc0"/><stop offset=".5" stop-color="#397b67"/><stop offset="1" stop-color="#174b3c"/></linearGradient>
<linearGradient id="stoneA" x2="0" y2="1"><stop stop-color="#fff9e9"/><stop offset="1" stop-color="#c6b58c"/></linearGradient>
<linearGradient id="goldA"><stop stop-color="#f7e2a0"/><stop offset=".5" stop-color="#c68c2f"/><stop offset="1" stop-color="#fff0b8"/></linearGradient>
<filter id="shadowA" x="-30%" y="-30%" width="160%" height="170%"><feGaussianBlur stdDeviation="14"/></filter></defs>
<rect width="1280" height="720" fill="url(#skyA)"/><circle cx="1030" cy="128" r="76" fill="#ffe6a1" opacity=".75"/><circle cx="1030" cy="128" r="112" fill="#ffe6a1" opacity=".18"/>
<path d="M0 410Q260 350 480 410T900 385T1280 390V720H0Z" fill="#a9c88c"/><path d="M0 515Q280 450 570 510T1280 470V720H0Z" fill="#548a58"/>
<path d="M0 645Q300 585 610 635T1280 600V720H0Z" fill="#285d43"/><path d="M70 670L640 495 1210 670" fill="none" stroke="#f3d48b" stroke-width="18" opacity=".8"/>
<ellipse cx="640" cy="570" rx="500" ry="56" fill="#244d3b" opacity=".24" filter="url(#shadowA)"/>
<g stroke="#b18a49" stroke-width="5">
<path d="M100 430L185 340H470L550 430V585H100Z" fill="url(#stoneA)"/><path d="M730 430L810 340H1095L1180 430V585H730Z" fill="url(#stoneA)"/>
<path d="M430 405L500 285H780L850 405V585H430Z" fill="#f8f0dc"/>
</g>
<g fill="url(#glassA)" stroke="#e9d29b" stroke-width="4">
<path d="M135 448H515V550H135Z"/><path d="M765 448H1145V550H765Z"/>
<path d="M470 420H810V555H470Z"/>
</g>
<g fill="#e9f4df" opacity=".95">
<rect x="155" y="465" width="25" height="70" rx="4"/><rect x="205" y="465" width="25" height="70" rx="4"/><rect x="255" y="465" width="25" height="70" rx="4"/><rect x="305" y="465" width="25" height="70" rx="4"/><rect x="355" y="465" width="25" height="70" rx="4"/><rect x="405" y="465" width="25" height="70" rx="4"/><rect x="455" y="465" width="25" height="70" rx="4"/>
<rect x="785" y="465" width="25" height="70" rx="4"/><rect x="835" y="465" width="25" height="70" rx="4"/><rect x="885" y="465" width="25" height="70" rx="4"/><rect x="935" y="465" width="25" height="70" rx="4"/><rect x="985" y="465" width="25" height="70" rx="4"/><rect x="1035" y="465" width="25" height="70" rx="4"/><rect x="1085" y="465" width="25" height="70" rx="4"/>
<rect x="495" y="438" width="25" height="100" rx="4"/><rect x="545" y="438" width="25" height="100" rx="4"/><rect x="595" y="438" width="25" height="100" rx="4"/><rect x="645" y="438" width="25" height="100" rx="4"/><rect x="695" y="438" width="25" height="100" rx="4"/><rect x="745" y="438" width="25" height="100" rx="4"/>
</g>
<path d="M445 405L500 285H780L835 405" fill="none" stroke="url(#goldA)" stroke-width="12"/>
<path d="M580 286V230H700V286" fill="#f4ead2" stroke="#b18a49" stroke-width="5"/><circle cx="640" cy="250" r="30" fill="#d9a447" opacity=".85"/><circle cx="640" cy="250" r="18" fill="#f9e7b1"/>
<g fill="#276b48"><circle cx="80" cy="510" r="58"/><circle cx="1200" cy="500" r="65"/><circle cx="70" cy="565" r="34"/><circle cx="1210" cy="570" r="38"/></g>
<g stroke="#e8c477" stroke-width="5" fill="none"><path d="M0 610Q320 555 640 610T1280 590"/><path d="M560 620Q640 580 720 620"/></g>"""

soldiers = ''.join(f"""
<g transform="translate({x} 490) scale({s})">
<ellipse cx="0" cy="158" rx="35" ry="9" fill="#183f32" opacity=".28"/>
<path d="M-18 40L-25 130M18 40L26 130" stroke="#214c39" stroke-width="17" stroke-linecap="round"/>
<path d="M-31 128L-42 144M25 128L39 144" stroke="#263f32" stroke-width="12" stroke-linecap="round"/>
<path d="M-37 -4Q-43 18 -34 58L-29 91H29L34 58Q43 18 37 -4Z" fill="#376b49" stroke="#d7b45e" stroke-width="3"/>
<path d="M-38 8L-62 56M38 8L62 56" stroke="#376b49" stroke-width="13" stroke-linecap="round"/>
<circle cy="-28" r="21" fill="#bd8b5a"/><path d="M-24 -34Q-20 -63 0 -62Q20 -63 24 -34Z" fill="#244b38" stroke="#d9b25b" stroke-width="3"/>
<path d="M-28 -42H28" stroke="#f1d27e" stroke-width="4"/>
</g>""" for x,s in [(230,.9),(390,1.08),(560,1.2),(740,1.2),(910,1.08),(1070,.9)])
army = """<defs><linearGradient id="armySky" x2="0" y2="1"><stop stop-color="#d7e8d8"/><stop offset="1" stop-color="#f2d8a7"/></linearGradient></defs>
<rect width="1280" height="720" fill="url(#armySky)"/><circle cx="640" cy="190" r="135" fill="#fff0c7" opacity=".7"/>
<path d="M0 440Q330 350 640 440T1280 420V720H0Z" fill="#87a96e"/><path d="M0 565Q320 500 640 555T1280 520V720H0Z" fill="#3e7650"/>
<path d="M0 0H1280V18H0Z" fill="#e7a64b"/><path d="M0 18H1280V30H0Z" fill="#fff6df"/><path d="M0 30H1280V42H0Z" fill="#3c8a5c"/>
<path d="M120 600Q640 480 1160 600" fill="none" stroke="#f7df9d" stroke-width="6" opacity=".8"/>""" + soldiers
headquarters = """<defs><linearGradient id="hqSky" x2="0" y2="1"><stop stop-color="#b9dcd2"/><stop offset="1" stop-color="#f4dfb6"/></linearGradient><linearGradient id="hqGlass" x2="1" y2="1"><stop stop-color="#a5d4c4"/><stop offset="1" stop-color="#1f604c"/></linearGradient></defs>
<rect width="1280" height="720" fill="url(#hqSky)"/><circle cx="1040" cy="150" r="80" fill="#ffe8a9" opacity=".7"/>
<path d="M0 540L1280 540V720H0Z" fill="#4b8054"/><path d="M140 560L280 270H1000L1140 560Z" fill="#f4ecd9" stroke="#b58b48" stroke-width="7"/>
<path d="M280 330H1000V545H280Z" fill="url(#hqGlass)" stroke="#f0d49a" stroke-width="8"/>
<path d="M590 270V200H690V270" fill="#f7edd5" stroke="#b58b48" stroke-width="6"/>
<circle cx="640" cy="236" r="28" fill="#d5a34e"/><circle cx="640" cy="236" r="17" fill="#fff0c2"/>
<path d="M320 365H960M320 430H960M320 495H960" stroke="#e8d4a4" stroke-width="8"/>
<g fill="#f2e9d3"><rect x="340" y="378" width="30" height="42" rx="4"/><rect x="402" y="378" width="30" height="42" rx="4"/><rect x="464" y="378" width="30" height="42" rx="4"/><rect x="526" y="378" width="30" height="42" rx="4"/><rect x="588" y="378" width="30" height="42" rx="4"/><rect x="650" y="378" width="30" height="42" rx="4"/><rect x="712" y="378" width="30" height="42" rx="4"/><rect x="774" y="378" width="30" height="42" rx="4"/><rect x="836" y="378" width="30" height="42" rx="4"/><rect x="898" y="378" width="30" height="42" rx="4"/></g>
<path d="M90 590H1190" stroke="#f0cf80" stroke-width="12"/><path d="M520 590L640 515 760 590" fill="none" stroke="#fff0c0" stroke-width="9"/>"""
battle = """<defs><linearGradient id="battleSky" x2="0" y2="1"><stop stop-color="#f3d5a0"/><stop offset=".6" stop-color="#e6b879"/><stop offset="1" stop-color="#b5a06e"/></linearGradient></defs>
<rect width="1280" height="720" fill="url(#battleSky)"/><circle cx="1010" cy="150" r="86" fill="#fff0c4" opacity=".7"/>
<path d="M0 430L180 345 340 420 510 310 710 420 890 340 1080 420 1280 335V720H0Z" fill="#a58b5d"/>
<path d="M0 540Q330 470 650 535T1280 505V720H0Z" fill="#667a4d"/><path d="M0 625Q360 565 720 620T1280 590V720H0Z" fill="#3f6947"/>
<g fill="#354d3b"><g transform="translate(180 510)"><circle cy="-26" r="13"/><path d="M-15 -10H15L21 47H-21Z"/></g><g transform="translate(272 524)"><circle cy="-26" r="13"/><path d="M-15 -10H15L21 47H-21Z"/></g><g transform="translate(364 538)"><circle cy="-26" r="13"/><path d="M-15 -10H15L21 47H-21Z"/></g><g transform="translate(456 510)"><circle cy="-26" r="13"/><path d="M-15 -10H15L21 47H-21Z"/></g><g transform="translate(548 524)"><circle cy="-26" r="13"/><path d="M-15 -10H15L21 47H-21Z"/></g><g transform="translate(640 538)"><circle cy="-26" r="13"/><path d="M-15 -10H15L21 47H-21Z"/></g><g transform="translate(732 510)"><circle cy="-26" r="13"/><path d="M-15 -10H15L21 47H-21Z"/></g><g transform="translate(824 524)"><circle cy="-26" r="13"/><path d="M-15 -10H15L21 47H-21Z"/></g><g transform="translate(916 538)"><circle cy="-26" r="13"/><path d="M-15 -10H15L21 47H-21Z"/></g><g transform="translate(1008 510)"><circle cy="-26" r="13"/><path d="M-15 -10H15L21 47H-21Z"/></g><g transform="translate(1100 524)"><circle cy="-26" r="13"/><path d="M-15 -10H15L21 47H-21Z"/></g></g>
<path d="M0 590Q300 550 600 590T1280 565" fill="none" stroke="#e4bf7b" stroke-width="7"/>"""
india = """<defs><linearGradient id="indiaFill" x2="1" y2="1"><stop stop-color="#65a96a"/><stop offset=".5" stop-color="#f4f0d8"/><stop offset="1" stop-color="#e6a34b"/></linearGradient></defs>
<rect width="1280" height="720" fill="#dcebe0"/><circle cx="650" cy="350" r="250" fill="#fff4d7" opacity=".7"/>
<path d="M505 120L575 98 640 125 690 165 748 184 785 220 840 238 865 270 825 300 790 330 805 370 780 410 760 460 730 510 705 565 680 635 650 595 635 550 610 505 580 470 555 430 535 385 515 345 500 300 510 260 490 220 505 175Z" fill="url(#indiaFill)" stroke="#c58d37" stroke-width="11" stroke-linejoin="round"/>
<path d="M505 120L575 98 640 125 690 165 748 184 785 220 840 238 865 270 825 300 790 330 805 370 780 410 760 460 730 510 705 565 680 635 650 595 635 550 610 505 580 470 555 430 535 385 515 345 500 300 510 260 490 220 505 175Z" fill="none" stroke="#fff9e7" stroke-width="5" stroke-dasharray="13 9"/>
<path d="M560 175Q650 245 660 330T685 540" fill="none" stroke="#e69a38" stroke-width="8" stroke-linecap="round"/>
<circle cx="660" cy="330" r="20" fill="#e9ae49" stroke="#fff" stroke-width="7"/>
<g fill="#2d7049"><circle cx="660" cy="330" r="7"/></g>
<path d="M875 240L930 215 960 245 930 275 885 270Z" fill="#6aa56d" stroke="#c58d37" stroke-width="5"/>"""
defence = """<defs><linearGradient id="defSky" x2="0" y2="1"><stop stop-color="#c6e4d5"/><stop offset="1" stop-color="#f4dfb5"/></linearGradient></defs>
<rect width="1280" height="720" fill="url(#defSky)"/><circle cx="640" cy="200" r="150" fill="#fff0c5" opacity=".6"/>
<path d="M0 490Q320 410 640 480T1280 450V720H0Z" fill="#77a76b"/><path d="M0 600Q320 520 640 590T1280 560V720H0Z" fill="#326b49"/>
<path d="M0 0H1280V16H0Z" fill="#e8a34b"/><path d="M0 16H1280V28H0Z" fill="#fff4df"/><path d="M0 28H1280V40H0Z" fill="#398558"/>""" + soldiers

scenes = "".join([scene("campus",campus),scene("army",army),scene("headquarters",headquarters),scene("battle",battle),scene("map",india),scene("defence",defence)])
word_html = "".join(f'<span class="word" id="{w["id"]}">{html.escape(w["normalized_hindi_suggestion"])}</span>' for w in words)
word_data = json.dumps([{"id":w["id"],"start":w["start_seconds"],"end":min(10,w["end_seconds"])} for w in words],ensure_ascii=False)
doc = """<!doctype html><html lang="hi"><head><meta charset="utf-8">
<script src="assets/gsap.min.js"></script><script src="assets/three.min.js"></script>
<style>
@font-face{font-family:Deva;src:url('assets/noto-sans-devanagari.woff2')}
*{box-sizing:border-box}html,body,#root{margin:0;width:1280px;height:720px;overflow:hidden;background:#dce9d8}
#root{position:relative;isolation:isolate;background:#dce9d8}
.scene{position:absolute;inset:0;opacity:0;transform:scale(1.075);filter:saturate(1.08)}svg{width:100%;height:100%}
.scene:after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.12),transparent 42%,rgba(17,62,43,.12));pointer-events:none}
#three-layer{position:absolute;inset:0;width:100%;height:100%;z-index:4;pointer-events:none;opacity:.92}
.eyebrow{position:absolute;z-index:8;left:58px;top:28px;padding:9px 16px;border:1px solid #fff7d9aa;border-radius:30px;background:#174b39d9;color:#fff3cf;font:700 14px/1.2 monospace;letter-spacing:.18em;box-shadow:0 8px 24px #214a3630}
.wordbar{position:absolute;z-index:10;left:54px;right:54px;bottom:34px;min-height:130px;padding:20px 30px 17px;border:1px solid #fff5d5a8;border-left:9px solid #e4a43d;border-radius:18px;background:linear-gradient(100deg,rgba(12,55,39,.96),rgba(20,75,53,.89) 62%,rgba(20,75,53,.12));box-shadow:0 18px 48px #173d2d45;backdrop-filter:blur(9px)}
.kicker{font:700 12px/1.2 monospace;letter-spacing:.22em;color:#f5d88c;margin-bottom:4px}
.word{display:none;opacity:0;font:900 68px/1.15 Deva,sans-serif;letter-spacing:.01em;color:#fff4d6;text-shadow:0 4px 16px #102c20a8,0 0 28px #f3c96a45}
.word.gold{color:#ffd36d}.word.saffron{color:#ffb35b}.word.ivory{color:#fff3d4}
.word.green{color:#9ce0b1}
.corner-line{position:absolute;z-index:7;right:58px;top:36px;width:150px;height:3px;background:linear-gradient(90deg,transparent,#e7b24f,#fff2ca);box-shadow:0 0 16px #f5d18a}
</style></head><body><div id="root" data-composition-id="shaurya-block-01" data-width="1280" data-height="720" data-fps="30" data-start="0" data-duration="10">
__SCENES__<canvas id="three-layer"></canvas><div class="eyebrow">SHAURYA BHAWAN <span style="color:#ffd36d">/</span> BLOCK 01</div><div class="corner-line"></div>
<div class="wordbar"><div class="kicker">BHARATIYA SENA · NAYA ADHYAY</div>__WORDS__</div></div>
<script>
const tl=gsap.timeline({paused:true});
window.__timelines=window.__timelines||{};window.__timelines["shaurya-block-01"]=tl;
const beats=[["campus",.05,4.63],["army",4.63,5.32],["headquarters",5.32,6.73],["battle",6.73,7.89],["map",7.89,9.72],["defence",9.72,10]];
beats.forEach(([id,a,b],i)=>{const e=document.getElementById(id);tl.set(e,{opacity:1},a);tl.fromTo(e,{scale:1.12,x:28,y:8},{scale:1,x:0,y:0,duration:Math.max(.25,b-a),ease:i===0?"power2.out":"power3.out"},a);if(i<beats.length-1)tl.to(e,{opacity:0,duration:.16,ease:"power1.in"},Math.max(a,b-.16));});
const data=__WORD_DATA__;
const palette=["gold","ivory","saffron","green","gold","ivory","saffron","green","gold","saffron","ivory","green","gold","ivory","saffron"];
data.forEach((w,i)=>{const e=document.getElementById(w.id);e.classList.add(palette[i]);const span=Math.max(.12,w.end-w.start);const enter=Math.min(.48,Math.max(.12,span*.62));tl.set(e,{display:"block",opacity:0,y:34,scale:.92,filter:"blur(7px)"},w.start);tl.to(e,{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:enter,ease:i===0?"power3.out":"power2.out"},w.start);tl.to(e,{opacity:0,y:-10,scale:1.025,duration:.09,ease:"power1.in"},Math.max(w.start,w.end-.09));tl.set(e,{display:"none"},w.end);});
/* Three.js hero element: luminous orbital rings and particles, animated by GSAP. */
const canvas=document.getElementById("three-layer");
if(window.THREE&&canvas){const renderer=new THREE.WebGLRenderer({canvas,alpha:true,antialias:true});renderer.setPixelRatio(1);renderer.setSize(1280,720,false);
const scene3=new THREE.Scene();const camera=new THREE.PerspectiveCamera(38,1280/720,.1,100);camera.position.set(0,0,10);
const group=new THREE.Group();group.position.set(3.15,1.05,0);scene3.add(group);
const goldMat=new THREE.MeshBasicMaterial({color:0xf4c96b,transparent:true,opacity:.82});
const ivoryMat=new THREE.MeshBasicMaterial({color:0xfff1c9,transparent:true,opacity:.62});
const ring1=new THREE.Mesh(new THREE.TorusGeometry(1.12,.018,8,100),goldMat);const ring2=new THREE.Mesh(new THREE.TorusGeometry(.82,.012,8,100),ivoryMat);ring2.rotation.x=.9;ring2.rotation.y=.55;group.add(ring1,ring2);
const hub=new THREE.Mesh(new THREE.SphereGeometry(.12,20,20),new THREE.MeshBasicMaterial({color:0xffe3a0}));group.add(hub);
const pts=[];for(let i=0;i<90;i++){const a=i*2.399,r=.55+(i%13)*.055;pts.push(Math.cos(a)*r,Math.sin(a)*r,(i%7-3)*.035);}
const geo=new THREE.BufferGeometry();geo.setAttribute("position",new THREE.Float32BufferAttribute(pts,3));const stars=new THREE.Points(geo,new THREE.PointsMaterial({color:0xffe3a0,size:.025,transparent:true,opacity:.8}));group.add(stars);
const state={turn:0,tilt:0,glow:0};tl.to(state,{turn:Math.PI*1.3,tilt:.42,glow:1,duration:9.8,ease:"none"},.05);
function drawThreeAtTimelineTime(){group.rotation.z=state.turn;group.rotation.x=state.tilt;group.scale.setScalar(.82+state.glow*.18);renderer.render(scene3,camera);}

}
/* HyperFrames seeks the paused GSAP master timeline for each captured frame. Render Three.js only from deterministic timeline updates, never wall-clock RAF. */
tl.eventCallback("onUpdate",()=>{if(typeof drawThreeAtTimelineTime==="function")drawThreeAtTimelineTime();});
tl.eventCallback("onStart",()=>{if(typeof drawThreeAtTimelineTime==="function")drawThreeAtTimelineTime();});
if(typeof drawThreeAtTimelineTime==="function")drawThreeAtTimelineTime();
tl.play(0);
</script></body></html>"""
doc=doc.replace("__SCENES__",scenes).replace("__WORDS__",word_html).replace("__WORD_DATA__",word_data)
out=ROOT/"motion-film/blocks/compositions/block-01.html"
out.parent.mkdir(parents=True,exist_ok=True);out.write_text(doc,encoding="utf-8")
print(json.dumps({"result":"BUILT","word_tokens":len(words),"scene_beats":len(manifest["visual_beats"]),"duration":10,"resolution":"1280x720","fps":30,"audio":False,"gsap":True,"three_js":"integrated: orbital 3D accent"},ensure_ascii=False))
