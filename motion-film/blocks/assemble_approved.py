#!/usr/bin/env python3
"""Assemble only the 27 explicitly approved Shaurya blocks and verify the master."""
import argparse, hashlib, json, re, subprocess
from pathlib import Path

def run(cmd, capture=False):
    return subprocess.run(cmd, check=True, text=True, stdout=subprocess.PIPE if capture else None,
                          stderr=subprocess.PIPE if capture else None)

def probe(path):
    raw=run(["ffprobe","-v","error","-show_entries",
             "format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate,pix_fmt",
             "-of","json",str(path)],True).stdout
    return json.loads(raw)

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--manifest",required=True)
    p.add_argument("--blocks-dir",required=True)
    p.add_argument("--audio",required=True)
    p.add_argument("--output",required=True)
    p.add_argument("--qc-output",required=True)
    a=p.parse_args()
    manifest=json.loads(Path(a.manifest).read_text(encoding="utf-8"))
    rows=manifest["blocks"]
    if len(rows)!=27 or [x["block"] for x in rows]!=list(range(1,28)):
        raise SystemExit("Manifest must contain exactly blocks 01–27 in order")
    if any(x["status"]!="APPROVED" for x in rows):
        raise SystemExit("Final assembly BLOCKED: every block must be APPROVED")
    clips=[]; durations=[]; records=[]
    for row in rows:
        n=row["block"]
        candidates=list(Path(a.blocks_dir).rglob(f"block-{n:02d}.mp4"))
        if len(candidates)!=1: raise SystemExit(f"Block {n:02d}: expected exactly one downloaded MP4, found {len(candidates)}")
        clip=candidates[0]
        digest=sha(clip)
        if digest!=row["sha256"]: raise SystemExit(f"Block {n:02d}: SHA-256 mismatch")
        pr=probe(clip)
        v=next((s for s in pr["streams"] if s.get("codec_type")=="video"),None)
        if not v or (v.get("width"),v.get("height"))!=(1920,1080) or v.get("avg_frame_rate")!="30/1":
            raise SystemExit(f"Block {n:02d}: invalid video stream {v}")
        if any(s.get("codec_type")=="audio" for s in pr["streams"]):
            raise SystemExit(f"Block {n:02d}: blocks must remain silent")
        d=float(pr["format"]["duration"])
        if abs(d-float(row["render_duration_seconds"]))>0.08:
            raise SystemExit(f"Block {n:02d}: duration differs from approved QC")
        clips.append(clip); durations.append(d)
        records.append({"block":n,"path":str(clip),"sha256":digest,"duration_seconds":d})
    transition=float(manifest["transition_handle_seconds"])
    offsets=[]
    accumulated=durations[0]
    for i in range(1,27):
        offsets.append(accumulated-transition*i)
        accumulated+=durations[i]
    expected=float(manifest["source_duration_seconds"])
    final_duration=sum(durations)-26*transition
    if abs(final_duration-expected)>0.15:
        raise SystemExit(f"Duration reconciliation failed: assembled={final_duration:.6f}, narration={expected:.6f}")
    audio=Path(a.audio)
    if not audio.is_file(): raise SystemExit("Original continuous narration source is missing")
    audio_probe=probe(audio)
    audio_duration=float(audio_probe["format"]["duration"])
    if abs(audio_duration-expected)>0.05:
        raise SystemExit(f"Original narration duration mismatch: {audio_duration:.6f}s vs {expected:.6f}s")
    graph=[]
    previous="[0:v]"
    for i,offset in enumerate(offsets,1):
        out=f"[v{i}]"
        graph.append(f"{previous}[{i}:v]xfade=transition=fade:duration={transition:.6f}:offset={offset:.6f}{out}")
        previous=out
    cmd=["ffmpeg","-hide_banner","-y"]
    for clip in clips: cmd += ["-i",str(clip)]
    cmd += ["-i",str(audio),"-filter_complex",";".join(graph),"-map",previous,"-map","27:a:0",
            "-af",f"highpass=f=70,lowpass=f=15000,acompressor=threshold=-18dB:ratio=2:attack=15:release=120:makeup=1,loudnorm=I=-16:TP=-1.5:LRA=8,afade=t=in:st=0:d=0.25,afade=t=out:st={max(0.0,expected-0.35):.6f}:d=0.25",
            "-t",f"{expected:.6f}","-c:v","libx264","-preset","medium","-crf","18",
            "-pix_fmt","yuv420p","-r","30","-fps_mode","cfr","-c:a","aac","-b:a","192k",
            "-ar","48000","-ac","2","-movflags","+faststart",a.output]
    run(cmd)
    final=probe(a.output)
    video=next((s for s in final["streams"] if s.get("codec_type")=="video"),None)
    audio_streams=[s for s in final["streams"] if s.get("codec_type")=="audio"]
    audio_stream=audio_streams[0] if audio_streams else None
    subtitles=[s for s in final["streams"] if s.get("codec_type")=="subtitle"]
    actual=float(final["format"]["duration"])
    checks={"video_stream":bool(video),"dimensions":bool(video and (video.get("width"),video.get("height"))==(1920,1080)),
            "fps":bool(video and video.get("avg_frame_rate")=="30/1"),"exactly_one_audio_stream":len(audio_streams)==1,
            "no_subtitles":not subtitles,"duration_reconciled":abs(actual-expected)<=0.15,
            "all_27_hashes_verified":len(records)==27}
    # Detect long black/frozen intervals; a short intentional closing fade is allowed.
    black=run(["ffmpeg","-hide_banner","-i",a.output,"-vf","blackdetect=d=0.8:pix_th=0.08",
               "-an","-f","null","-"],True).stderr
    black_intervals=[]
    for line in black.splitlines():
        if "black_start:" in line:
            match=re.search(r"black_start:([0-9.]+) black_end:([0-9.]+)",line)
            if match: black_intervals.append([float(match.group(1)),float(match.group(2))])
    internal_black=[x for x in black_intervals if x[0]<expected-0.5 and x[1]<expected-0.25]
    checks["no_long_internal_black_frames"]=not internal_black
    freeze=run(["ffmpeg","-hide_banner","-i",a.output,"-vf","freezedetect=n=-50dB:d=2.0",
                "-an","-f","null","-"],True).stderr
    freeze_intervals=[]
    starts=[]
    for line in freeze.splitlines():
        start=re.search(r"freeze_start:([0-9.]+)",line)
        end=re.search(r"freeze_end:([0-9.]+)",line)
        if start: starts.append(float(start.group(1)))
        if end and starts:
            finish=float(end.group(1)); begin=starts.pop(0)
            freeze_intervals.append([begin,finish,finish-begin])
    internal_freezes=[x for x in freeze_intervals if x[2]>2.0 and x[0]<expected-0.5]
    checks["no_long_internal_frozen_frames"]=not internal_freezes
    qc={"result":"PASS" if all(checks.values()) else "FAIL","checks":checks,
        "duration_seconds":actual,"expected_duration_seconds":expected,
        "transition_seconds":transition,"transition_offsets_seconds":offsets,
        "blocks":records,"black_intervals":black_intervals,"frozen_intervals":freeze_intervals,"probe":final,
        "sha256":sha(Path(a.output))}
    Path(a.qc_output).write_text(json.dumps(qc,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(qc,indent=2))
    if not all(checks.values()): raise SystemExit("Final master QC failed")

if __name__=="__main__": main()
