#!/usr/bin/env python3
"""Build a 720p HyperFrames/GSAP/Three.js board composition from the source manifest."""
from __future__ import annotations
import html, json, re, shutil
from pathlib import Path

ROOT=Path(__file__).resolve().parents[4]
CHAPTER=ROOT/"production"/"sanskaroot-kids"/"chapter-03"
MANIFEST=json.loads((CHAPTER/"coverage-manifest.json").read_text(encoding="utf-8"))
TIMINGS=json.loads((CHAPTER/"audio"/"narration-timings.json").read_text(encoding="utf-8"))
SOURCE=(CHAPTER/"source.md").read_text(encoding="utf-8").splitlines()
OUT=CHAPTER/"renderer"
OUT.mkdir(parents=True,exist_ok=True)

def clean(raw):
    value=raw.strip()
    value=re.sub(r"^#{1,6}\s*","",value)
    value=re.sub(r"^[-*]\s+","",value)
    value=re.sub(r"^\d+\.\s+","",value)
    value=value.replace("**","").replace("*","").replace("`","")
    value=re.sub(r"\s+"," ",value)
    return value.strip()

boards={f"BRD-{i:03d}":[] for i in range(1,66)}
for item in MANIFEST["inventory"]:
    raw=item["text"]
    if raw.strip().startswith("|") and "---" in raw:
        continue
    for bid in item["board_ids"]:
        if bid in boards:
            boards[bid].append({"source_id":item["id"],"line":item["line"],"raw":raw,"text":clean(raw)})

# Distribute each VO duration across all visual boards mapped to that source unit.
durations={key:0.0 for key in boards}
for segment in TIMINGS["segments"]:
    ids=[x for x in segment.get("board_ids",[]) if x in boards]
    if not ids:
        continue
    share=float(segment["duration_seconds"])/len(ids)
    for bid in ids:
        durations[bid]+=share

# Any purely editorial/transition board receives a short visual hold.
for bid in boards:
    if durations[bid] <= 0.01:
        durations[bid]=2.0

# Keep the total visual duration aligned with the complete voice track.
target=float(TIMINGS["total_duration_seconds"])
current=sum(durations.values())
if current>0:
    scale=target/current
    durations={k:v*scale for k,v in durations.items()}

board_records=[]
cursor=0.0
for bid,items in boards.items():
    duration=max(0.65,durations[bid])
    board_records.append({"id":bid,"start":cursor,"duration":duration,"items":items})
    cursor+=duration

def render_items(items):
    if not items:
        return '<div class="quiet">A journey through India\'s economy</div>'
    table_rows=[]
    prose=[]
    for item in items:
        raw=item["raw"].strip()
        if raw.startswith("|"):
            cells=[x.strip() for x in raw.strip("|").split("|")]
            table_rows.append(cells)
        else:
            prose.append(item["text"])
    chunks=[]
    if prose:
        chunks.append('<div class="copy-stack">'+''.join(f'<p>{html.escape(x)}</p>' for x in prose)+'</div>')
    if table_rows:
        headers=table_rows[0]
        rows=table_rows[1:] if len(table_rows)>1 else []
        chunks.append('<div class="table-wrap"><table><thead><tr>'+''.join(f'<th>{html.escape(x)}</th>' for x in headers)+'</tr></thead><tbody>')
        for row in rows:
            chunks.append('<tr>'+''.join(f'<td>{html.escape(x)}</td>' for x in row)+'</tr>')
        chunks.append('</tbody></table></div>')
    return ''.join(chunks)

sections=[]
BOARDS_DIR=OUT/"boards"
BOARDS_DIR.mkdir(parents=True,exist_ok=True)
for stale_board in BOARDS_DIR.glob("BRD-*.html"):
    stale_board.unlink()
board_css="""
*{box-sizing:border-box}
#root{position:relative;width:1280px;height:720px;overflow:hidden;background:radial-gradient(ellipse at 78% 15%,#173b4c 0%,#0b1b2b 42%,#070d18 100%);padding:48px 72px 42px;display:flex;flex-direction:column}
#root:before{content:"";position:absolute;inset:0;background:linear-gradient(120deg,transparent 0 55%,#e4aa4420 55.2%,transparent 56%);pointer-events:none}
.eyebrow{font-size:15px;font-weight:800;letter-spacing:4px;color:#e6b85f;margin-bottom:15px}
h1{font-size:40px;line-height:1.12;margin:0;max-width:1120px;color:#fff7e8;font-weight:850;letter-spacing:-.8px;text-shadow:0 3px 20px #0008}
.accent{width:130px;height:5px;border-radius:6px;background:linear-gradient(90deg,#f2bd55,#29c6b3);margin:18px 0}
main{position:relative;z-index:1;flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;overflow:hidden}
.copy-stack{display:flex;flex-direction:column;gap:13px;max-height:100%;overflow:hidden}
.copy-stack p{margin:0;font-size:27px;line-height:1.32;color:#f1f4f4;font-weight:560;text-shadow:0 2px 12px #0008}
.copy-stack p:first-child{color:#ffe1a0}
.table-wrap{width:100%;max-height:100%;overflow:hidden;border:1px solid #ffffff28;border-radius:14px;background:#071521bb;box-shadow:0 16px 40px #0005}
table{width:100%;border-collapse:collapse;font-size:20px;line-height:1.25}
th{text-align:left;background:#d39a3c;color:#101b26;font-size:18px;padding:12px 13px;letter-spacing:.2px}
td{padding:11px 13px;border-bottom:1px solid #ffffff24;color:#f5f2e9;vertical-align:top}
tr:nth-child(even) td{background:#ffffff0b}
.footer{position:relative;z-index:2;display:flex;justify-content:space-between;margin-top:18px;padding-top:13px;border-top:1px solid #ffffff30;color:#9fb5c0;font-size:13px;font-weight:800;letter-spacing:2.5px}
.quiet{font-size:32px;color:#e8c47b}
"""
(BOARDS_DIR/"vendor").mkdir(parents=True,exist_ok=True)
gsap_source=OUT/"node_modules/gsap/dist/gsap.min.js"
assert gsap_source.is_file(), "Pinned GSAP dependency missing"
shutil.copy2(gsap_source,BOARDS_DIR/"vendor/gsap.min.js")
sections=[]
for index,board in enumerate(board_records):
    items=board["items"]
    title=next((x["text"] for x in items if x["raw"].lstrip().startswith("#")),"India's Economy")
    content=render_items(items)
    bid=board["id"]
    child=f"""<template>
<style>{board_css}</style>
<div id="root" data-composition-id="{bid}" data-width="1280" data-height="720">
<div class="eyebrow">SANSKAROOT KIDS • TOPIC 03 • BOARD {index+1:02d}/65</div>
<h1>{html.escape(title)}</h1><div class="accent"></div><main>{content}</main>
<div class="footer"><span>SECTORS OF THE INDIAN ECONOMY</span><span>{index+1:02d} / 65</span></div>
</div>
<script src="./vendor/gsap.min.js"></script>
<script>
const tl=gsap.timeline({{paused:true}});
tl.from("#root h1",{{opacity:0,y:24,duration:.62,ease:"power3.out"}},0);
tl.from("#root .accent",{{scaleX:0,transformOrigin:"left center",duration:.48,ease:"power2.out"}},.12);
tl.from("#root main",{{opacity:0,y:18,duration:.7,ease:"power2.out"}},.24);
window.__timelines=window.__timelines||{{}};
window.__timelines["{bid}"]=tl;
</script>
</template>"""
    (BOARDS_DIR/f"{bid}.html").write_text(child,encoding="utf-8")
    sections.append(f'<div class="board clip" id="{bid}" data-composition-id="{bid}" data-composition-src="./boards/{bid}.html" data-start="{board["start"]:.3f}" data-duration="{board["duration"]:.3f}" data-track-index="1" data-width="1280" data-height="720"></div>')


duration=sum(x["duration"] for x in board_records)
doc=f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sanskaroot Kids — Sectors of the Indian Economy</title>
<style>
*{{box-sizing:border-box}}html,body{{margin:0;width:100%;height:100%;overflow:hidden;background:#07111f;color:#f7f4ec;font-family:Inter,'Arial',sans-serif}}
#root{{position:relative;width:1280px;height:720px;overflow:hidden;background:radial-gradient(ellipse at 78% 15%,#173b4c 0%,#0b1b2b 42%,#070d18 100%);}}
#space{{position:absolute;inset:0;width:1280px;height:720px;opacity:.8}}
.board{{position:absolute;inset:0}}
</style></head>
<body><div id="root" data-composition-id="root" data-start="0" data-width="1280" data-height="720" data-duration="{duration:.3f}">
<canvas id="space"></canvas>{''.join(sections)}
<script src="./node_modules/gsap/dist/gsap.min.js"></script>
<script type="module">
import * as THREE from './node_modules/three/build/three.module.js';
const canvas=document.querySelector('#space');
const renderer=new THREE.WebGLRenderer({{canvas,alpha:true,antialias:true}});
renderer.setSize(1280,720);renderer.setPixelRatio(1);
const scene=new THREE.Scene();const camera=new THREE.PerspectiveCamera(55,1280/720,.1,100);camera.position.z=34;
const geometry=new THREE.BufferGeometry();const pts=[];
let seed=20261225;
const seeded=()=>{{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296}};
for(let i=0;i<700;i++)pts.push((seeded()-.5)*70,(seeded()-.5)*42,(seeded()-.5)*30);
geometry.setAttribute('position',new THREE.Float32BufferAttribute(pts,3));
const material=new THREE.PointsMaterial({{color:0x78cfc4,size:.075,transparent:true,opacity:.7}});
const stars=new THREE.Points(geometry,material);scene.add(stars);
const globe=new THREE.Mesh(new THREE.IcosahedronGeometry(7,2),new THREE.MeshBasicMaterial({{color:0xd9a84d,wireframe:true,transparent:true,opacity:.13}}));
globe.position.set(19,5,-5);scene.add(globe);
function renderScene(){{
 const t=window.__timelines?.root?.time()||0;
 stars.rotation.y=t*.035;globe.rotation.y=t*.11;globe.rotation.x=t*.025;
 renderer.render(scene,camera);
}}
window.__renderThreeScene=renderScene;
const rootTimeline=window.__timelines?.root;
if(rootTimeline){{rootTimeline.eventCallback('onUpdate',renderScene);rootTimeline.eventCallback('onStart',renderScene);}}
renderScene();
</script>
<script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
tl.to({{}},{{duration:{duration:.3f}}},0);
window.__timelines['root']=tl;
</script>
</div></body></html>"""
board_count=doc.count('class="board clip"')
assert "Math.random(" not in doc, "Non-deterministic Math.random() is forbidden"
assert "requestAnimationFrame(" not in doc, "Wall-clock requestAnimationFrame() is forbidden"
assert board_count == 65, f"Expected 65 board clips, found {board_count}"
assert len({x["id"] for x in board_records}) == 65, "Board IDs must be unique"
assert all(x["duration"] > 0 for x in board_records), "Every board must have a positive duration"
assert abs(duration-target) < 0.05, f"Board timeline {duration:.3f}s does not align to narration {target:.3f}s"
(OUT/"index.html").write_text(doc,encoding="utf-8")
(OUT/"board-timing.json").write_text(json.dumps({"width":1280,"height":720,"fps":30,"duration_seconds":duration,"boards":board_records},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
for board in board_records:
    bid=board["id"]
    child_text=(BOARDS_DIR/f"{bid}.html").read_text(encoding="utf-8")
    assert "<template>" in child_text, f"Missing template wrapper: {bid}"
    assert f'data-composition-id="{bid}"' in child_text, f"Child composition ID mismatch: {bid}"
    assert f'window.__timelines["{bid}"]' in child_text, f"Child GSAP timeline missing: {bid}"
    assert f'data-composition-id="{bid}"' in doc, f"Host composition ID missing: {bid}"
print("PREFLIGHT=PASS deterministic Three.js / GSAP parent + 65 matched child timelines / narration alignment")
print("HYPERFRAMES_CHILD_COMPOSITIONS=65/65 host IDs, templates, dimensions, tracks and child GSAP timelines")
print(f"BOARDS={len(board_records)}")
print(f"DURATION_SECONDS={duration:.3f}")
print(f"HTML={OUT/'index.html'}")
