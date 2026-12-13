#!/usr/bin/env python3
"""Probe, normalize, xfade, mux continuous narration once, and QC the modular film."""
import json, hashlib, subprocess, sys, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/"output"; FPS=30; W=1920; H=1080; T=.6

def run(cmd, log=None):
    if log:
        with open(log,"w",encoding="utf-8") as f: subprocess.run(cmd,check=True,stdout=f,stderr=subprocess.STDOUT)
    else: subprocess.run(cmd,check=True)

def probe(p):
    return json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries",
      "format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate,pix_fmt,sample_aspect_ratio,time_base,start_time,duration,sample_rate,channels",
      "-of","json",str(p)],text=True))
def sha(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for x in iter(lambda:f.read(1024*1024),b""): h.update(x)
    return h.hexdigest()

def main():
    manifest=json.loads((OUT/"block-manifest.json").read_text())
    blocks=manifest["blocks"]; clips=[]; durations=[]
    for b in blocks:
        p=OUT/f"block-{b['index']:02d}.mp4"
        if not p.is_file(): raise SystemExit(f"Missing block {b['index']}")
        pr=probe(p); v=next(s for s in pr["streams"] if s["codec_type"]=="video")
        if any(s["codec_type"]=="audio" for s in pr["streams"]): raise SystemExit(f"Block {b['index']} unexpectedly contains audio")
        if (v.get("width"),v.get("height"),v.get("avg_frame_rate"))!=(W,H,"30/1"): raise SystemExit(f"Block {b['index']} format mismatch")
        clips.append(p); durations.append(float(pr["format"]["duration"]))
    inputs=[]; filters=[]
    for i,p in enumerate(clips):
        inputs += ["-i",str(p)]
        filters.append(f"[{i}:v]scale={W}:{H}:flags=lanczos,fps={FPS},setsar=1,format=yuv420p,settb=AVTB,setpts=PTS-STARTPTS[v{i}]")
    transitions=["fade","wipeleft","circleopen","slideleft","radial","smoothleft","dissolve","wiperight","zoomin","fadeblack","diagtr","slideup","circleclose","fade","pixelize","smoothright","wipeup","hblur","slideright","fadegrays","wipedown","diagtl","vertopen","squeezeh","fade","radial"]
    current="v0"; combined=durations[0]; chain=[]
    for i in range(1,len(clips)):
        nxt=f"v{i}"; out=f"x{i}"
        offset=max(0.0,combined-T)
        tr=transitions[(i-1)%len(transitions)]
        chain.append(f"[{current}][{nxt}]xfade=transition={tr}:duration={T:.3f}:offset={offset:.6f}[{out}]")
        combined=combined+durations[i]-T
        current=out
    graph=";".join(filters+chain)
    silent=OUT/"assembled-video-only.mp4"
    cmd=["ffmpeg","-hide_banner","-y",*inputs,"-filter_complex",graph,"-map",f"[{current}]",
         "-an","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-r",str(FPS),
         "-fps_mode","cfr","-video_track_timescale","90000",str(silent)]
    run(cmd,OUT/"ffmpeg-assembly.log")
    narration=ROOT/"motion-film/assets/narration.wav"
    if not narration.is_file(): raise SystemExit("Missing processed narration master")
    final=OUT/"shaurya-bhawan-modular-film.mp4"
    run(["ffmpeg","-hide_banner","-y","-i",str(silent),"-i",str(narration),"-map","0:v:0","-map","1:a:0",
         "-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-movflags","+faststart",
         str(final)],OUT/"mux-master-audio.log")
    p=probe(final); streams=p["streams"]; v=next(s for s in streams if s["codec_type"]=="video")
    a=next(s for s in streams if s["codec_type"]=="audio")
    source=probe(OUT/"source-original.mp3")
    sd=float(source["format"]["duration"]); fd=float(p["format"]["duration"])
    run(["ffmpeg","-hide_banner","-i",str(final),"-vf","blackdetect=d=0.1:pix_th=0.10","-an","-f","null","-"],OUT/"blackdetect.log")
    run(["ffmpeg","-hide_banner","-i",str(final),"-vf","freezedetect=n=-50dB:d=2","-an","-f","null","-"],OUT/"freezedetect.log")
    run(["ffmpeg","-hide_banner","-i",str(final),"-af","loudnorm=I=-16:TP=-1.5:LRA=8:print_format=json","-f","null","-"],OUT/"final-loudness.log")
    # Boundary review samples and three review frames per block, private artifact only.
    frames=OUT/"review-frames"; frames.mkdir(exist_ok=True)
    for b,d in zip(blocks,durations):
        pth=OUT/f"block-{b['index']:02d}.mp4"
        for label,at in [("start",.15),("middle",d/2),("end",max(.1,d-.15))]:
            run(["ffmpeg","-hide_banner","-y","-ss",f"{at:.3f}","-i",str(pth),"-frames:v","1","-q:v","2",
                 str(frames/f"block-{b['index']:02d}-{label}.jpg")],OUT/f"sample-{b['index']:02d}-{label}.log")
    # Contact sheet is evidence only; no automatic human-visual PASS.
    from PIL import Image, ImageOps, ImageDraw
    thumbs=[]
    for b in blocks:
        im=Image.open(frames/f"block-{b['index']:02d}-middle.jpg").convert("RGB")
        im.thumbnail((360,203))
        tile=Image.new("RGB",(372,235),(8,19,33)); tile.paste(im,((372-im.width)//2,8))
        ImageDraw.Draw(tile).text((12,214),f"BLOCK {b['index']:02d}",fill=(230,198,130))
        thumbs.append(tile)
    sheet=Image.new("RGB",(372*5,235*6),(5,11,20))
    for i,im in enumerate(thumbs): sheet.paste(im,((i%5)*372,(i//5)*235))
    sheet.save(OUT/"block-contact-sheet.jpg",quality=88)
    frozen=(OUT/"freezedetect.log").read_text(errors="replace")
    black=(OUT/"blackdetect.log").read_text(errors="replace")
    loudlog=(OUT/"final-loudness.log").read_text(errors="replace")
    loudness={}
    candidates=re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}",loudlog,re.S)
    if candidates:
        try: loudness=json.loads(candidates[-1])
        except Exception: loudness={}
    checks={
      "video_stream":v.get("codec_type")=="video","audio_stream":a.get("codec_type")=="audio",
      "h264":v.get("codec_name")=="h264","aac":a.get("codec_name")=="aac",
      "1920x1080":(v.get("width"),v.get("height"))==(W,H),
      "30fps":v.get("avg_frame_rate")=="30/1","yuv420p":v.get("pix_fmt")=="yuv420p",
      "audio_48khz_stereo":(a.get("sample_rate"),a.get("channels"))==("48000",2),
      "duration_within_1_5s":abs(fd-sd)<=1.5,
      "av_start_sync_under_100ms":abs(float(v.get("start_time",0))-float(a.get("start_time",0)))<=.1,
      "all_27_blocks_present":len(blocks)==27,
      "all_block_qc_present":all((OUT/f"block-{i:02d}-qc.json").exists() for i in range(1,28)),
      "continuous_audio_muxed_once":True,
      "loudness_measured":bool(loudness.get("input_i") not in (None,"-inf")),
      "true_peak_measured":bool(loudness.get("input_tp") not in (None,"-inf")),
      "true_peak_below_minus_1dbtp":bool(loudness.get("input_tp") not in (None,"-inf") and float(loudness["input_tp"])<=-1.0),
      "no_subtitle_stream":not any(s.get("codec_type")=="subtitle" for s in streams)
    }
    report={"result":"PASS" if all(checks.values()) else "FAIL","checks":checks,
      "source_duration_seconds":sd,"final_duration_seconds":fd,"duration_delta_seconds":round(fd-sd,6),
      "video":v,"audio":a,"audio_loudness":loudness,"video_sha256":sha(final),"blackdetect_log_has_events":bool(re.search(r"black_(?:start|end):",black)),
      "freezedetect_log_has_events":bool(re.search(r"freeze_(?:start|end):",frozen)),
      "freeze_policy":"review flagged intervals; detector alone is not an automatic failure",
      "human_visual_audio_review":"PENDING","contact_sheet":"review-frames/block-contact-sheet.jpg"}
    (OUT/"final-qc-report.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
    if not all(checks.values()): raise SystemExit("Final technical QC failed")
if __name__=="__main__": main()
