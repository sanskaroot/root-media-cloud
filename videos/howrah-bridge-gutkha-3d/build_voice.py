#!/usr/bin/env python3
"""Generate the locked Suraj Maya2 voice once, in scene-sized segments."""
from __future__ import annotations
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
from urllib.error import HTTPError, URLError

ROOT=Path(__file__).resolve().parent
REPO=ROOT.parents[1]
sys.path.insert(0,str(REPO/"explainer-engine-v6"/"voice-clone-modal"))
from clone_client import call_modal_clone, master_broadcast_voice

def duration(path: Path) -> float:
    return float(subprocess.check_output([
        "ffprobe","-v","error","-show_entries","format=duration",
        "-of","default=noprint_wrappers=1:nokey=1",str(path)
    ],text=True).strip())

def main() -> None:
    url=os.environ.get("MODAL_VOICE_URL","").strip()
    key=os.environ.get("MODAL_VOICE_API_KEY","").strip()
    if not url or not key:
        raise SystemExit("BLOCKED: existing Maya2 endpoint/secret missing")
    paragraphs=[p.strip() for p in (ROOT/"voice-script.txt").read_text(encoding="utf-8").split("\n\n") if p.strip()]
    if len(paragraphs)!=11:
        raise SystemExit(f"BLOCKED: expected 11 scene paragraphs, got {len(paragraphs)}")
    out=REPO/"renders"/"howrah-bridge"
    segdir=out/"segments"
    segdir.mkdir(parents=True,exist_ok=True)
    records=[]
    for i,text in enumerate(paragraphs,1):
        path=segdir/f"scene_{i:02d}.wav"
        if path.exists() and path.stat().st_size>10000:
            print(f"[REUSE] scene {i:02d}: existing WAV present; skipping TTS",flush=True)
            wav_info=subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(path)],text=True).strip()
            d=float(wav_info)
        else:
            print(f"[MAYA2] generating scene {i:02d}/11; chars={len(text)}; voice=suraj_maya2",flush=True)
            try:
                data=call_modal_clone(url=url,api_key=key,text=text,voice_name="suraj_maya2",language_id="hi",exaggeration=0.45,cfg_weight=0.55,temperature=0.65,seed=42)
            except HTTPError as exc:
                detail=exc.read().decode("utf-8","replace")[:1200]
                print(f"[MAYA2_HTTP_ERROR] scene={i:02d} status={exc.code} body={detail}",flush=True)
                (out/"voice_failure.json").write_text(json.dumps({"failed_scene":i,"http_status":exc.code,"message":detail},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
                raise SystemExit(f"BLOCKED: Maya2 failed at scene {i:02d}; successful prior segments are preserved in the Actions artifact.")
            except URLError as exc:
                print(f"[MAYA2_NETWORK_ERROR] scene={i:02d} reason={exc.reason}",flush=True)
                (out/"voice_failure.json").write_text(json.dumps({"failed_scene":i,"network_error":str(exc.reason)},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
                raise SystemExit(f"BLOCKED: Maya2 connection failed at scene {i:02d}.")
            if len(data)<10000 or not data.startswith(b"RIFF"):
                raise SystemExit(f"BLOCKED: scene {i:02d} returned invalid WAV ({len(data)} bytes)")
            path.write_bytes(data)
            subprocess.run(["ffmpeg","-v","error","-i",str(path),"-f","null","-"],check=True)
            d=duration(path)
            time.sleep(0.25)
        records.append({"scene":i,"file":path.name,"text":text,"duration_seconds":round(d,3),"sha256":hashlib.sha256(path.read_bytes()).hexdigest()})
    concat=out/"voice-concat.txt"
    concat.write_text("".join(f"file '{(segdir/f'scene_{r['scene']:02d}.wav').resolve()}'\n" for r in records),encoding="utf-8")
    raw=out/"voice-concat-raw.wav"
    subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(concat),"-c","copy",str(raw)],check=True)
    mastered=out/"voice_mastered.mp3"
    master_broadcast_voice(raw,mastered,speed=1.0)
    total=duration(mastered)
    probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration,size:stream=codec_name,sample_rate,channels","-of","json",str(mastered)],text=True))
    stream=next(s for s in probe["streams"] if s.get("codec_name")=="mp3")
    assert stream.get("sample_rate")=="48000" and stream.get("channels")==1,stream
    subprocess.run(["ffmpeg","-v","error","-i",str(mastered),"-f","null","-"],check=True)
    cursor=0.0
    for r in records:
        r["start_seconds"]=round(cursor,3)
        cursor+=r["duration_seconds"]
        r["end_seconds"]=round(cursor,3)
    manifest={"provider":"Maya2 Native v4.0","voice_id":"suraj_maya2","language":"hi","segments":records,"segment_count":len(records),"duration_seconds":round(total,3),"mastering":"master_broadcast_voice(speed=1.0)","speed":1.0}
    (out/"voice_manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    qc={"engine":"Maya2 Native v4.0","voice_id":"suraj_maya2","language":"hi","segments":len(records),"duration_seconds":round(total,3),"codec":stream["codec_name"],"sample_rate":stream["sample_rate"],"channels":stream["channels"],"size_bytes":mastered.stat().st_size,"sha256":hashlib.sha256(mastered.read_bytes()).hexdigest(),"full_decode":"PASS"}
    (out/"voice_qc.json").write_text(json.dumps(qc,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    raw.unlink(missing_ok=True)
    print("[VOICE_QC] "+json.dumps(qc,ensure_ascii=False),flush=True)
if __name__=="__main__":
    main()
