#!/usr/bin/env python3
"""Build Block 02: phrase-led coordination story, silent 720p HyperFrames composition."""
from pathlib import Path
import json, html
ROOT=Path(__file__).resolve().parents[2]
m=json.loads((ROOT/"production/shaurya-blender/block02-word-map.json").read_text(encoding="utf-8"))
assert m["duration_seconds"]==11 and len(m["phrases"])==2
phrases=m["phrases"]
def svg_scene(i, body):
 return f'<section class="scene" id="{i}"><svg viewBox="0 0 1280 720" aria-label="{i}">{body}</svg></section>'
network='''<defs><linearGradient id="nBg" x2="1" y2="1"><stop stop-color="#0d3c3c"/><stop offset=".55" stop-color="#17614e"/><stop offset="1" stop-color="#092c35"/></linearGradient><radialGradient id="nGlow"><stop stop-color="#b5e0bc" stop-opacity=".7"/><stop offset="1" stop-color="#b5e0bc" stop-opacity="0"/></radialGradient></defs>
<rect width="1280" height="720" fill="url(#nBg)"/><circle cx="930" cy="270" r="340" fill="url(#nGlow)"/>
<g stroke="#d6b66b" stroke-width="3" opacity=".58" fill="none"><path d="M190 210L390 145 590 230 820 130 1050 230 1130 440 880 520 630 420 390 530 190 400Z"/><path d="M190 210L630 420M390 145L880 520M590 230L1130 440M820 130L390 530"/></g>
<g fill="#f2d58a" stroke="#fff4d8" stroke-width="4"><circle cx="190" cy="210" r="13"/><circle cx="390" cy="145" r="16"/><circle cx="590" cy="230" r="12"/><circle cx="820" cy="130" r="17"/><circle cx="1050" cy="230" r="14"/><circle cx="1130" cy="440" r="12"/><circle cx="880" cy="520" r="16"/><circle cx="630" cy="420" r="19"/><circle cx="390" cy="530" r="13"/><circle cx="190" cy="400" r="12"/></g>
<circle cx="630" cy="420" r="62" fill="none" stroke="#f2d58a" stroke-width="3" opacity=".6"/><circle cx="630" cy="420" r="92" fill="none" stroke="#f2d58a" stroke-width="2" opacity=".3"/>'''
office='''<defs><linearGradient id="oSky" x2="0" y2="1"><stop stop-color="#d9e5df"/><stop offset="1" stop-color="#e8d7b7"/></linearGradient><linearGradient id="oGlass" x2="1" y2="1"><stop stop-color="#b7d1c5"/><stop offset="1" stop-color="#668e7d"/></linearGradient></defs>
<rect width="1280" height="720" fill="url(#oSky)"/><circle cx="1030" cy="145" r="95" fill="#fff0c9" opacity=".7"/>
<path d="M0 510Q320 455 640 510T1280 485V720H0Z" fill="#8caa83"/><path d="M0 620Q320 575 640 615T1280 585V720H0Z" fill="#55785e"/>
<g stroke="#b18b56" stroke-width="5"><path d="M90 500V260L310 205 530 260V500Z" fill="#f4ead8"/><path d="M570 500V210L800 155 1030 210V500Z" fill="#eee4d1"/><path d="M950 500V300L1110 260 1270 300V500Z" fill="#e9e0cf"/></g>
<g fill="url(#oGlass)" stroke="#f5ead4" stroke-width="4"><path d="M125 285H495V465H125Z"/><path d="M605 235H995V465H605Z"/><path d="M980 320H1240V465H980Z"/></g>
<g stroke="#e9d8b8" stroke-width="7"><path d="M125 345H495M125 405H495M605 305H995M605 375H995M980 375H1240"/></g>
<path d="M0 510H1280" stroke="#d3b06b" stroke-width="8"/>'''
separated='''<defs><linearGradient id="sBg" x2="0" y2="1"><stop stop-color="#b9cbd0"/><stop offset="1" stop-color="#e3e6dd"/></linearGradient></defs>
<rect width="1280" height="720" fill="url(#sBg)"/><circle cx="1040" cy="130" r="80" fill="#fff0cb" opacity=".7"/>
<path d="M0 520Q330 465 640 520T1280 490V720H0Z" fill="#829b8b"/>
<g stroke="#72858a" stroke-width="5"><path d="M70 500V275L230 230 390 275V500Z" fill="#e4e5dd"/><path d="M470 500V210L650 160 830 210V500Z" fill="#d9e2df"/><path d="M900 500V285L1060 240 1220 285V500Z" fill="#e8e5d9"/></g>
<g fill="#73989a" stroke="#f1eee4" stroke-width="4"><path d="M100 300H360V455H100Z"/><path d="M510 245H790V455H510Z"/><path d="M940 310H1180V455H940Z"/></g>
<g stroke="#d89e45" stroke-width="6" fill="none" stroke-dasharray="13 11"><path d="M230 365Q430 110 650 325T1060 365"/><path d="M230 365Q650 600 1060 365"/><path d="M650 325Q820 120 1060 365"/></g>
<g fill="#d99c3d" stroke="#fff1cc" stroke-width="5"><circle cx="230" cy="365" r="14"/><circle cx="650" cy="325" r="14"/><circle cx="1060" cy="365" r="14"/></g>'''
cards=''.join(f'<div class="phrase" id="{p["id"]}"><div class="tag">{("NATIONAL SECURITY · DECISION NETWORK" if i==0 else "COORDINATION · THE CHALLENGE")}</div><div class="sentence">{html.escape(p["text"])}</div></div>' for i,p in enumerate(phrases))
data=json.dumps([{"id":p["id"],"start":p["start_seconds"]-10,"end":p["end_seconds"]-10} for p in phrases],ensure_ascii=False)
doc='''<!doctype html><html lang="hi"><head><meta charset="utf-8"><script src="assets/gsap.min.js"></script><script src="assets/three.min.js"></script>
<style>
@font-face{font-family:Deva;src:url('assets/noto-sans-devanagari.woff2')}
*{box-sizing:border-box}html,body,#root{margin:0;width:1280px;height:720px;overflow:hidden}#root{position:relative;isolation:isolate;background:#103d3b}
.scene{position:absolute;inset:0;opacity:0;transform:scale(1.045)}svg{width:100%;height:100%}
#three-layer{position:absolute;inset:0;width:1280px;height:720px;z-index:4;pointer-events:none}
.eyebrow{position:absolute;z-index:8;left:56px;top:30px;padding:10px 17px;border-radius:5px;background:#102f35dd;color:#f8e9c7;border-left:5px solid #d8ad5c;font:700 14px monospace;letter-spacing:.17em}
.phrasebar{position:absolute;z-index:10;left:56px;right:56px;bottom:42px;min-height:180px;padding:22px 34px 24px;border-radius:12px 12px 12px 2px;background:linear-gradient(105deg,rgba(8,37,43,.96),rgba(19,62,62,.91));border:1px solid rgba(245,226,184,.65);border-top:4px solid #d6ae62;box-shadow:0 18px 52px rgba(8,28,33,.34)}
.tag{font:700 12px monospace;letter-spacing:.2em;color:#e6c57d;margin-bottom:9px}
.phrase{display:none;opacity:0}.sentence{font:800 43px/1.35 Deva,sans-serif;color:#fff5df;letter-spacing:.005em;text-shadow:0 2px 9px #102b2c88;max-width:1080px}
.phrase:nth-child(2) .sentence{color:#f4eddd}
</style></head><body><div id="root" data-composition-id="shaurya-block-02" data-width="1280" data-height="720" data-fps="30" data-start="0" data-duration="11">
__SCENES__<canvas id="three-layer"></canvas><div class="eyebrow">SHAURYA BHAWAN <span style="color:#e6c57d">/</span> BLOCK 02</div><div class="phrasebar">__CARDS__</div></div>
<script>
const tl=gsap.timeline({paused:true});window.__timelines=window.__timelines||{};window.__timelines["shaurya-block-02"]=tl;
const beats=[["network",0,3.2],["offices",3.2,6.4],["separated",6.4,10]];
beats.forEach(([id,a,b],i)=>{const e=document.getElementById(id);tl.set(e,{opacity:1},a);tl.fromTo(e,{scale:1.07,x:i===1?-18:18,y:7},{scale:1,x:0,y:0,duration:b-a,ease:"power2.out"},a);if(i<2)tl.to(e,{opacity:0,duration:.22},b-.22);});
const phrases=__PHRASES__;
phrases.forEach((p,i)=>{const e=document.getElementById(p.id);tl.set(e,{display:"block",opacity:0,y:34,filter:"blur(8px)"},p.start);tl.to(e,{opacity:1,y:0,filter:"blur(0px)",duration:.72,ease:"power3.out"},p.start);tl.to(e,{y:0,scale:1,duration:Math.max(.2,p.end-p.start-.95),ease:"none"},p.start+.72);tl.to(e,{opacity:0,y:-16,filter:"blur(4px)",duration:.42,ease:"power2.in"},Math.max(p.start+.8,p.end-.42));tl.set(e,{display:"none"},p.end);});
/* Purposeful Three.js coordination graph. GSAP owns state; render is deterministic on timeline updates. */
const canvas=document.getElementById("three-layer");let draw=null;
if(window.THREE){const renderer=new THREE.WebGLRenderer({canvas,alpha:true,antialias:true});renderer.setPixelRatio(1);renderer.setSize(1280,720,false);
const scene=new THREE.Scene(),camera=new THREE.PerspectiveCamera(40,1280/720,.1,100);camera.position.z=10;
const group=new THREE.Group();group.position.set(2.8,1.0,0);scene.add(group);
const pts=[[-2.6,-.6,0],[-1.35,1.05,0],[-.2,-.25,0],[1.2,1.1,0],[2.5,-.5,0],[.9,-1.2,0],[-1.5,-1.25,0]];
const mat=new THREE.MeshBasicMaterial({color:0xe4bd70});const nodes=[];
pts.forEach((p,i)=>{const n=new THREE.Mesh(new THREE.SphereGeometry(i===2?.13:.085,18,18),mat);n.position.set(...p);group.add(n);nodes.push(n);});
const links=[[0,1],[1,2],[2,3],[3,4],[4,5],[5,2],[2,6],[6,0],[1,5],[3,5]];
links.forEach(([a,b])=>{const g=new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(...pts[a]),new THREE.Vector3(...pts[b])]);group.add(new THREE.Line(g,new THREE.LineBasicMaterial({color:0xc8d6b9,transparent:true,opacity:.55})));});
const state={rot:0,pulse:0};tl.to(state,{rot:.28,pulse:1,duration:10.8,ease:"none"},0);
draw=()=>{group.rotation.z=state.rot;nodes.forEach((n,i)=>n.scale.setScalar(.85+.15*Math.sin(state.pulse*5+i)));renderer.render(scene,camera);};
}
tl.eventCallback("onUpdate",()=>{if(draw)draw();});tl.eventCallback("onStart",()=>{if(draw)draw();});if(draw)draw();tl.play(0);
</script></div></body></html>''';
doc=doc.replace("__SCENES__",svg_scene("network",network)+svg_scene("offices",office)+svg_scene("separated",separated)).replace("__CARDS__",cards).replace("__PHRASES__",data)
out=ROOT/"motion-film/blocks/compositions/block-02.html";out.parent.mkdir(parents=True,exist_ok=True);out.write_text(doc,encoding="utf-8")
print(json.dumps({"result":"BUILT","phrases":len(phrases),"visual_beats":3,"duration_seconds":11,"resolution":"1280x720","fps":30,"silent":True,"gsap":True,"three_js":"coordination graph"},ensure_ascii=False))
