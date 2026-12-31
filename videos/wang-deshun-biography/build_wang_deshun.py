#!/usr/bin/env python3
"""Wang Deshun Short builder using locked Maya2 Native v4.0 voice suraj_maya2."""
import argparse, json, math, os, re, subprocess, sys, wave, struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VOICE_CLIENT = ROOT.parents[1] / "explainer-engine-v6" / "voice-clone-modal"
sys.path.insert(0, str(VOICE_CLIENT))
from clone_client import call_modal_clone, master_broadcast_voice

AUDIO = ROOT / "assets" / "audio"
SEGDIR = AUDIO / "segments"
FILM = json.loads((ROOT / "film.json").read_text(encoding="utf-8"))

def run(cmd):
    subprocess.run(cmd, check=True)

def duration(path):
    return float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path)
    ], text=True).strip())

def make_tts(text):
    """Generate with the already-registered Maya2 Native v4.0 voice suraj_maya2."""
    url = os.environ.get(
        "MAYA2_VOICE_URL",
        "https://srjsings--sanskaroot-maya2-cloner-maya2cloner-generate.us-east.modal.run",
    ).strip()
    api_key = os.environ.get("MODAL_VOICE_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("Maya2 Native v4.0 requires MODAL_VOICE_API_KEY; refusing fallback.")
    print("[VOICE] Maya2 Native v4.0 | voice=suraj_maya2 | language=hi")
    return call_modal_clone(
        url=url, api_key=api_key, text=text,
        voice_name="suraj_maya2", language_id="hi",
    )

def clean_word(s):
    return re.sub(r"^[\W_]+|[\W_]+$", "", s, flags=re.UNICODE).casefold()

def synthesize(preview=False):
    AUDIO.mkdir(parents=True, exist_ok=True)
    SEGDIR.mkdir(parents=True, exist_ok=True)
    selected = FILM["scenes"][:7] if preview else FILM["scenes"]
    wavs, timed, cursor = [], [], 0.0
    for i, scene in enumerate(selected):
        raw = SEGDIR / f"{i:02d}_{scene['id']}_raw.wav"
        wav = SEGDIR / f"{i:02d}_{scene['id']}.wav"
        raw.write_bytes(make_tts(scene["text"]))
        run(["ffmpeg","-y","-v","error","-i",str(raw),"-af",
             "silenceremove=start_periods=1:start_duration=0.04:start_threshold=-46dB,"
             "afade=t=in:d=0.012,areverse,afade=t=in:d=0.018,areverse,atempo=1.08",
             "-ar","24000","-ac","1","-c:a","pcm_s16le",str(wav)])
        d = duration(wav)
        timed.append({**scene,"start":round(cursor,3),"end":round(cursor+d,3),"duration":round(d,3)})
        wavs.append(wav)
        cursor += d + (0.09 if i < len(selected)-1 else 0.0)

    pause = AUDIO / "pause.wav"
    run(["ffmpeg","-y","-v","error","-f","lavfi","-i","anullsrc=r=24000:cl=mono","-t","0.09",str(pause)])
    intro, outro = AUDIO/"intro.wav", AUDIO/"outro.wav"
    for p, secs in [(intro,"0.20"),(outro,"0.45")]:
        run(["ffmpeg","-y","-v","error","-f","lavfi","-i","anullsrc=r=24000:cl=mono","-t",secs,str(p)])
    concat = AUDIO/"concat.txt"
    lines=[f"file '{intro}'"]
    for i,w in enumerate(wavs):
        lines.append(f"file '{w}'")
        if i < len(wavs)-1: lines.append(f"file '{pause}'")
    lines.append(f"file '{outro}'")
    concat.write_text("\n".join(lines)+"\n",encoding="utf-8")
    raw=AUDIO/"voice_raw.wav"
    run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",str(concat),"-c","copy",str(raw)])
    voice=AUDIO/"voice_mastered.wav"
    # Segment audio is already at the locked 1.08x playback speed before its
    # duration is measured, so scene boundaries and Whisper use the same timeline.
    # Apply the remaining Benchmark v3.0 broadcast chain without a second tempo shift.
    master_broadcast_voice(raw, voice, speed=1.0)
    total=duration(voice)
    if preview and not 20.0 <= total <= 30.0:
        raise RuntimeError(f"Preview narration duration {total:.2f}s is outside the required 20–30s window for {len(selected)} scenes.")
    # Original, low-level ambient pad; generated locally, not a third-party music file.
    bgm=AUDIO/"original_ambient.wav"
    sr=48000; n=int((total+0.5)*sr)
    with wave.open(str(bgm),"wb") as wf:
        wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr)
        buf=bytearray()
        for k in range(n):
            t=k/sr
            env=min(1,t/1.2)*min(1,max(0,(total-t)/1.2))
            v=(math.sin(2*math.pi*110*t)*0.55+math.sin(2*math.pi*164.81*t)*0.25)*env*0.035
            q=max(-32767,min(32767,int(v*32767)))
            buf.extend(struct.pack("<hh",q,q))
        wf.writeframes(buf)
    mixed=AUDIO/"wang-deshun-mixed.m4a"
    run(["ffmpeg","-y","-v","error","-i",str(voice),"-i",str(bgm),"-filter_complex",
         "[0:a]asplit=2[v][sc];[1:a]volume=0.35[bed];[bed][sc]sidechaincompress=threshold=0.008:ratio=6:attack=12:release=180[duck];"
         "[v][duck]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14.5:LRA=4:TP=-2[out]",
         "-map","[out]","-c:a","aac","-b:a","192k",str(mixed)])

    # Real word timestamps are mandatory; do not silently substitute proportional estimates.
    from faster_whisper import WhisperModel
    print("[WHISPER] Extracting word-level Hindi timestamps...")
    model=WhisperModel("small",device="cpu",compute_type="int8")
    segments,_=model.transcribe(str(voice),language="hi",word_timestamps=True,vad_filter=True)
    words=[]
    for part in segments:
        if not part.words: continue
        for w in part.words:
            token=w.word.strip()
            if not token: continue
            tmid=(float(w.start)+float(w.end))/2
            owner=next((s for s in timed if s["start"]-0.08 <= tmid <= s["end"]+0.08),None)
            if owner is None: continue
            targets={clean_word(x) for x in owner.get("highlights",[])}
            key=clean_word(token)
            words.append({"word":token,"start":round(float(w.start),3),"end":round(float(w.end),3),
                          "highlight":any(x and (x in key or key in x) for x in targets),
                          "scene_id":owner["id"]})
    if len(words)<20:
        raise RuntimeError(f"Too few aligned words ({len(words)}); refusing to create fake word sync.")
    data={"total_duration":round(total,3),"segments":timed,"words":words,
          "audio":"assets/audio/wang-deshun-mixed.m4a","preview":bool(preview)}
    (ROOT/"reel_data.json").write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"[BUILD] duration={total:.2f}s scenes={len(timed)} aligned_words={len(words)} preview={preview}")

def write_html():
    data=json.loads((ROOT/"reel_data.json").read_text(encoding="utf-8"))
    html=f"""<!doctype html>
<html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=720, initial-scale=1">
<title>Wang Deshun — Age Is No Limit</title>
<style>
@font-face{{font-family:"Noto Sans Devanagari";font-style:normal;font-weight:100 900;font-display:block;src:url("assets/fonts/NotoSansDevanagari.ttf") format("truetype")}}
*{{box-sizing:border-box;margin:0;padding:0}}html,body{{width:720px;height:1280px;overflow:hidden;background:#07111f;font-family:"Noto Sans Devanagari","Noto Sans",sans-serif}}
#stage{{position:relative;width:720px;height:1280px;overflow:hidden;background:#07111f}}
#bg{{position:absolute;inset:0;width:720px;height:1280px;z-index:0}}
#grain{{position:absolute;inset:0;z-index:1;pointer-events:none;background:repeating-linear-gradient(0deg,rgba(255,255,255,.015) 0 1px,transparent 1px 4px)}}
#top{{position:absolute;top:38px;left:44px;right:44px;display:flex;justify-content:space-between;z-index:20;color:#e8edf5;font:700 18px Arial,sans-serif;letter-spacing:.08em}}
#progress{{position:absolute;top:0;left:0;height:6px;width:0;background:#f5b544;z-index:30}}
#scene-root{{position:absolute;inset:110px 34px 245px;z-index:10;display:flex;align-items:center;justify-content:center}}
.scene{{position:relative;width:100%;height:100%;display:flex;align-items:center;justify-content:center;overflow:hidden}}
.hero{{font-size:72px;font-weight:900;line-height:1.15;color:#fff;text-align:center;text-shadow:0 10px 40px #0008}}
.metric{{font:900 150px Arial,sans-serif;color:#ffc857;text-shadow:0 10px 40px #0009;line-height:1}}
.sub{{font-size:30px;font-weight:800;color:#f8fafc;text-align:center;margin-top:24px}}
.panel{{border:1px solid #ffffff30;background:linear-gradient(140deg,#ffffff1e,#ffffff08);border-radius:34px;padding:38px;backdrop-filter:blur(12px);box-shadow:0 25px 70px #0006}}
#video-bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.70;filter:saturate(.9) contrast(1.08)}}
.video-shade{{position:absolute;inset:0;background:linear-gradient(0deg,#06101ee8 0%,#06101e60 55%,#06101e25 100%)}}
#captions{{position:absolute;left:48px;right:48px;bottom:76px;min-height:135px;z-index:25;text-align:center;color:#fff;font-size:42px;font-weight:900;line-height:1.3;text-shadow:0 4px 18px #000;display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:6px 13px}}
.cap{{opacity:.52;transition:none}}.cap.active{{opacity:1;color:#ffc857;transform:scale(1.06);text-shadow:0 0 22px #ffbd4a88}}
#keyword{{position:absolute;left:36px;right:36px;top:130px;z-index:18;text-align:center;font-size:58px;line-height:1.12;font-weight:900;color:#ffc857;text-shadow:0 8px 30px #000;pointer-events:none}}
.small-label{{font:800 20px Arial,sans-serif;letter-spacing:.15em;color:#a7d9ff;text-align:center}}
.age-ring{{width:330px;height:330px;border:10px solid #ffc857;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 0 70px #ffc85755}}
#scene-root .scene>*{{will-change:transform,opacity}}
</style></head><body><div id="stage" class="clip" data-composition-id="wang-deshun-short" data-width="720" data-height="1280" data-duration="{data['total_duration']:.3f}">
<div id="progress"></div><canvas id="bg" width="720" height="1280"></canvas><div id="grain"></div>
<div id="top"><span>SURAJ SINGH</span><span id="scene-count">01 / {len(data['segments']):02d}</span></div>
<div id="keyword"></div><div id="scene-root"></div><div id="captions"></div></div>
<script src="node_modules/gsap/dist/gsap.min.js"></script><script src="wang_engine.js"></script></body></html>"""
    (ROOT/"index.html").write_text(html,encoding="utf-8")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--preview",action="store_true",help="Render first ten scenes only")
    args=ap.parse_args()
    synthesize(preview=args.preview)
    write_html()

if __name__=="__main__": main()
