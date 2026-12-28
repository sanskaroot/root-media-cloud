#!/usr/bin/env python3
"""Y6-Style (@MeanwhileDivy Exact Style) Electric Safety 2.5D Reel Builder (9:16, ~30s).

Uses 8 photorealistic 9:16 plates layered with HyperFrames + GSAP 2.5D camera rigs,
whip-pan motion streaks, Canvas2D lightning arcs & CT coil flow arrows, X-ray beam wipe,
diagonal sunbeams & floating dust motes, +10% locked Azure hi-IN-SwaraNeural voice,
dark tension BGM (sidechaincompress) + zap/whoosh/pop/spark SFX mastered to -14 LUFS.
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

# ~66 words -> ~28.5s at locked +10% storyteller speed (~137.2 WPM)
STORY_SCRIPT = (
    "मिक्सर छूते ही करंट लगा? पर सूखे डंडे से धक्का देना भी हमेशा काम नहीं आता! "
    "बीस मिली-एम्पियर करंट हाथ की नसें जकड़ लेता है, और सौ मिली-एम्पियर जान ले सकता है। "
    "तब साधारण एमसीबी नहीं, बल्कि तीस मिली-एम्पियर वाला आरसीसीबी बचाता है—जो जाने और लौटने वाले करंट का फ़र्क सेकेंड के हिस्से में पकड़कर ट्रिप कर देता है। "
    "महीने में एक बार ये टी बटन दबाइए, और वीडियो परिवार से शेयर कीजिए!"
)

CUTS = [
    {"id": "c1", "plate": "assets/plates/plate_01_mixer.jpg",   "cam": "zoom-in",  "sfx": "zap"},
    {"id": "c2", "plate": "assets/plates/plate_02_stick.jpg",   "cam": "pan-up",   "sfx": "whoosh"},
    {"id": "c3", "plate": "assets/plates/plate_03_xray.jpg",    "cam": "zoom-in",  "sfx": "whoosh"},
    {"id": "c4", "plate": "assets/plates/plate_04_spheres.jpg", "cam": "pan-right","sfx": "pop"},
    {"id": "c5", "plate": "assets/plates/plate_05_rccb.jpg",    "cam": "zoom-in",  "sfx": "whoosh"},
    {"id": "c6", "plate": "assets/plates/plate_06_coil.jpg",    "cam": "zoom-out", "sfx": "whoosh"},
    {"id": "c7", "plate": "assets/plates/plate_07_trip.jpg",    "cam": "shake",    "sfx": "spark"},
    {"id": "c8", "plate": "assets/plates/plate_08_share.jpg",   "cam": "zoom-out", "sfx": "chime"},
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


def make_bgm(path: Path, dur: float):
    """Dark gripping documentary sub-drone + 122 BPM tension pulse."""
    n = int(SR * dur)
    beat_s = 60.0 / 122.0
    samples = []
    for i in range(n):
        t = i / SR
        f0 = 55.0 if (int(t / (beat_s * 8)) % 2 == 0) else 49.0
        drone = math.sin(2 * math.pi * f0 * t) * 0.13 + math.sin(2 * math.pi * f0 * 1.5 * t) * 0.045
        bp = (t % beat_s) / beat_s
        thump = math.sin(2 * math.pi * (92 * math.exp(-bp * 8) + 38) * t) * math.exp(-bp * 9.0) * 0.17
        tick = (math.sin(i * 2.1) * math.exp(-bp * 68.0) * 0.03) if bp < 0.08 else 0.0
        fade = min(1.0, t / 0.35) * min(1.0, max(0.0, (dur - t) / 0.45))
        samples.append((drone + thump + tick) * fade)
    write_wav(path, samples)


def make_sfx():
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    w, p, c, z, sp = (
        AUDIO_DIR / "whoosh.wav",
        AUDIO_DIR / "pop.wav",
        AUDIO_DIR / "chime.wav",
        AUDIO_DIR / "zap.wav",
        AUDIO_DIR / "spark.wav",
    )
    n = int(SR * 0.32)
    write_wav(w, [(0.26 * (math.sin(i*0.17 + math.sin(i*0.008)*12)*0.5 + math.sin(i*0.05)*0.5) + 0.14 * math.sin(2*math.pi*(180+980*(i/n))*(i/SR))) * (math.sin(math.pi*(i/n))**1.8) for i in range(n)])
    n = int(SR * 0.10)
    write_wav(p, [0.46 * math.sin(2*math.pi*(580*math.exp(-(i/SR)*15)+120)*(i/SR)) * math.exp(-(i/SR)*44) for i in range(n)])
    n = int(SR * 0.42)
    write_wav(c, [(0.30 * math.sin(2*math.pi*880*(i/SR)) + 0.22 * math.sin(2*math.pi*1318.5*(i/SR))) * math.exp(-(i/SR)*7.0) for i in range(n)])
    n = int(SR * 0.40)
    write_wav(z, [(0.35 * math.sin(2*math.pi*60*(i/SR)) + 0.28 * math.sin(i*0.65) * (1 if (i//180)%2==0 else -1)) * math.exp(-(i/SR)*4.2) for i in range(n)])
    n = int(SR * 0.30)
    write_wav(sp, [(0.45 * math.sin(2*math.pi*140*(i/SR)) + 0.30 * math.sin(i*0.95)) * math.exp(-(i/SR)*8.5) for i in range(n)])
    return {"whoosh": w, "pop": p, "chime": c, "zap": z, "spark": sp}


def ffprobe_dur(path: Path) -> float:
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        text=True
    ).strip())


def build_html(cuts: list[dict], total_dur: float) -> str:
    plates_html = "".join(
        f'<div class="plate-wrap" id="pw-{c["id"]}"><img class="plate-img" id="pi-{c["id"]}" src="./{c["plate"]}" alt="{c["id"]}"></div>'
        for c in cuts
    )
    js_lines = []
    for i, c in enumerate(cuts):
        t0, t1, d, cid = c["start"], c["end"], c["dur"], c["id"]
        # Continuous 2.5D Ken Burns + Whip-pan entrance/exit
        cam_from, cam_to = {
            "zoom-in":   ("{scale:1.02,x:28,y:0}", "{scale:1.15,x:0,y:-12}"),
            "zoom-out":  ("{scale:1.16,x:-24,y:0}", "{scale:1.02,x:0,y:10}"),
            "pan-up":    ("{scale:1.12,x:0,y:34}", "{scale:1.12,x:0,y:-34}"),
            "pan-right": ("{scale:1.10,x:-34,y:0}", "{scale:1.10,x:34,y:0}"),
            "shake":     ("{scale:1.08,x:-14,y:6}", "{scale:1.16,x:14,y:-6}"),
        }[c["cam"]]
        js_lines.append(f'tl.set("#pw-{cid}",{{opacity:1}},{t0:.3f});')
        js_lines.append(f'tl.fromTo("#pi-{cid}",{cam_from},{cam_to[:-1]},duration:{d:.3f},ease:"none",immediateRender:{"true" if i==0 else "false"}}},{t0:.3f});')
        if i > 0:
            js_lines.append(f'tl.fromTo("#pw-{cid}",{{x:70}},{{x:0,duration:0.22,ease:"power3.out",immediateRender:false}},{t0:.3f});')
        js_lines.append(f'tl.set("#pw-{cid}",{{opacity:0}},{t1:.3f});')

    cuts_json = json.dumps(cuts)
    return f"""<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=720,height=1280,initial-scale=1">
<title>Y6-Style Electric Safety Reel</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@700;800;900&display=swap');
  *{{box-sizing:border-box;margin:0;padding:0}}
  html,body{{width:720px;height:1280px;overflow:hidden;background:#070A0E;color:#FFF;font-family:"Poppins",system-ui,sans-serif}}
  #stage{{position:relative;width:720px;height:1280px;overflow:hidden;background:#070A0E}}
  .plate-wrap{{position:absolute;inset:0;opacity:0;overflow:hidden;z-index:1}}
  .plate-img{{width:100%;height:100%;object-fit:cover;display:block;will-change:transform}}
  .sun-beams{{position:absolute;inset:-280px;z-index:4;pointer-events:none;background:linear-gradient(90deg,transparent 0%,rgba(255,244,210,0.09) 18%,transparent 36%,rgba(255,244,210,0.06) 56%,transparent 76%,rgba(255,244,210,0.08) 92%,transparent 100%);filter:blur(22px)}}
  #fx{{position:absolute;inset:0;width:720px;height:1280px;z-index:6;pointer-events:none}}
  .whip-streak{{position:absolute;inset:0;z-index:14;pointer-events:none;opacity:0;background:linear-gradient(90deg,transparent,rgba(255,255,255,0.42),transparent);filter:blur(12px)}}
  .vignette{{position:absolute;inset:0;z-index:5;pointer-events:none;background:radial-gradient(circle at 50% 48%,transparent 52%,rgba(0,0,0,0.62) 100%)}}
  .watermark{{position:absolute;left:22px;top:24px;z-index:20;font-size:17px;font-weight:800;color:rgba(255,255,255,0.86);text-shadow:0 2px 8px rgba(0,0,0,0.85)}}

  .red-x{{position:absolute;left:50%;top:42%;width:210px;height:210px;z-index:10;opacity:0;transform:translate(-50%,-50%) scale(0);filter:drop-shadow(0 14px 28px rgba(0,0,0,0.75))}}
  .red-x.on{{opacity:1}}
  .xray-beam{{position:absolute;left:-140px;right:-140px;top:260px;height:110px;z-index:10;opacity:0;background:linear-gradient(180deg,transparent,rgba(56,189,248,0.42),rgba(255,255,255,0.85),rgba(56,189,248,0.42),transparent)}}
  .xray-beam.on{{opacity:1}}

  .sph-labels{{position:absolute;inset:0;z-index:10;opacity:0;pointer-events:none}} .sph-labels.on{{opacity:1}}
  .sph-p{{position:absolute;padding:10px 22px;border-radius:999px;font-size:26px;font-weight:900;box-shadow:0 10px 24px rgba(0,0,0,0.6)}}
  .sph-p.c20{{left:44px;top:825px;background:rgba(14,165,233,0.92);color:#FFF;border:2px solid #BAE6FD}}
  .sph-p.c100{{right:46px;top:215px;background:rgba(220,38,38,0.94);color:#FFF;border:2px solid #FCA5A5}}

  .rccb-halo{{position:absolute;left:65.8%;top:44.5%;width:120px;height:120px;border-radius:50%;border:6px solid #FBBF24;box-shadow:0 0 36px 8px rgba(251,191,36,0.85);z-index:10;opacity:0}}
  .rccb-halo.on{{opacity:1}}

  .coil-hud{{position:absolute;left:28px;right:28px;top:110px;z-index:10;display:flex;justify-content:space-between;opacity:0}}
  .coil-hud.on{{opacity:1}}
  .ch-b{{padding:10px 18px;border-radius:12px;font-size:21px;font-weight:900;box-shadow:0 8px 22px rgba(0,0,0,0.6)}}
  .ch-b.in{{background:#EA580C;color:#FFF}} .ch-b.out{{background:#0284C7;color:#FFF}} .ch-b.out.alert{{background:#DC2626}}

  .check-card{{position:absolute;right:26px;top:92px;width:270px;padding:18px 20px;border-radius:14px;background:rgba(252,249,240,0.96);color:#111827;border:2px solid #D6CFC0;box-shadow:0 16px 38px rgba(0,0,0,0.45);z-index:11;opacity:0}}
  .check-card.on{{opacity:1}}
  .ck-row{{display:flex;align-items:center;gap:12px;font-size:19px;font-weight:900;padding:8px 0;border-bottom:1px solid #E5E0D0}}
  .ck-row:last-child{{border-bottom:none}}
  .share-pill{{position:absolute;left:50%;bottom:84px;transform:translateX(-50%);padding:14px 30px;border-radius:999px;background:#16A34A;border:2px solid #86EFAC;color:#FFF;font-size:22px;font-weight:900;box-shadow:0 12px 30px rgba(0,0,0,0.6);z-index:12;opacity:0;white-space:nowrap}}
  .share-pill.on{{opacity:1}}
  .prog{{position:absolute;left:0;right:0;bottom:0;height:5px;background:rgba(255,255,255,0.16);z-index:22}}
  .prog-fill{{height:100%;width:0%;background:linear-gradient(90deg,#F97316,#38BDF8)}}
</style>
</head>
<body>
<div id="stage" data-composition-id="root" data-width="720" data-height="1280" data-start="0" data-duration="{total_dur:.2f}">
  {plates_html}
  <div class="sun-beams" id="sunBeams"></div>
  <div class="vignette"></div>
  <canvas id="fx" width="720" height="1280"></canvas>
  <div class="whip-streak" id="whipStreak"></div>
  <div class="watermark">@sanskaroot</div>

  <svg class="red-x" id="redX" viewBox="0 0 120 120">
    <path d="M24 24 L96 96 M96 24 L24 96" stroke="#FFFFFF" stroke-width="26" stroke-linecap="round"/>
    <path d="M24 24 L96 96 M96 24 L24 96" stroke="#DC2626" stroke-width="18" stroke-linecap="round"/>
  </svg>
  <div class="xray-beam" id="xrayBeam"></div>
  <div class="sph-labels" id="sphLabels"><div class="sph-p c20">20 mA</div><div class="sph-p c100">100 mA ⚡</div></div>
  <div class="rccb-halo" id="rccbHalo"></div>
  <div class="coil-hud" id="coilHud">
    <span class="ch-b in">5.00A ↑</span>
    <span class="ch-b out" id="coilRightLbl">5.00A ↓</span>
  </div>
  <div class="check-card" id="checkCard">
    <div class="ck-row"><svg width="28" height="28" viewBox="0 0 40 40"><rect x="4" y="4" width="32" height="32" rx="6" fill="none" stroke="#111827" stroke-width="3"/><path id="ck0" d="M10 21 L18 29 L32 12" fill="none" stroke="#16A34A" stroke-width="5" stroke-linecap="round" stroke-dasharray="48" stroke-dashoffset="48"/></svg><span>Press 'T' Button</span></div>
    <div class="ck-row"><svg width="28" height="28" viewBox="0 0 40 40"><rect x="4" y="4" width="32" height="32" rx="6" fill="none" stroke="#111827" stroke-width="3"/><path id="ck1" d="M10 21 L18 29 L32 12" fill="none" stroke="#16A34A" stroke-width="5" stroke-linecap="round" stroke-dasharray="48" stroke-dashoffset="48"/></svg><span>Monthly Test</span></div>
    <div class="ck-row"><svg width="28" height="28" viewBox="0 0 40 40"><rect x="4" y="4" width="32" height="32" rx="6" fill="none" stroke="#111827" stroke-width="3"/><path id="ck2" d="M10 21 L18 29 L32 12" fill="none" stroke="#16A34A" stroke-width="5" stroke-linecap="round" stroke-dasharray="48" stroke-dashoffset="48"/></svg><span>30 mA Auto Trip</span></div>
  </div>
  <div class="share-pill" id="sharePill">SHARE WITH FAMILY ✈️</div>
  <div class="prog"><div class="prog-fill" id="pFill"></div></div>
</div>

<script src="./node_modules/gsap/dist/gsap.min.js"></script>
<script src="./reel_engine.js"></script>
<script>
const syncAll=window.createY6Engine({cuts_json},{total_dur:.3f});
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true,onUpdate:()=>syncAll(tl.time())}});
tl.to("#pFill",{{width:"100%",duration:{total_dur:.3f},ease:"none"}},0);
{"".join(js_lines)}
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
        voice_mp3 = AUDIO_DIR / "y6-voice.mp3"
        res = azure_tts.synthesize(
            text=STORY_SCRIPT,
            out_mp3=voice_mp3,
            voice="hi-IN-SwaraNeural",
            emotion="storyteller",
            lang="hi-IN",
        )
        v_dur = ffprobe_dur(voice_mp3)
        print(f"[TTS] y6 storyteller (+10%): {res['engine']} dur={v_dur:.2f}s used={res['monthly_used']}/450000")
        total_dur = round(v_dur + 0.70, 2)
    else:
        voice_mp3 = None
        total_dur = 28.0

    n = len(CUTS)
    cdur = total_dur / n
    cuts = []
    for i, c in enumerate(CUTS):
        st = round(i * cdur, 3)
        en = round((i + 1) * cdur, 3) if i < n - 1 else total_dur
        cuts.append({**c, "start": st, "end": en, "dur": round(en - st, 3)})

    max_shot = max(c["dur"] for c in cuts)
    print(f"[Y6] cuts={n}, avg={cdur:.2f}s, max={max_shot:.2f}s, total={total_dur:.2f}s")
    if max_shot > 5.0:
        raise SystemExit(f"RULE #7 VIOLATION: max cut {max_shot:.2f}s > 5.0s!")

    if args.generate_tts and voice_mp3 is not None:
        bgm_wav = AUDIO_DIR / "y6-bgm.wav"
        make_bgm(bgm_wav, total_dur)
        inputs = ["-i", str(voice_mp3), "-i", str(bgm_wav)]
        filters = [
            f"[0:a]adelay=140|140,apad=whole_dur={total_dur:.2f},atrim=0:{total_dur:.2f},asplit=2[vmain][vsc]",
            f"[1:a]volume=0.86,apad=whole_dur={total_dur:.2f},atrim=0:{total_dur:.2f}[bgm]",
            "[bgm][vsc]sidechaincompress=threshold=0.025:ratio=6:attack=25:release=250[bgm_ducked]",
        ]
        idx = 2
        sfx_labels = []
        for c in cuts:
            inputs += ["-i", str(sfx[c["sfx"]])]
            ms = int(c["start"] * 1000)
            vol = 0.40 if c["sfx"] in {"zap", "spark"} else 0.28
            filters.append(f"[{idx}:a]adelay={ms}|{ms},volume={vol}[s{idx}]")
            sfx_labels.append(f"[s{idx}]")
            idx += 1
        mix_in = "[vmain][bgm_ducked]" + "".join(sfx_labels)
        filters.append(
            f"{mix_in}amix=inputs={len(sfx_labels)+2}:duration=longest:dropout_transition=0,"
            f"apad=whole_dur={total_dur:.2f},atrim=0:{total_dur:.2f},"
            f"loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
        )
        mixed_m4a = AUDIO_DIR / "y6-mixed.m4a"
        subprocess.check_call(
            ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", str(mixed_m4a)]
        )

    out_html = ROOT / "index.html"
    out_html.write_text(build_html(cuts, total_dur), encoding="utf-8")
    (BUILD_DIR / "cuts_manifest.json").write_text(json.dumps({"total_duration": total_dur, "cuts": cuts}, indent=2), encoding="utf-8")
    print(f"[BUILD] Wrote {out_html}")


if __name__ == "__main__":
    main()
