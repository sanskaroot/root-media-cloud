#!/usr/bin/env python3
"""Create the measured edit plan and a deterministic HyperFrames/GSAP vertical composition."""
import argparse, hashlib, html, json, shutil, subprocess
from pathlib import Path

ASSETS = [
"287538533_1796178543008316.mp4","61789553_1796178549842685.mp4",
"1071537995_1796178555052487.mp4","11180186_1796178560075205.mp4",
"301507484_1796178566001520.mp4","496345410_1796178571614606.mp4",
"239756728_1796178576388853.mp4","246052563_1796178581954224.mp4",
"531892582_1796178588200308.mp4","191648480_1796178594600152.mp4",
"376214077_1796178599738616.mp4","930867637_1796178605924686.mp4",
"595254953_1796178613199458.mp4","911467177_1796178619879402.mp4",
"840092431_1796178626899134.mp4"]
CAPTIONS = [
"कौन जीतेगा? रफ्तार या धैर्य?","जंगल में लगी अनोखी रेस!",
"खरगोश को अपनी रफ्तार पर घमंड था","कछुआ बोला — मैं तैयार हूँ!",
"3… 2… 1… दौड़ो!","खरगोश बिजली की तरह आगे निकला",
"कछुआ चलता रहा… बिना रुके","खरगोश ने सोचा — जीत पक्की है!",
"आराम की एक छोटी-सी गलती…","लेकिन कछुआ रुका नहीं",
"मंज़िल अब बस कुछ कदम दूर","खरगोश की आँख खुली!",
"पूरी रफ्तार… मगर बहुत देर हो चुकी थी","जीत गया कछुआ!",
"सीख: धीरे चलो, लेकिन रुकना मत!"]
W,H,FPS,SEGMENT=1080,1920,30,4.6

def probe(path):
    d=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries",
      "format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate",
      "-of","json",str(path)],text=True))
    v=next((x for x in d.get("streams",[]) if x.get("codec_type")=="video"),None)
    if not v: raise RuntimeError("No video stream: "+path.name)
    dur=float(d.get("format",{}).get("duration",0))
    if dur<1.5: raise RuntimeError("Source shorter than 1.5 seconds: "+path.name)
    return {"duration":dur,"size":int(d.get("format",{}).get("size",0)),
      "width":int(v.get("width",0)),"height":int(v.get("height",0)),
      "codec":v.get("codec_name"),"fps":v.get("avg_frame_rate")}

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
    return h.hexdigest()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--assets-dir",required=True); ap.add_argument("--job-dir",required=True)
    ap.add_argument("--composition-dir",required=True); a=ap.parse_args()
    src=Path(a.assets_dir); job=Path(a.job_dir); comp=Path(a.composition_dir)
    job.mkdir(parents=True,exist_ok=True); (comp/"assets").mkdir(parents=True,exist_ok=True)
    rows=[]; cursor=0.0
    for i,name in enumerate(ASSETS):
        p=src/name
        if not p.is_file(): raise RuntimeError("Missing registered asset: "+name)
        m=probe(p); used=min(SEGMENT,m["duration"]); target=comp/"assets"/name
        shutil.copy2(p,target)
        row={"index":i+1,"filename":name,"sha256":sha(p),"source_duration":round(m["duration"],3),
          "source_size_bytes":m["size"],"width":m["width"],"height":m["height"],
          "codec":m["codec"],"source_fps":m["fps"],"trim_in":0.0,"trim_out":round(used,3),
          "duration":round(used,3),"timeline_start":round(cursor,3),"timeline_end":round(cursor+used,3),
          "caption":CAPTIONS[i]}
        rows.append(row); cursor+=used
    if len(rows)!=15 or cursor>=180: raise RuntimeError("Unexpected clip inventory or duration")
    manifest={"release_tag":"Khargoshkachua","clip_count":15,"width":W,"height":H,"fps":FPS,
      "duration_seconds":round(cursor,3),"clips":rows}
    (job/"scene_manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    edit=["# Runtime-measured edit plan — Khargosh–Kachhua",
      f"Total: {cursor:.3f}s · 15 clips · {W}×{H} · {FPS}fps",
      "| # | Source file | Original | Dimensions | Used | Timeline | Caption |",
      "|---:|---|---:|---:|---:|---:|---|"]
    story=["# Runtime storyboard — Khargosh–Kachhua",f"Measured duration: {cursor:.3f}s."]
    for r in rows:
        edit.append(f"| {r['index']:02d} | {r['filename']} | {r['source_duration']:.2f}s | {r['width']}×{r['height']} | 0–{r['trim_out']:.2f}s | {r['timeline_start']:.2f}–{r['timeline_end']:.2f}s | {r['caption']} |")
        story.extend(["",f"## Scene {r['index']:02d} · {r['timeline_start']:.2f}–{r['timeline_end']:.2f}s",
          f"- Narration beat: {r['caption']}",f"- Source: {r['filename']} ({r['width']}×{r['height']}, {r['source_duration']:.2f}s)",
          "- Camera: gentle GSAP push-in; preserve generated action; center-crop to vertical only as required.",
          "- Text: large Noto Sans Devanagari, lower safe area, strong outline and shadow; short readable hold."])
    (job/"edit-plan-measured.md").write_text("\n".join(edit)+"\n",encoding="utf-8")
    (job/"storyboard-measured.md").write_text("\n".join(story)+"\n",encoding="utf-8")
    vids=[]; caps=[]; anim=[]
    for r in rows:
        i=r["index"]; st=r["timeline_start"]; en=r["timeline_end"]; dur=r["duration"]
        vids.append(f'<video id="clip-{i:02d}" class="clip" data-start="{st:.3f}" data-duration="{dur:.3f}" data-track-index="0" src="./assets/{html.escape(r["filename"],quote=True)}" muted playsinline preload="auto"></video>')
        caps.append(f'<div class="caption" id="cap-{i:02d}">{html.escape(r["caption"])}</div>')
        anim.append(f'tl.set("#clip-{i:02d}",{{opacity:0,scale:1.07}});tl.fromTo("#clip-{i:02d}",{{opacity:0,scale:1.07}},{{opacity:1,scale:1,duration:.34,ease:"power2.out"}},{st:.3f});tl.to("#clip-{i:02d}",{{scale:1.035,duration:{max(.1,dur-.68):.3f},ease:"none"}},{st+.34:.3f});tl.to("#clip-{i:02d}",{{opacity:0,duration:.32}},{max(st,en-.32):.3f});')
        anim.append(f'tl.fromTo("#cap-{i:02d}",{{opacity:0,y:50,scale:.94}},{{opacity:1,y:0,scale:1,duration:.42,ease:"back.out(1.35)"}},{st+.22:.3f});tl.to("#cap-{i:02d}",{{opacity:0,y:-15,duration:.28}},{max(st+.22,en-.42):.3f});')
    total=round(cursor,3)
    doc=f'''<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=1080,height=1920">
<title>खरगोश और कछुआ — Sanskaroot Kids</title><style>
@font-face{{font-family:NotoDevanagari;src:url("./assets/fonts/NotoSansDevanagari.woff2") format("woff2");font-weight:400;font-display:block}}
*{{box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#071b17}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:linear-gradient(180deg,#0c3026,#173f2c 48%,#091d1a);font-family:NotoDevanagari,sans-serif}}
.clip{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center;opacity:0;filter:saturate(1.12) contrast(1.04)}}
#shade{{position:absolute;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(2,18,14,.42),transparent 27%,transparent 61%,rgba(2,13,12,.74));box-shadow:inset 0 0 140px rgba(0,0,0,.25)}}
#topline{{position:absolute;top:92px;left:70px;right:70px;text-align:center;color:#fff4c9;font-size:28px;letter-spacing:5px;font-weight:700;text-shadow:0 3px 12px #071b17}}
#hook{{position:absolute;top:380px;left:50px;right:50px;text-align:center;font-size:108px;line-height:1.2;font-weight:900;color:#ffe66d;-webkit-text-stroke:3px #17472f;text-shadow:0 8px 0 #733e1b,0 14px 32px rgba(0,0,0,.65);opacity:0}}
#subhook{{position:absolute;top:535px;left:90px;right:90px;text-align:center;font-size:44px;line-height:1.45;color:#fffdf1;font-weight:700;text-shadow:0 4px 16px #071b17;opacity:0}}
.caption{{position:absolute;left:66px;right:66px;bottom:300px;text-align:center;font-size:65px;line-height:1.35;font-weight:900;color:#fff8df;-webkit-text-stroke:1.6px #16452d;text-shadow:0 5px 0 #6d3b1c,0 10px 26px rgba(0,0,0,.85);opacity:0}}
#endcard{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;opacity:0;background:radial-gradient(ellipse at center,rgba(25,93,55,.88),rgba(3,24,20,.96) 72%)}}
#moral{{font-size:83px;line-height:1.35;font-weight:900;color:#ffe66d;-webkit-text-stroke:2px #17472f;text-shadow:0 8px 26px rgba(0,0,0,.7);padding:0 65px}}
#brand{{margin-top:55px;font-size:30px;letter-spacing:7px;color:#fff4d3;font-weight:700}}
.particle{{position:absolute;width:12px;height:12px;border-radius:50%;background:#ffe88a;box-shadow:0 0 22px #ffe88a}}
</style></head><body><div id="root" data-composition-id="root" data-start="0" data-width="1080" data-height="1920" data-duration="{total}">
{''.join(vids)}<div id="shade"></div><div id="topline">S A N S K A R O O T   K I D S</div>
<div id="hook">कौन जीतेगा?</div><div id="subhook">खरगोश की रफ्तार या कछुए का धैर्य?</div>{''.join(caps)}
<div class="particle" style="left:12%;top:24%"></div><div class="particle" style="left:83%;top:31%"></div><div class="particle" style="left:25%;top:67%"></div><div class="particle" style="left:74%;top:74%"></div>
<div id="endcard"><div id="moral">धीरे चलो…<br>लेकिन रुकना मत!</div><div id="brand">SANSKAROOT KIDS</div></div></div>
<script src="../node_modules/gsap/dist/gsap.min.js"></script><script>
const tl=gsap.timeline({{paused:true}});
{''.join(anim)}
tl.fromTo("#hook",{{opacity:0,y:90,scale:.82}},{{opacity:1,y:0,scale:1,duration:.65,ease:"back.out(1.7)"}},.12);
tl.fromTo("#subhook",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.55,ease:"power3.out"}},.72);
tl.to("#hook",{{opacity:0,y:-35,duration:.28}},2.15);tl.to("#subhook",{{opacity:0,y:-20,duration:.25}},2.05);
tl.to(".particle",{{y:-85,opacity:0,stagger:.08,duration:2.8,ease:"sine.inOut"}},0);
tl.fromTo("#endcard",{{opacity:0,scale:1.04}},{{opacity:1,scale:1,duration:.65,ease:"power2.out"}},{max(0,total-.85):.3f});
window.__timelines=window.__timelines||{{}};window.__timelines.root=tl;
</script></body></html>'''
    (comp/"index.html").write_text(doc,encoding="utf-8")
    print(json.dumps({"status":"BUILT","clip_count":15,"duration_seconds":total},ensure_ascii=False))

if __name__=="__main__": main()
