#!/usr/bin/env python3
"""Render the registered 27-block Shaurya Bhawan film without speech captions."""
from __future__ import annotations
import argparse, hashlib, json, math, os, shutil, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / "motion-film/blocks/shot-list.json"
OUT = ROOT / "output"
COMPS = ROOT / "motion-film/blocks/compositions"
FPS = 30
W, H = 1920, 1080
HANDLE = 0.6
BLENDER_BLOCKS = {3, 4, 17, 26}

HINDI = {
 1:"एक नया अध्याय",2:"निर्णय और समन्वय",3:"नया मुख्यालय",4:"विशिष्ट वास्तुशिल्प",5:"एक समन्वित केंद्र",
 6:"पहले का बिखरा ढाँचा",7:"एकीकरण का महत्व",8:"भारत से दिल्ली",9:"दिल्ली कैंटोनमेंट",
 10:"एक महत्वपूर्ण बदलाव",11:"परिसर का विस्तार",12:"मुख्य भवन की ओर",13:"पूर्व और पश्चिम विंग",
 14:"केंद्रीय वृत्ताकार प्रेरणा",15:"मानवीय पैमाने पर वास्तुकला",16:"चालीस एकड़",17:"आठ मंज़िलें",
 18:"लगभग 5,500 कर्मियों की क्षमता",19:"जुड़े हुए विंग",20:"लोगों के लिए निर्मित",
 21:"स्मार्ट और हरित प्रणालियाँ",22:"संसाधनों का जिम्मेदार उपयोग",23:"संस्था की असली शक्ति उसके लोग",
 24:"एक छत के नीचे निदेशालय",25:"समन्वय और साझा उद्देश्य",26:"सेवा का आधुनिक अध्याय",27:"शौर्य को नमन"
}

def run(cmd, **kw):
    subprocess.run(cmd, check=True, **kw)

def probe(path):
    raw=subprocess.check_output(["ffprobe","-v","error","-show_entries",
      "format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate,pix_fmt,sample_aspect_ratio,time_base,start_time,duration",
      "-of","json",str(path)],text=True)
    return json.loads(raw)

def sha(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def esc(s):
    return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"',"&quot;")

def editorial_markup(text):
    # Kinetic typography is authored as readable word groups, not subtitles.
    words = esc(text).split()
    return " ".join(f'<span class="word word-{i % 3}">{word}</span>' for i, word in enumerate(words))

def svg_for(n, title, visual):
    # Original vector plates. The GSAP camera/layer choreography makes every plate an evolving shot.
    base = {
      "radial": '<g class="hero"><circle class="ring r1" cx="960" cy="510" r="245"/><circle class="ring r2" cx="960" cy="510" r="185"/><circle class="ring r3" cx="960" cy="510" r="125"/><g class="spokes">'+''.join(f'<path d="M960 220 L960 800" transform="rotate({i*15} 960 510)"/>' for i in range(24))+'</g><circle class="core" cx="960" cy="510" r="52"/></g>',
      "network": '<g class="network">'+''.join(f'<path class="link" d="M960 510 L{x} {y}"/><circle class="node" cx="{x}" cy="{y}" r="24"/>' for x,y in [(300,260),(520,180),(1420,220),(1640,430),(1400,800),(1050,870),(510,760),(240,560)])+'<circle class="hub" cx="960" cy="510" r="88"/></g>',
      "map": '<path class="land" d="M750 150 L920 190 1020 270 1150 320 1200 430 1140 520 1080 630 990 790 920 900 850 790 800 680 740 590 680 500 700 400 760 320 730 230Z"/><path class="route" d="M820 320 Q930 400 960 510 T1100 680"/><circle class="pin" cx="1100" cy="680" r="24"/>',
      "campus": '<g class="campus"><path class="wing" d="M480 480 L780 300 L930 380 L630 560Z"/><path class="wing wing2" d="M990 380 L1140 300 L1440 480 L1290 560Z"/><path class="core" d="M850 350 L1070 350 L1070 690 L850 690Z"/><path class="base" d="M480 560 L850 700 L1070 700 L1440 560 L1440 640 L1070 790 L850 790 L480 640Z"/></g>',
      "floors": '<g class="floors">'+''.join(f'<path class="floor" d="M650 {760-i*62} L960 {640-i*62} L1270 {760-i*62} L960 {880-i*62}Z"/>' for i in range(8))+'</g>',
      "particles": ''.join(f'<circle class="particle" cx="{x}" cy="{y}" r="{4+(i%4)*2}"/>' for i,(x,y) in enumerate([(300+(i*137)%1320,180+(i*83)%700) for i in range(160)])),
      "green": '<g class="green"><circle class="orbit" cx="960" cy="510" r="320"/><path class="flow" d="M400 510 C600 170 1320 170 1520 510 C1320 850 600 850 400 510"/><path class="leaf" d="M960 330 C1170 390 1170 630 960 690 C750 630 750 390 960 330Z"/></g>'
    }
    if n in (1,27,14): return base["radial"]
    if n in (2,5,6,7,18,23,24,25): return base["network"] + base["particles"]
    if n in (8,9,16): return base["map"]
    if n in (3,4,10,11,12,13,15,19,20,26): return base["campus"]
    if n==17: return base["floors"]
    return base["green"]

def composition(block, duration, outpath):
    n,start,end,title,visual,camera,engine,transition=block
    dur=duration
    artwork=svg_for(n,title,visual)
    safe=editorial_markup(HINDI.get(n,title))
    # Unique choreography per block: distinct camera vector, timing, layer choreography and accents.
    dx=((n*37)%120)-60; dy=((n*23)%90)-45
    spin= (1 if n%2 else -1) * (8 + (n%5)*5)
    scale=1.06 + (n%4)*0.018
    html=f'''<!doctype html><html lang="hi"><head><meta charset="utf-8">
<meta name="viewport" content="width=1920,height=1080,initial-scale=1">
<script src="../../node_modules/gsap/dist/gsap.min.js"></script>
<style>
@font-face{{font-family:'Noto Sans Devanagari';src:url('../../capture/assets/fonts/noto-sans-devanagari.woff2') format('woff2');font-style:normal;font-weight:100 900;font-display:block}}
*{{box-sizing:border-box}}html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:#081321}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;background:radial-gradient(ellipse at 50% 44%,#172b22 0%,#0a1713 48%,#030807 100%);color:#f6eedf}}
.field{{position:absolute;inset:-10%;background:repeating-linear-gradient(0deg,transparent 0 79px,rgba(145,180,197,.08) 80px),repeating-linear-gradient(90deg,transparent 0 79px,rgba(145,180,197,.08) 80px);mask-image:radial-gradient(ellipse,black,transparent 75%);opacity:.32}}
.haze{{position:absolute;width:1000px;height:1000px;left:460px;top:20px;border-radius:50%;background:radial-gradient(circle,rgba(196,151,66,.13),transparent 68%);filter:blur(24px)}}
.saffron-haze{{left:980px;top:260px;width:760px;height:760px;background:radial-gradient(circle,rgba(194,91,38,.11),transparent 68%)}}
.stage{{position:absolute;inset:0;transform-origin:50% 50%}}
svg{{position:absolute;inset:0;width:100%;height:100%;overflow:visible}}
.ring,.orbit{{fill:none;stroke:#b5a05d;stroke-width:3;stroke-opacity:.76}}.r2{{stroke-dasharray:10 14;stroke:#6f956c}}.r3{{stroke:#e6c56e;stroke-width:2}}
.spokes path{{stroke:#6e9275;stroke-width:2;stroke-opacity:.38}}.core,.hub{{fill:#b99443;stroke:#e9d28d;stroke-width:3}}
.node{{fill:#14291f;stroke:#c7a64e;stroke-width:4}}.link,.route,.flow{{fill:none;stroke:#c9a84e;stroke-width:6;stroke-dasharray:1400;stroke-dashoffset:1400;stroke-linecap:round}}
.land{{fill:#1c3529;stroke:#c4a24a;stroke-width:5;filter:drop-shadow(0 30px 24px #0008)}}.pin{{fill:#c46b37;stroke:#f2d98e;stroke-width:5}}
.wing{{fill:#294333;stroke:#c4a24a;stroke-width:5}}.wing2{{fill:#1b3024}}.base{{fill:#14251c;stroke:#78916c;stroke-width:4}}
.floor{{fill:#20392b;stroke:#d4b253;stroke-width:4;opacity:.94}}
.particle{{fill:#d7b65e;opacity:.58}}.leaf{{fill:#31583b;stroke:#c8a64b;stroke-width:6}}
.editorial{{position:absolute;left:128px;bottom:104px;z-index:5;max-width:1420px;padding:24px 30px 26px 34px;border-left:5px solid #c99d43;background:linear-gradient(90deg,rgba(4,12,8,.76),rgba(4,12,8,.34),transparent);text-shadow:0 4px 24px #000}}
.eyebrow{{display:block;margin-bottom:12px;font:600 17px monospace;letter-spacing:.32em;color:#d8b95e}}
.title-line{{font:800 52px/1.35 'Noto Sans Devanagari',sans-serif;letter-spacing:.01em;color:#f5f0df}}
.word{{display:inline-block;margin-right:.2em;white-space:nowrap}}.word-0{{color:#e7a15b}}.word-1{{color:#e7cb70}}.word-2{{color:#b2c69a}}
.accent-rule{{display:block;width:220px;height:3px;margin-top:17px;background:linear-gradient(90deg,#d58b43,#e4c65d,#6c9567);transform-origin:left center}}
.index{{position:absolute;right:130px;top:90px;font:600 20px monospace;letter-spacing:.28em;color:#d9b85d}}
.horizon{{position:absolute;left:8%;right:8%;bottom:80px;height:2px;background:linear-gradient(90deg,transparent,#6f986d,#d8b650,#d58b43,transparent);transform-origin:center}}
</style></head><body><div id="root" data-composition-id="b{n:02d}" data-width="1920" data-height="1080" data-fps="30" data-start="0" data-duration="{dur:.6f}">
<div class="field"></div><div class="haze"></div><div class="haze saffron-haze"></div><div class="stage"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Shaurya Bhawan conceptual motion artwork">{artwork}</svg></div>
<div class="editorial"><span class="eyebrow">SHAURYA BHAWAN / {n:02d}</span><div class="title-line">{safe}</div><span class="accent-rule"></span></div><div class="index">SHAURYA BHAWAN / {n:02d}</div><div class="horizon"></div></div>
<script>
const tl=gsap.timeline({{paused:true}});
tl.fromTo('.stage',{{scale:1.24,x:{-dx*2},y:{-dy*2},rotation:{-spin}}},{{scale:{scale:.4f},x:{dx},y:{dy},rotation:{spin},duration:{dur:.4f},ease:'power1.inOut'}},0);
tl.fromTo('.ring',{{rotation:-35,transformOrigin:'50% 50%',scale:.65,opacity:0}},{{rotation:325,scale:1,opacity:1,duration:{dur:.4f},ease:'none'}},0);
tl.fromTo('.node',{{scale:0,opacity:0,transformOrigin:'50% 50%'}},{{scale:1,opacity:1,stagger:0.045,duration:.55,ease:'back.out(1.7)'}},.25);
tl.fromTo('.link,.route,.flow',{{strokeDashoffset:1400}},{{strokeDashoffset:0,stagger:.04,duration:1.8,ease:'power2.inOut'}},.45);
tl.fromTo('.particle',{{y:90,opacity:0,scale:.2}},{{y:-90,opacity:.75,scale:1,stagger:.006,duration:1.5,yoyo:true,repeat:1,ease:'sine.inOut'}},.5);
tl.fromTo('.eyebrow',{{y:18,opacity:0,letterSpacing:'.55em'}},{{y:0,opacity:1,letterSpacing:'.32em',duration:.65,ease:'power2.out'}},.35);
tl.fromTo('.word',{{y:42,opacity:0,filter:'blur(8px)',scale:.97}},{{y:0,opacity:1,filter:'blur(0px)',scale:1,stagger:.12,duration:.72,ease:'power3.out'}},.52);
tl.fromTo('.accent-rule',{{scaleX:0,opacity:0}},{{scaleX:1,opacity:1,duration:.85,ease:'power2.inOut'}},1.05);
tl.fromTo('.horizon',{{scaleX:0,opacity:0}},{{scaleX:1,opacity:1,duration:1.2,ease:'power2.inOut'}},.7);
tl.to('.haze',{{x:120,y:-65,scale:1.35,opacity:.7,duration:{dur*.8:.4f},ease:'sine.inOut'}},.1);
window.__timelines=window.__timelines||{{}};window.__timelines['b{n:02d}']=tl;
</script></body></html>'''
    outpath.write_text(html,encoding="utf-8")

def blender_script(block, duration, outdir):
    # A real procedural 3D concept model; no claim of exact Shaurya Bhawan geometry.
    script=outdir/f"blender_block_{block[0]:02d}.py"
    n=block[0]
    script.write_text(r'''import bpy, math, sys
from mathutils import Vector
args=sys.argv[sys.argv.index("--")+1:]
out=args[0]; frames=int(args[1]); block=int(args[2])
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
scene.render.engine="BLENDER_EEVEE_NEXT" if bpy.app.version >= (4,2,0) else "BLENDER_EEVEE"
if hasattr(scene,"eevee") and hasattr(scene.eevee,"taa_render_samples"):
 scene.eevee.taa_render_samples=16
scene.render.resolution_x=1920; scene.render.resolution_y=1080; scene.render.resolution_percentage=100
scene.render.fps=30; scene.frame_start=1; scene.frame_end=frames
scene.render.image_settings.file_format="PNG"; scene.render.image_settings.color_mode="RGB"
scene.render.image_settings.color_depth="8"
scene.world.color=(0.018,0.028,0.045)
def mat(name,color,metal=0.0,rough=.35,emission=0.0):
 m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
 bs=m.node_tree.nodes.get("Principled BSDF"); bs.inputs["Base Color"].default_value=(*color,1)
 bs.inputs["Metallic"].default_value=metal; bs.inputs["Roughness"].default_value=rough
 if emission:
  bs.inputs["Emission Color"].default_value=(*color,1); bs.inputs["Emission Strength"].default_value=emission
 return m
navy=mat("Midnight forest alloy",(.012,.035,.022),.72,.3)
gold=mat("Muted saffron antique gold",(.62,.40,.12),.72,.28,.10)
glass=mat("Deep green architectural glass",(.035,.12,.075),.42,.24)
stone=mat("Dark warm limestone",(.20,.24,.17),.18,.5)
def cube(name,loc,scale,material,bevel=.06):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.dimensions=scale
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(material)
 if bevel:
  mod=o.modifiers.new("Machined edge","BEVEL"); mod.width=bevel; mod.segments=3
  o.modifiers.new("Weighted corner normals","WEIGHTED_NORMAL")
 return o
def cyl(name,loc,radius,depth,material,vertices=96):
 bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=radius,depth=depth,location=loc); o=bpy.context.object;o.name=name;o.data.materials.append(material)
 bevel=o.modifiers.new("Soft precision edge","BEVEL");bevel.width=.035;bevel.segments=3
 return o
# ground and campus platform
cube("Floating site plinth",(0,0,-.55),(19,12,.7),navy,.18)
for x in range(-8,9,2): cube("Landscape inlay",(x,-4,-.16),(.025,7,.025),gold,0)
# twin conceptual wings with layered floors
for side in (-1,1):
 for floor in range(4):
  z=.15+floor*.72
  b=cube("East West wing", (side*3.4,0,z),(5.2,3.3,.56),glass if floor%2 else stone,.08)
  b.rotation_euler[2]=side*.045
  cube("Gold fascia",(side*3.4,-1.68,z+.27),(5.22,.045,.045),gold,.01)
# central circular core and radial crown
core=cyl("Central circular core",(0,0,1.55),1.35,3.9,gold)
for k in range(24):
 a=2*math.pi*k/24
 bpy.ops.mesh.primitive_cube_add(size=1,location=(1.65*math.cos(a),1.65*math.sin(a),3.65))
 s=bpy.context.object;s.name="Radial canopy fin";s.dimensions=(.11,.8,.13);s.rotation_euler[2]=a;s.data.materials.append(gold)
# eight illuminated vertical bands on tower motif
for k in range(8):
 z=.25+k*.52
 cube("Eight-storey concept band",(0,0,z),(2.55,2.55,.035),gold,.01)
# abstract trees
for x in (-7,-5,5,7):
 for y in (-3,3):
  cyl("Landscape trunk",(x,y,.2),.08,1.0,stone,12)
  bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.65,location=(x,y,.95))
  bpy.context.object.data.materials.append(mat("Canopy green",(.12,.28,.22),.05,.7))
# lighting
def area(name,loc,power,size,color,target=(0,0,0)):
 bpy.ops.object.light_add(type="AREA",location=loc); l=bpy.context.object;l.name=name;l.data.energy=power;l.data.shape="DISK";l.data.size=size;l.data.color=color;l.rotation_euler=(Vector(target)-l.location).to_track_quat("-Z","Y").to_euler()
area("Warm key", (2,-7,10),2600,8,(1,.78,.48))
area("Cool rim",(-8,4,7),2100,7,(.35,.62,1))
area("Top softbox",(3,6,11),1800,6,(1,.9,.72))
# camera orbit, smooth and deterministic
bpy.ops.object.camera_add(location=(14,-19,11)); cam=bpy.context.object;scene.camera=cam;cam.data.lens=42
def aim(frame,angle,radius=23,height=11):
 cam.location=(radius*math.cos(angle),radius*math.sin(angle),height)
 cam.rotation_euler=(Vector((0,0,1.0))-cam.location).to_track_quat("-Z","Y").to_euler()
 cam.keyframe_insert(data_path="location",frame=frame);cam.keyframe_insert(data_path="rotation_euler",frame=frame)
aim(1,-.85);aim(frames*.52,.1);aim(frames,1.0)
scene.view_settings.view_transform="AgX"
scene.render.filepath=out+"/frame_"
scene.camera.data.dof.use_dof=True;scene.camera.data.dof.focus_distance=22;scene.camera.data.dof.aperture_fstop=8
scene.render.image_settings.color_mode="RGB"
bpy.ops.render.render(animation=True)
''',encoding="utf-8")
    return script

def encode_png_sequence(folder, outfile, duration):
    run(["ffmpeg","-hide_banner","-y","-framerate",str(FPS),"-i",str(folder/"frame_%04d.png"),
         "-t",f"{duration:.6f}","-an","-vf","scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p",
         "-c:v","libx264","-preset","veryfast","-crf","18","-r",str(FPS),"-fps_mode","cfr",
         "-video_track_timescale","90000",str(outfile)],stdout=subprocess.PIPE,stderr=subprocess.PIPE)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--mode",choices=["build","build-one","render-one","validate","benchmark"],default="build")
    ap.add_argument("--block-index",type=int,help="Render exactly this one block (1..27); required for render-one")
    ap.add_argument("--use-blender",action="store_true",help="Use Blender for the benchmark-approved 3D subset")
    args=ap.parse_args()
    plan=json.loads(PLAN.read_text(encoding="utf-8"))
    blocks=plan["blocks"]
    if len(blocks)!=27: raise SystemExit(f"Expected 27 blocks, got {len(blocks)}")
    if abs(float(plan["source_duration_seconds"])-268.458667)>.01: raise SystemExit("Unexpected source duration in registered plan")
    OUT.mkdir(exist_ok=True); COMPS.mkdir(parents=True,exist_ok=True)
    durations=[]
    for b in blocks:
        nominal=float(b[2])-float(b[1])
        # The last shot ends exactly at the immutable narration duration.
        # Earlier shots retain a 0.6s outgoing handle for xfade.
        if b[0] == len(blocks):
            nominal=float(plan["source_duration_seconds"])-float(b[1])
        if nominal <= 0:
            raise SystemExit(f"Block {b[0]} has a non-positive duration after narration reconciliation")
        durations.append(nominal+(HANDLE if b[0]<len(blocks) else 0))
    reconciled=sum(durations)-(len(blocks)-1)*HANDLE
    if abs(reconciled-float(plan["source_duration_seconds"]))>.01:
        raise SystemExit(f"Block timing does not reconcile to narration: {reconciled:.6f}s")
    if args.mode=="build-one" and (args.block_index is None or not 1 <= args.block_index <= 27):
        raise SystemExit("--block-index 1..27 is required for build-one")
    selected_blocks = blocks if args.block_index is None else [b for b in blocks if b[0]==args.block_index]
    if args.mode=="build-one":
        for b in selected_blocks:
            composition(b,durations[b[0]-1],COMPS/f"block-{b[0]:02d}.html")
    elif args.mode=="build":
        for b,d in zip(blocks,durations):
            composition(b,d,COMPS/f"block-{b[0]:02d}.html")
    if args.mode in ("build","build-one"):
        entry_index = args.block_index or 1
        root_html=(COMPS/f"block-{entry_index:02d}.html").read_text(encoding="utf-8")
        root_html=root_html.replace("../../node_modules/gsap/dist/gsap.min.js",
                                    "./node_modules/gsap/dist/gsap.min.js",1)
        root_html=root_html.replace("../../capture/assets/fonts/noto-sans-devanagari.woff2",
                                    "capture/assets/fonts/noto-sans-devanagari.woff2",1)
        (ROOT/"motion-film/index.html").write_text(root_html,encoding="utf-8")
    manifest={"source_duration_seconds":plan["source_duration_seconds"],"fps":FPS,"resolution":f"{W}x{H}",
      "transition_handle_seconds":HANDLE,"subtitles":False,"audio_embedded_in_blocks":False,
      "blocks":[{"index":b[0],"source_start":b[1],"source_end":b[2],"nominal_duration":round(b[2]-b[1],6),
        "render_duration":round(d,6),"renderer":"Blender 3D" if (args.use_blender and b[0] in BLENDER_BLOCKS) else "HyperFrames + GSAP",
        "composition":str(COMPS/f"block-{b[0]:02d}.html")} for b,d in zip(blocks,durations)]}
    (OUT/"block-manifest.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+"\n")
    if args.mode=="validate":
        checked=[args.block_index] if args.block_index is not None else list(range(1,28))
        if args.block_index is None:
            assert abs(sum(durations)-plan["source_duration_seconds"]-26*HANDLE)<.01
        for i in checked:
            path=COMPS/f"block-{i:02d}.html"
            assert path.is_file(), f"Block {i} composition missing"
            markup=path.read_text(encoding="utf-8")
            assert '<svg xmlns="http://www.w3.org/2000/svg"' in markup, f"Block {i} missing SVG namespace root"
            assert any(tag in markup for tag in ("<circle", "<path", "<rect", "<polygon")), f"Block {i} has no SVG geometry"
        print(json.dumps({"result":"PASS","blocks_checked":checked,"subtitles":False,
            "sum_render_durations":sum(durations) if args.block_index is None else None},indent=2))
        return
    if args.mode in ("build","build-one"):
        print(json.dumps({"result":"BUILT","blocks_built":[b[0] for b in selected_blocks],
            "composition_directory":str(COMPS),"blender_candidates":sorted(BLENDER_BLOCKS)},indent=2))
        return
    if args.mode=="benchmark":
        b=blocks[2]; frame_dir=OUT/"blender-benchmark-frames"; frame_dir.mkdir(exist_ok=True)
        script=blender_script(b,2.0,OUT)
        run(["blender","-b","--python",str(script),"--",str(frame_dir),str(60),str(b[0])])
        encode_png_sequence(frame_dir,OUT/"blender-benchmark.mp4",2.0)
        bp=probe(OUT/"blender-benchmark.mp4")
        v=next(s for s in bp["streams"] if s["codec_type"]=="video")
        checks={"video_stream":True,"dimensions":(v.get("width"),v.get("height"))==(W,H),
                "fps":v.get("avg_frame_rate")=="30/1","duration":abs(float(bp["format"]["duration"])-2.0)<=.08}
        report={"result":"PASS" if all(checks.values()) else "FAIL","checks":checks,"probe":bp,
                "benchmark":"2-second 1920x1080 30fps Blender Eevee headless render"}
        (OUT/"blender-benchmark.json").write_text(json.dumps(report,indent=2)+"\\n")
        print(json.dumps(report,indent=2))
        if not all(checks.values()): raise SystemExit("Blender benchmark failed")
        return
    # Deliberately render exactly one selected block per invocation.
    if args.mode=="render-one":
        if args.block_index is None or not 1 <= args.block_index <= 27:
            raise SystemExit("--block-index 1..27 is required for render-one")
        n=args.block_index
        b=next(x for x in blocks if x[0]==n)
        d=durations[n-1]
        out=OUT/f"block-{n:02d}.mp4"
        started=time.time()
        if args.use_blender and n in BLENDER_BLOCKS:
            frame_dir=OUT/f"blender-{n:02d}-frames"
            if frame_dir.exists(): shutil.rmtree(frame_dir)
            frame_dir.mkdir(parents=True)
            script=blender_script(b,d,OUT)
            frames=round(d*FPS)
            run(["blender","-b","--python",str(script),"--",str(frame_dir),str(frames),str(n)])
            encode_png_sequence(frame_dir,out,d)
        else:
            comp=COMPS/f"block-{n:02d}.html"
            run(["npx","hyperframes","render","-c",str(comp.relative_to(ROOT/"motion-film")),
                 "--output",str(out),"--fps",str(FPS),"--quality","high"],cwd=ROOT/"motion-film")
            frame_dir=OUT/f"block-{n:02d}-frames"
            frame_dir.mkdir(exist_ok=True)
        renderer="Blender 3D" if args.use_blender and n in BLENDER_BLOCKS else "HyperFrames + GSAP"
        p=probe(out); v=next((x for x in p["streams"] if x["codec_type"]=="video"),None)
        from PIL import Image, ImageChops, ImageStat
        sample_paths=[]
        for label,at in [("start",.12),("middle",d*.5),("end",max(.12,d-.12))]:
            frame=frame_dir/f"{label}.png"
            run(["ffmpeg","-hide_banner","-y","-ss",f"{at:.3f}","-i",str(out),"-frames:v","1","-q:v","2",str(frame)],
                stdout=subprocess.PIPE,stderr=subprocess.PIPE)
            sample_paths.append(frame)
        images=[Image.open(x).convert("RGB") for x in sample_paths]
        variances=[sum(ImageStat.Stat(im).var)/3 for im in images]
        diffs=[sum(ImageStat.Stat(ImageChops.difference(images[0],im)).mean)/3 for im in images[1:]]
        nonblank=all(vv>8.0 for vv in variances)
        visible_motion=all(x>0.35 for x in diffs)
        checks={"video_stream":bool(v),"dimensions":bool(v and v.get("width")==W and v.get("height")==H),
          "fps":bool(v and v.get("avg_frame_rate")=="30/1"),"duration":abs(float(p["format"]["duration"])-d)<=.08,
          "silent_block":not any(x["codec_type"]=="audio" for x in p["streams"]),
          "three_review_frames":all(x.is_file() and x.stat().st_size>1000 for x in sample_paths),
          "non_blank_frames":nonblank,"motion_between_samples":visible_motion,"sha256":bool(sha(out))}
        record={"block":n,"renderer":renderer,"probe":p,"sha256":sha(out),"render_seconds":round(time.time()-started,2),
          "checks":checks,"frame_variance":variances,"frame_difference_mean":diffs,
          "review_frames":[str(x.relative_to(ROOT)) for x in sample_paths],
          "visual_review":"AUTOMATED_SCREENING_ONLY_HUMAN_REVIEW_REQUIRED",
          "result":"PASS" if all(checks.values()) else "FAIL"}
        (OUT/f"block-{n:02d}-qc.json").write_text(json.dumps(record,indent=2)+"\n")
        sheet=Image.new("RGB",(960,180),(8,19,33))
        for i,im in enumerate(images):
            im.thumbnail((320,180)); sheet.paste(im,(i*320,0))
        sheet.save(OUT/f"block-{n:02d}-review.jpg",quality=90)
        print(json.dumps(record,ensure_ascii=False))
        if not all(checks.values()): raise SystemExit(f"Block {n} QC failed")
        return
    if args.mode=="render":
        raise SystemExit("Batch rendering is disabled. Use --mode render-one --block-index N.")

if __name__=="__main__": main()
