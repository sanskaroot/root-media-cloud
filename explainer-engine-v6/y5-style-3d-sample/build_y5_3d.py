#!/usr/bin/env python3
"""Y5-Style PBR 3D Ballistic Cutaway Sample (9:16 Vertical, Three.js + GSAP + HyperFrames).

Option A proof-of-concept matching Y5.mp4's signature 3D mechanical cutaway & X-ray shots:
- Studio PMREM reflection lightbox (zero flat/plastic materials!)
- Procedural Canvas2D PBR textures: woven Kevlar aramid, brushed ceramic/steel, porous soft foam,
  wet tactical floor, diagonal hazard stripes, live 7-segment 00:03 LED display
- 7 rapid cinematic camera cuts (~3.5s each): Bomb Case -> Shockwave -> X-Ray Ribcage & Lungs ->
  Hard Plate Deflection -> Soft Foam Compression -> 7-Layer Kevlar Shrapnel Stop -> 40 Lakh Lock
- Crisp Y5-style red capsule callouts, 3D curved pointers, subtle camera recoil, white shadow subs
- +10% locked Azure hi-IN-SwaraNeural narration + dark tension sub-BGM + boom/clank/tick/whoosh SFX
"""
import argparse
import json
import math
import struct
import subprocess
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BUILD_DIR = ROOT / "build"
AUDIO_DIR = ROOT / "assets" / "audio"
SHARED_DIR = ROOT.parent.parent / "explainer-engine-v4" / "shared"
sys.path.insert(0, str(SHARED_DIR))

SR = 44100

# ~56 words -> ~25s at locked +10% storyteller speed (~137.2 WPM)
STORY_SCRIPT = (
    "सोचिए... ज़िंदा बम के सामने सिर्फ़ तीन सेकंड बचे हैं! "
    "बम फटते ही उसकी ख़तरनाक शॉकवेव शरीर के आर-पार निकलकर अंदर के फेफड़े फाड़ देती है। "
    "लेकिन इस छत्तीस किलो के बम सूट में लगी हार्ड प्लेट शॉकवेव को वापस उछाल देती है... "
    "पीछे लगा सॉफ्ट फोम झटका सोख लेता है... और केव्लार की परतें छर्रे रोक लेती हैं। "
    "चालीस लाख का कवच... सिर्फ़ एक सेकंड के लिए!"
)

CUTS = [
    {"id": "c1", "badge": "36 KG BOMB SUIT", "sub": "00:03 LIVE THREAT",    "arrow": "down", "sfx": "tick"},
    {"id": "c2", "badge": "SHOCKWAVE",       "sub": "SUPERSONIC BLAST",     "arrow": "none", "sfx": "boom"},
    {"id": "c3", "badge": "INTERNAL X-RAY",  "sub": "LUNG IMPACT SCAN",     "arrow": "left", "sfx": "whoosh"},
    {"id": "c4", "badge": "HARD PLATE",      "sub": "DEFLECTS SHOCKWAVE",   "arrow": "left", "sfx": "clank"},
    {"id": "c5", "badge": "SOFT FOAM",       "sub": "ABSORBS RESIDUAL G",   "arrow": "left", "sfx": "whoosh"},
    {"id": "c6", "badge": "KEVLAR",          "sub": "STOPS METAL SHRAPNEL", "arrow": "left", "sfx": "clank"},
    {"id": "c7", "badge": "40 LAKH",         "sub": "3-LAYER ARMOR SHIELD", "arrow": "down", "sfx": "boom"},
]


def write_wav(path: Path, samples: list[float]):
    with wave.open(str(path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        buf = bytearray()
        for s in samples:
            buf.extend(struct.pack("<h", int(max(-1.0, min(1.0, s)) * 32767)))
        wf.writeframes(bytes(buf))


def make_tension_bgm(path: Path, dur: float):
    """Dark cinematic documentary sub-drone + 120 BPM tactical pulse."""
    n = int(SR * dur)
    beat_s = 0.50
    samples = []
    for i in range(n):
        t = i / SR
        # Deep D1/F1 cinematic tension drone
        f0 = 55.0 if t < dur * 0.55 else 49.0
        drone = (
            math.sin(2 * math.pi * f0 * t) * 0.14
            + math.sin(2 * math.pi * (f0 * 1.5) * t) * 0.05
            + math.sin(2 * math.pi * (f0 * 3.0) * t) * 0.02
        )
        bp = (t % beat_s) / beat_s
        thump = math.sin(2 * math.pi * (95 * math.exp(-bp * 8) + 38) * t) * math.exp(-bp * 9.0) * 0.18
        tick = (math.sin(i * 2.1) * math.exp(-bp * 65.0) * 0.03) if bp < 0.08 else 0.0
        fade = min(1.0, t / 0.4) * min(1.0, max(0.0, (dur - t) / 0.5))
        samples.append((drone + thump + tick) * fade)
    write_wav(path, samples)


def make_sfx():
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    w, b, c, t_wav = (
        AUDIO_DIR / "whoosh.wav",
        AUDIO_DIR / "boom.wav",
        AUDIO_DIR / "clank.wav",
        AUDIO_DIR / "tick.wav",
    )
    n = int(SR * 0.36)
    write_wav(w, [(0.28 * (math.sin(i*0.16 + math.sin(i*0.008)*12)*0.5 + math.sin(i*0.05)*0.5) + 0.14 * math.sin(2*math.pi*(160+920*(i/n))*(i/SR))) * (math.sin(math.pi*(i/n))**1.8) for i in range(n)])
    n = int(SR * 0.75)
    write_wav(b, [(0.62 * math.sin(2*math.pi*(115*math.exp(-(i/SR)*6.5)+32)*(i/SR)) + 0.20 * math.sin(i*0.37)*math.exp(-(i/SR)*9)) * math.exp(-(i/SR)*3.8) for i in range(n)])
    n = int(SR * 0.22)
    write_wav(c, [(0.40 * math.sin(2*math.pi*1420*(i/SR)) + 0.30 * math.sin(2*math.pi*2180*(i/SR)) + 0.20 * math.sin(2*math.pi*3120*(i/SR))) * math.exp(-(i/SR)*18.0) for i in range(n)])
    n = int(SR * 0.12)
    write_wav(t_wav, [0.50 * math.sin(2*math.pi*2200*(i/SR)) * math.exp(-(i/SR)*52.0) for i in range(n)])
    return {"whoosh": w, "boom": b, "clank": c, "tick": t_wav}


def ffprobe_dur(path: Path) -> float:
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        text=True
    ).strip())


def group_captions(word_timings: list[dict]) -> list[dict]:
    chunks = []
    size = 4
    for i in range(0, len(word_timings), size):
        grp = word_timings[i : i + size]
        if len(grp) == 1 and chunks:
            chunks[-1]["words"].extend(grp)
            chunks[-1]["end"] = grp[-1]["end"]
        else:
            chunks.append({"start": grp[0]["start"], "end": grp[-1]["end"], "words": list(grp)})
    return chunks


def build_html(cuts: list[dict], captions: list[dict], total_dur: float) -> str:
    cuts_json = json.dumps(cuts)
    caps_json = json.dumps(captions, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=720,height=1280,initial-scale=1">
<title>Y5-Style PBR 3D Cutaway Sample</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@700;800;900&family=Poppins:wght@700;800;900&display=swap');
  *{{box-sizing:border-box;margin:0;padding:0}}
  html,body{{width:720px;height:1280px;overflow:hidden;background:#06080B;color:#FFF;font-family:"Poppins","Noto Sans Devanagari",system-ui,sans-serif}}
  #stage{{position:relative;width:720px;height:1280px;overflow:hidden;background:#06080B}}
  #gl{{position:absolute;inset:0;width:720px;height:1280px;display:block;z-index:1}}
  .vignette{{position:absolute;inset:0;z-index:2;pointer-events:none;background:radial-gradient(circle at 50% 45%,transparent 48%,rgba(0,0,0,0.72) 100%)}}
  .film-bar-top,.film-bar-bot{{position:absolute;left:0;right:0;height:28px;background:#000;z-index:15}}
  .film-bar-top{{top:0}} .film-bar-bot{{bottom:0}}
  .top-tag{{position:absolute;top:48px;left:50%;transform:translateX(-50%);z-index:10;text-align:center}}
  .red-pill{{display:inline-block;padding:10px 26px;border-radius:10px;background:linear-gradient(135deg,#DC2626,#991B1B);border:2px solid rgba(255,255,255,0.28);font-size:32px;font-weight:900;letter-spacing:1.5px;box-shadow:0 12px 32px rgba(220,38,38,0.55)}}
  .sub-lbl{{margin-top:8px;font-size:14px;font-weight:800;letter-spacing:2.5px;color:#CBD5E1;text-shadow:0 2px 8px rgba(0,0,0,0.9)}}
  .ptr-arrow{{position:absolute;left:50%;top:162px;transform:translateX(-50%);width:90px;height:90px;z-index:9;opacity:0}}
  .ptr-arrow.on{{opacity:1}}
  .sub-wrap{{position:absolute;left:42px;right:42px;bottom:146px;z-index:12;text-align:center}}
  .sub-text{{font-size:31px;font-weight:800;line-height:1.35;color:#FFFFFF;text-shadow:0 3px 12px rgba(0,0,0,0.98),0 0 4px rgba(0,0,0,1)}}
  .sw{{display:inline-block;margin:0 4px}} .sw.hi{{color:#FBBF24;transform:scale(1.06)}}
  .prog{{position:absolute;left:0;right:0;bottom:28px;height:4px;background:rgba(255,255,255,0.12);z-index:16}}
  .prog-fill{{height:100%;width:0%;background:linear-gradient(90deg,#DC2626,#FBBF24)}}
</style>
</head>
<body>
<div id="stage" data-composition-id="root" data-width="720" data-height="1280" data-start="0" data-duration="{total_dur:.2f}">
  <canvas id="gl" width="720" height="1280"></canvas>
  <div class="vignette"></div>
  <div class="film-bar-top"></div>
  <div class="top-tag">
    <div class="red-pill" id="badgeEl">36 KG BOMB SUIT</div>
    <div class="sub-lbl" id="subLbl">00:03 LIVE THREAT</div>
  </div>
  <svg class="ptr-arrow" id="ptrArrow" viewBox="0 0 100 100" fill="none">
    <path d="M50 10 V76 M28 54 L50 80 L72 54" stroke="#FBBF24" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
  </svg>
  <div class="sub-wrap"><div class="sub-text" id="subText"></div></div>
  <div class="prog"><div class="prog-fill" id="pFill"></div></div>
  <div class="film-bar-bot"></div>
</div>

<script src="./node_modules/three/build/three.min.js"></script>
<script src="./node_modules/gsap/dist/gsap.min.js"></script>
<script src="./scene3d.js"></script>
<script>
const syncAll=window.createY5Scene3D(document.getElementById("gl"),{cuts_json},{caps_json},{total_dur:.3f});
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true,onUpdate:()=>syncAll(tl.time())}});
tl.to("#pFill",{{width:"100%",duration:{total_dur:.3f},ease:"none"}},0);
syncAll(0);
window.__timelines.root=tl;
</script>
</body>
</html>"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate-tts", action="store_true")
    args = parser.parse_args()

    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    sfx = make_sfx()

    import azure_tts
    if args.generate_tts:
        voice_mp3 = AUDIO_DIR / "y5-3d-voice.mp3"
        res = azure_tts.synthesize(
            text=STORY_SCRIPT,
            out_mp3=voice_mp3,
            voice="hi-IN-SwaraNeural",
            emotion="storyteller",
            lang="hi-IN",
        )
        v_dur = ffprobe_dur(voice_mp3)
        total_dur = round(v_dur + 0.75, 2)
        word_timings = azure_tts.align_word_timings(
            STORY_SCRIPT, v_dur, voice="hi-IN-SwaraNeural", rate="+10%", existing_boundaries=res.get("boundaries")
        )
        for w in word_timings:
            w["start"] = round(w["start"] + 0.14, 3)
            w["end"] = round(w["end"] + 0.14, 3)
    else:
        voice_mp3 = None
        total_dur = 25.0
        words = STORY_SCRIPT.split()
        word_timings = azure_tts.align_word_timings(
            STORY_SCRIPT, 24.3, existing_boundaries=[{"offset_s": i*(24.3/len(words)), "duration_s": (24.3/len(words))*0.9, "text": w} for i, w in enumerate(words)]
        )

    n = len(CUTS)
    cdur = total_dur / n
    cuts = []
    for i, c in enumerate(CUTS):
        st = round(i * cdur, 3)
        en = round((i + 1) * cdur, 3) if i < n - 1 else total_dur
        cuts.append({**c, "start": st, "end": en, "dur": round(en - st, 3)})

    max_shot = max(c["dur"] for c in cuts)
    print(f"[Y5-3D] cuts={n}, avg={cdur:.2f}s, max={max_shot:.2f}s, total={total_dur:.2f}s")
    if max_shot > 5.0:
        raise SystemExit(f"RULE #7 VIOLATION: max cut {max_shot:.2f}s > 5.0s!")

    if args.generate_tts and voice_mp3 is not None:
        bgm_wav = AUDIO_DIR / "y5-3d-bgm.wav"
        make_tension_bgm(bgm_wav, total_dur)
        inputs = ["-i", str(voice_mp3), "-i", str(bgm_wav)]
        filters = [
            f"[0:a]adelay=140|140,apad=whole_dur={total_dur:.2f},atrim=0:{total_dur:.2f},asplit=2[vmain][vsc]",
            f"[1:a]volume=0.85,apad=whole_dur={total_dur:.2f},atrim=0:{total_dur:.2f}[bgm]",
            "[bgm][vsc]sidechaincompress=threshold=0.025:ratio=6:attack=25:release=250[bgm_ducked]",
        ]
        idx = 2
        sfx_labels = []
        for c in cuts:
            inputs += ["-i", str(sfx[c["sfx"]])]
            ms = int(c["start"] * 1000)
            vol = 0.42 if c["sfx"] in {"boom", "clank"} else 0.28
            filters.append(f"[{idx}:a]adelay={ms}|{ms},volume={vol}[s{idx}]")
            sfx_labels.append(f"[s{idx}]")
            idx += 1
        mix_in = "[vmain][bgm_ducked]" + "".join(sfx_labels)
        filters.append(
            f"{mix_in}amix=inputs={len(sfx_labels)+2}:duration=longest:dropout_transition=0,"
            f"apad=whole_dur={total_dur:.2f},atrim=0:{total_dur:.2f},"
            f"loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
        )
        mixed_m4a = AUDIO_DIR / "y5-3d-mixed.m4a"
        subprocess.check_call(
            ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", str(mixed_m4a)]
        )

    captions = group_captions(word_timings)
    out_html = ROOT / "index.html"
    out_html.write_text(build_html(cuts, captions, total_dur), encoding="utf-8")
    (BUILD_DIR / "cuts_manifest.json").write_text(json.dumps({"total_duration": total_dur, "cuts": cuts}, indent=2), encoding="utf-8")
    print(f"[BUILD] Wrote {out_html}")


if __name__ == "__main__":
    main()
