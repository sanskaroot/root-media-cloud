#!/usr/bin/env python3
"""Claude AI Masterclass v4.3 — Documentary Story-Flow + Live Kinetic Typing + Ambient Background.

Upgrades over v4.2:
1. UNBROKEN STORYTELLER VOICE: Entire hook script synthesized in ONE continuous Azure SSML
   `storyteller` call (zero choppy inter-sentence gaps, natural documentary narration flow).
2. LIVE TYPING & MOVING TEXT ON EVERY SHOT: Character-by-character typewriter effect with
   blinking cursor on kickers/subtitles/prompts, plus word/pill kinetic spring reveals.
3. TOPIC-RELATED MOVING BACKGROUND: Floating parallax AI/code/design glyphs (`</>`, `{ }`,
   `AI`, `WEB`, `PLAN`, `DOC`, `⚡`, `📊`, `🌐`, `💡`), rotating orbit rings, and moving
   data-stream streaks so the entire frame feels alive on every single second.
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
sys.path.insert(0, str(ROOT.parent / "shared"))

SR = 44100

# Single unbroken, tightly connected Hindi documentary hook
STORY_SCRIPT = (
    "ज़रा सोचिए... आप रात को अपने कंप्यूटर के सामने बैठे हैं। "
    "दिमाग़ में एक शानदार बिज़नेस आइडिया है, लेकिन न वेबसाइट है, न डेवलपर, न डिज़ाइनर... और न ही कोई बड़ी टीम। "
    "अब मान लीजिए, आप बस एक एआई को अपनी भाषा में समझाते हैं कि आपको क्या चाहिए... "
    "और कुछ ही पलों में आपके सामने लाइव वेबसाइट डिज़ाइन, पूरा बिज़नेस प्लान, चमकती हुई प्रेज़ेंटेशन "
    "और काम करने लायक़ तैयार कोड मौजूद है। "
    "यही वो पल है जब सवाल उठता है... क्या एआई सिर्फ़ सवालों के जवाब देने वाली एक मशीन है? "
    "या फिर यह आपका रिसर्चर, राइटर, प्रोग्रामर, डिज़ाइनर... और हर वक़्त साथ रहने वाला डिजिटल असिस्टेंट भी बन सकता है? "
    "आज हम बात कर रहे हैं क्लाउड एआई की—लेकिन यह कोई साधारण परिचय नहीं है। "
    "इस वीडियो के अंत तक आप सीख जाएँगे कि एआई से सिर्फ़ बातचीत नहीं, बल्कि असली काम कैसे करवाया जाता है। "
    "आस्क लेस... क्रिएट मोर! चलिए, इस सफ़र की शुरुआत करते हैं।"
)

# 18 distinct rapid-cut kinetic shots mapped evenly across exact measured voice duration
SHOT_DEFS = [
    {"id": "sh01", "cam": "zoom-in",   "sfx": "whoosh", "kind": "timer",      "top": "ज़रा सोचिए…", "main": "03:00:00", "sub": "आप रात को कंप्यूटर के सामने बैठे हैं"},
    {"id": "sh02", "cam": "pan-left",  "sfx": "pop",    "kind": "strike",     "top": "एक आइडिया है, पर आपके पास नहीं है…", "items": ["❌ वेबसाइट", "❌ डेवलपर", "❌ बड़ी टीम"]},
    {"id": "sh03", "cam": "zoom-in",   "sfx": "whoosh", "kind": "typing",     "top": "बस अपनी भाषा में लिखिए…", "text": "मेरे लिए एक आधुनिक बिजनेस वेबसाइट और पूरा प्लान बनाओ…"},
    {"id": "sh04", "cam": "zoom-in",   "sfx": "pop",    "kind": "click-btn",  "top": "और कुछ ही पलों में…", "btn": "GENERATE ⚡"},
    {"id": "sh05", "cam": "pan-right", "sfx": "chime",  "kind": "flash-card", "icon": "🌐", "color": "#2F80FF", "title": "WEBSITE DESIGN", "sub": "लाइव और आधुनिक लेआउट तैयार!"},
    {"id": "sh06", "cam": "zoom-out",  "sfx": "chime",  "kind": "flash-card", "icon": "📊", "color": "#FFC83D", "title": "BUSINESS PLAN", "sub": "रणनीति और चमकती प्रेज़ेंटेशन"},
    {"id": "sh07", "cam": "pan-left",  "sfx": "chime",  "kind": "flash-card", "icon": "💻", "color": "#22C55E", "title": "WORKING CODE", "sub": "काम करने लायक़ तैयार कोड!"},
    {"id": "sh08", "cam": "zoom-in",   "sfx": "whoosh", "kind": "big-q",      "top": "यही वो पल है, जब सवाल उठता है…", "main": "?", "sub": "क्या AI सिर्फ़ जवाब देने वाली मशीन है?"},
    {"id": "sh09", "cam": "pan-right", "sfx": "pop",    "kind": "role",       "icon": "🔍", "color": "#2F80FF", "title": "RESEARCHER", "sub": "गहरी खोज और सटीक तथ्य"},
    {"id": "sh10", "cam": "pan-left",  "sfx": "pop",    "kind": "role",       "icon": "✍️", "color": "#FFC83D", "title": "WRITER", "sub": "दमदार स्क्रिप्ट और रिपोर्ट"},
    {"id": "sh11", "cam": "zoom-in",   "sfx": "pop",    "kind": "role",       "icon": "💻", "color": "#22C55E", "title": "PROGRAMMER", "sub": "वेबसाइट और ऑटोमेशन ऐप्स"},
    {"id": "sh12", "cam": "pan-right", "sfx": "pop",    "kind": "role",       "icon": "🎨", "color": "#A78BFA", "title": "DESIGNER", "sub": "आधुनिक UI और स्लाइड्स"},
    {"id": "sh13", "cam": "zoom-out",  "sfx": "pop",    "kind": "role",       "icon": "⚡", "color": "#FF5C5C", "title": "ASSISTANT", "sub": "हर वक़्त साथ रहने वाला साथी"},
    {"id": "sh14", "cam": "zoom-in",   "sfx": "whoosh", "kind": "hero",       "l1": "CLAUDE", "l2": "AI", "sub": "ANTHROPIC का शक्तिशाली AI ASSISTANT"},
    {"id": "sh15", "cam": "pan-left",  "sfx": "whoosh", "kind": "neq",        "left": "साधारण परिचय", "right": "MASTERCLASS"},
    {"id": "sh16", "cam": "zoom-in",   "sfx": "chime",  "kind": "zero-pro",   "left": "ZERO", "right": "PRO", "sub": "सिर्फ़ बातचीत नहीं — असली काम!"},
    {"id": "sh17", "cam": "pan-right", "sfx": "chime",  "kind": "pillars",    "items": ["सही Context", "स्पष्ट Prompt", "असली Output"]},
    {"id": "sh18", "cam": "zoom-out",  "sfx": "whoosh", "kind": "hero",       "l1": "ASK LESS.", "l2": "CREATE MORE.", "sub": "चलिए, इस सफ़र की शुरुआत करते हैं! 🚀"},
]

AMBIENT_GLYPHS = [
    ("</>", 8, 16, 26, "#2F80FF", 1.0),
    ("{ }", 88, 22, 24, "#FFC83D", -0.8),
    ("AI", 18, 76, 32, "#22C55E", 0.7),
    ("PLAN", 82, 74, 18, "#93C5FD", -1.1),
    ("CODE", 74, 12, 18, "#A78BFA", 0.9),
    ("WEB", 12, 46, 20, "#FFC83D", 0.6),
    ("DOC", 91, 48, 19, "#2F80FF", -0.7),
    ("⚡", 28, 18, 28, "#FFC83D", 1.3),
    ("📊", 68, 80, 28, "#2F80FF", -0.9),
    ("🌐", 52, 11, 26, "#22C55E", 0.8),
    ("💡", 38, 84, 26, "#FFC83D", -1.0),
    ("⌘", 60, 72, 34, "#A78BFA", 1.2),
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


def make_sfx():
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    w, p, c = AUDIO_DIR / "whoosh.wav", AUDIO_DIR / "pop.wav", AUDIO_DIR / "chime.wav"
    n = int(SR * 0.36)
    write_wav(w, [(0.24 * (math.sin(i*0.17 + math.sin(i*0.008)*12)*0.5 + math.sin(i*0.05)*0.5) + 0.14 * math.sin(2*math.pi*(180+980*(i/n))*(i/SR))) * (math.sin(math.pi*(i/n))**1.8) for i in range(n)])
    n = int(SR * 0.10)
    write_wav(p, [0.42 * math.sin(2*math.pi*(580*math.exp(-(i/SR)*15)+120)*(i/SR)) * math.exp(-(i/SR)*44) for i in range(n)])
    n = int(SR * 0.42)
    write_wav(c, [(0.30 * math.sin(2*math.pi*880*(i/SR)) + 0.22 * math.sin(2*math.pi*1318.5*(i/SR))) * math.exp(-(i/SR)*7.0) for i in range(n)])
    return {"whoosh": w, "pop": p, "chime": c}


def ffprobe_dur(path: Path) -> float:
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        text=True
    ).strip())


def shot_markup(sh: dict, typing_list: list[dict], t0: float, d: float) -> str:
    k = sh["kind"]
    sid = sh["id"]

    def reg_type(suffix: str, text: str, delay_frac: float = 0.04, span_frac: float = 0.56) -> str:
        eid = f"{sid}-{suffix}"
        typing_list.append({
            "el": eid,
            "start": round(t0 + d * delay_frac, 3),
            "dur": round(max(0.45, d * span_frac), 3),
            "text": text,
        })
        return f'<span id="{eid}"></span><span class="caret-sm"></span>'

    if k == "timer":
        top_html = reg_type("top", sh["top"], 0.02, 0.36)
        sub_html = reg_type("sub", sh["sub"], 0.16, 0.58)
        return (
            f'<div class="kicker live-move">{top_html}</div>'
            f'<div class="digital-clock" id="{sid}-clk">03:00:00</div>'
            f'<div class="gold-sub live-move">{sub_html}</div>'
        )
    if k == "strike":
        top_html = reg_type("top", sh["top"], 0.02, 0.42)
        pills = "".join(f'<div class="strike-pill pop-item">{x}</div>' for x in sh["items"])
        return f'<div class="kicker live-move">{top_html}</div><div class="strike-row">{pills}</div>'
    if k == "typing":
        top_html = reg_type("top", sh["top"], 0.02, 0.35)
        prompt_id = f"{sid}-txt"
        typing_list.append({"el": prompt_id, "start": round(t0 + 0.15, 3), "dur": round(d * 0.72, 3), "text": sh["text"]})
        return (
            f'<div class="kicker live-move">{top_html}</div>'
            f'<div class="ui-win"><div class="ui-bar"><span class="dot r"></span><span class="dot y"></span><span class="dot g"></span>'
            f'<span style="margin-left:10px;">PROMPT INPUT • LIVE</span></div>'
            f'<div class="ui-body"><div class="prompt-box"><span id="{prompt_id}"></span><span class="caret"></span></div></div></div>'
        )
    if k == "click-btn":
        top_html = reg_type("top", sh["top"], 0.02, 0.42)
        return (
            f'<div class="kicker live-move">{top_html}</div>'
            f'<div class="big-btn-wrap"><div class="big-gen-btn" id="{sid}-btn">{sh["btn"]}</div>'
            f'<svg class="big-cursor" id="{sid}-cur" viewBox="0 0 32 32" fill="none">'
            f'<path d="M5 3L27 14L17 18L13 28L5 3Z" fill="#FFF" stroke="#07122B" stroke-width="2.4" stroke-linejoin="round"/></svg></div>'
        )
    if k == "flash-card":
        sub_html = reg_type("sub", sh["sub"], 0.16, 0.56)
        return (
            f'<div class="flash-card pop-item" style="border-color:{sh["color"]};box-shadow:0 0 48px {sh["color"]}55;">'
            f'<div class="flash-icon">{sh["icon"]}</div>'
            f'<div class="flash-title" style="color:{sh["color"]};">{sh["title"]}</div>'
            f'<div class="flash-sub live-move">{sub_html}</div></div>'
        )
    if k == "big-q":
        top_html = reg_type("top", sh["top"], 0.02, 0.40)
        sub_html = reg_type("sub", sh["sub"], 0.18, 0.56)
        return f'<div class="kicker live-move">{top_html}</div><div class="big-q pop-item">{sh["main"]}</div><div class="gold-sub live-move">{sub_html}</div>'
    if k == "role":
        sub_html = reg_type("sub", sh["sub"], 0.16, 0.55)
        return (
            f'<div class="role-hero pop-item" style="border-color:{sh["color"]};">'
            f'<div class="role-big-icon">{sh["icon"]}</div>'
            f'<div class="role-hero-title" style="color:{sh["color"]};">{sh["title"]}</div>'
            f'<div class="flash-sub live-move">{sub_html}</div></div>'
        )
    if k == "hero":
        sub_html = reg_type("sub", sh["sub"], 0.18, 0.56)
        return (
            f'<div class="hero-l1 pop-item">{sh["l1"]}</div>'
            f'<div class="hero-l2 pop-item">{sh["l2"]}</div>'
            f'<div class="hero-sub live-move">{sub_html}</div>'
        )
    if k == "neq":
        return (
            f'<div class="neq-row">'
            f'<div class="neq-box bad pop-item">{sh["left"]}</div>'
            f'<div class="neq-sym pop-item">≠</div>'
            f'<div class="neq-box good pop-item">{sh["right"]}</div></div>'
        )
    if k == "zero-pro":
        sub_html = reg_type("sub", sh["sub"], 0.20, 0.55)
        return (
            f'<div class="zp-row">'
            f'<div class="zp-w red pop-item">{sh["left"]}</div>'
            f'<svg width="160" height="70" viewBox="0 0 160 70" fill="none">'
            f'<path class="zp-arr" d="M8 35 H140 M112 12 L144 35 L112 58" stroke="#FFC83D" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="260" stroke-dashoffset="260"/></svg>'
            f'<div class="zp-w gold pop-item">{sh["right"]}</div></div>'
            f'<div class="hero-sub live-move">{sub_html}</div>'
        )
    if k == "pillars":
        cards = "".join(
            f'<div class="pil-card pop-item"><svg width="56" height="56" viewBox="0 0 64 64" fill="none">'
            f'<circle cx="32" cy="32" r="28" stroke="#22C55E" stroke-width="4" fill="rgba(34,197,94,0.14)"/>'
            f'<path class="p-chk" d="M20 33 L28 41 L45 23" stroke="#22C55E" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="48" stroke-dashoffset="48"/>'
            f'</svg><div class="pil-t">{x}</div></div>'
            for x in sh["items"]
        )
        return f'<div class="pil-row">{cards}</div>'
    return ""


def build_html(shots: list[dict], total_dur: float) -> str:
    sections = []
    typing_defs: list[dict] = []
    for sh in shots:
        markup = shot_markup(sh, typing_defs, sh["start"], sh["dur"])
        sections.append(f'<section class="shot" id="{sh["id"]}"><div class="cam-rig" id="{sh["id"]}-cam">{markup}</div></section>')

    ambient_html = []
    for idx, (label, left_pct, top_pct, size, color, _speed) in enumerate(AMBIENT_GLYPHS):
        ambient_html.append(
            f'<div class="amb-chip" id="amb-{idx}" style="left:{left_pct}%;top:{top_pct}%;font-size:{size}px;color:{color};border-color:{color}55;">{label}</div>'
        )
    ambient_meta = json.dumps(
        [{"id": f"amb-{i}", "sp": sp, "phase": i * 0.9} for i, (*_, sp) in enumerate(AMBIENT_GLYPHS)]
    )

    shot_js_lines = []
    timer_id = None
    for i, sh in enumerate(shots):
        t0, t1, d = sh["start"], sh["end"], sh["dur"]
        sid = sh["id"]
        cam_from, cam_to = {
            "zoom-in":   ("{scale:1.0,x:0}", "{scale:1.12,x:0}"),
            "zoom-out":  ("{scale:1.14,x:0}", "{scale:1.0,x:0}"),
            "pan-left":  ("{scale:1.08,x:32}", "{scale:1.08,x:-32}"),
            "pan-right": ("{scale:1.08,x:-32}", "{scale:1.08,x:32}"),
        }[sh["cam"]]

        shot_js_lines.append(f'tl.set("#{sid}",{{opacity:1}},{t0:.3f});')
        shot_js_lines.append(f'tl.fromTo("#{sid}-cam",{cam_from},{cam_to[:-1]},duration:{d:.3f},ease:"none",immediateRender:{"true" if i==0 else "false"}}},{t0:.3f});')
        shot_js_lines.append(f'tl.fromTo("#{sid} .pop-item",{{y:28,scale:0.9,opacity:0}},{{y:0,scale:1,opacity:1,duration:0.42,stagger:0.12,ease:"back.out(1.6)",immediateRender:{"true" if i==0 else "false"}}},{t0+0.04:.3f});')

        if i > 0:
            shot_js_lines.append(f'tl.fromTo("#sweep",{{x:0}},{{x:2080,duration:0.55,ease:"power2.inOut",immediateRender:false}},{max(0, t0-0.12):.3f});')
        else:
            shot_js_lines.append('tl.fromTo("#sweep",{x:0},{x:2080,duration:0.55,ease:"power2.inOut"},0.02);')

        if sh["kind"] == "timer":
            timer_id = f"{sid}-clk"
        elif sh["kind"] == "click-btn":
            shot_js_lines.append(f'tl.to("#{sid}-cur",{{x:110,y:-18,duration:{d*0.55:.3f},ease:"power2.inOut"}},{t0+0.2:.3f});')
            shot_js_lines.append(f'tl.to("#{sid}-btn",{{scale:0.9,duration:0.1,yoyo:true,repeat:1}},{t0+d*0.6:.3f});')
        elif sh["kind"] == "zero-pro":
            shot_js_lines.append(f'tl.to("#{sid} .zp-arr",{{strokeDashoffset:0,duration:{min(0.65, d*0.45):.3f},ease:"power2.out"}},{t0+0.2:.3f});')
        elif sh["kind"] == "pillars":
            shot_js_lines.append(f'tl.to("#{sid} .p-chk",{{strokeDashoffset:0,duration:0.45,stagger:0.18,ease:"power2.out"}},{t0+0.25:.3f});')

        shot_js_lines.append(f'tl.set("#{sid}",{{opacity:0}},{t1:.3f});')

    typing_json = json.dumps(typing_defs, ensure_ascii=False)
    timer_js = f'const tEl=document.getElementById("{timer_id}");' if timer_id else "const tEl=null;"
    timer_upd = (
        f'if(tEl&&t<={shots[0]["end"]:.3f}){{const p=Math.min(1,t/{shots[0]["dur"]:.3f});'
        f'const s=Math.max(10,Math.round(10800*(1-p*0.999)));'
        f'tEl.textContent=`${{String(Math.floor(s/3600)).padStart(2,"0")}}:${{String(Math.floor((s%3600)/60)).padStart(2,"0")}}:${{String(s%60).padStart(2,"0")}}`;}}'
        if timer_id else ""
    )

    return f"""<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1280,height=720,initial-scale=1">
<title>Claude AI Masterclass v4.3 — Story-Flow &amp; Live Kinetic Typing Hook</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@600;700;800;900&family=Poppins:wght@700;800;900&display=swap');
  *{{box-sizing:border-box;margin:0;padding:0}}
  html,body{{width:1280px;height:720px;overflow:hidden;background:#07122B;color:#FFF;font-family:"Poppins","Noto Sans Devanagari",system-ui,sans-serif}}
  #stage{{position:relative;width:1280px;height:720px;overflow:hidden;background:radial-gradient(circle at 50% 44%,rgba(47,128,255,0.34),rgba(47,128,255,0.06) 44%,transparent 74%),linear-gradient(155deg,#07122B,#0A1C42 52%,#050C1F)}}
  .grid-floor{{position:absolute;inset:-90px;z-index:0;background-image:linear-gradient(rgba(27,58,107,0.68) 1px,transparent 1px),linear-gradient(90deg,rgba(27,58,107,0.68) 1px,transparent 1px);background-size:54px 54px;transform:perspective(620px) rotateX(24deg);transform-origin:50% 66%;opacity:0.55}}
  #particles{{position:absolute;inset:0;width:1280px;height:720px;z-index:1;pointer-events:none}}
  .ambient-layer{{position:absolute;inset:0;z-index:2;pointer-events:none;overflow:hidden}}
  .orbit-ring{{position:absolute;left:50%;top:50%;width:660px;height:660px;margin:-330px 0 0 -330px;border-radius:50%;border:1.5px dashed rgba(47,128,255,0.28)}}
  .orbit-ring.r2{{width:920px;height:920px;margin:-460px 0 0 -460px;border:1px solid rgba(255,200,61,0.16)}}
  .stream-line{{position:absolute;left:-240px;width:420px;height:2px;background:linear-gradient(90deg,transparent,rgba(47,128,255,0.75),rgba(255,200,61,0.65),transparent);opacity:0.55}}
  .amb-chip{{position:absolute;padding:8px 14px;border-radius:12px;border:1.5px solid rgba(47,128,255,0.35);background:rgba(11,27,63,0.42);font-weight:900;letter-spacing:1.5px;opacity:0.28;backdrop-filter:blur(2px)}}
  .light-sweep{{position:absolute;top:-120px;left:-420px;width:320px;height:980px;z-index:18;pointer-events:none;background:linear-gradient(90deg,transparent,rgba(255,255,255,0.22),transparent);transform:rotate(22deg)}}
  .brand-bug{{position:absolute;left:34px;top:24px;z-index:25;font-size:13px;font-weight:800;letter-spacing:3px;color:rgba(255,255,255,0.72)}} .brand-bug span{{color:#FFC83D}}
  .shot{{position:absolute;inset:0;z-index:6;opacity:0;pointer-events:none;display:flex;align-items:center;justify-content:center}}
  .cam-rig{{width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:48px 72px;text-align:center}}
  .kicker{{font-size:32px;font-weight:800;color:#93C5FD;margin-bottom:18px;min-height:46px}}
  .digital-clock{{font-size:132px;font-weight:900;letter-spacing:4px;line-height:1;padding:22px 48px;border-radius:26px;background:rgba(11,27,63,0.84);border:2.5px solid #2F80FF;text-shadow:0 0 38px rgba(47,128,255,0.9);box-shadow:0 24px 60px rgba(0,0,0,0.5)}}
  .gold-sub{{margin-top:24px;font-size:36px;font-weight:800;color:#FFC83D;min-height:50px}}
  .strike-row{{display:flex;gap:24px;margin-top:16px}} .strike-pill{{padding:22px 34px;border-radius:20px;font-size:38px;font-weight:900;background:rgba(255,92,92,0.18);border:2.5px solid #FF5C5C;color:#FFFFFF;box-shadow:0 12px 32px rgba(255,92,92,0.22)}}
  .ui-win{{width:920px;border-radius:22px;overflow:hidden;background:rgba(10,22,48,0.95);border:2px solid #2F80FF;box-shadow:0 28px 70px rgba(0,0,0,0.6)}}
  .ui-bar{{display:flex;align-items:center;padding:14px 20px;background:rgba(20,38,76,0.96);border-bottom:1px solid rgba(255,255,255,0.12);font-size:14px;font-weight:800;color:#93C5FD}}
  .dot{{width:12px;height:12px;border-radius:50%;display:inline-block;margin-right:7px}} .dot.r{{background:#FF5C5C}} .dot.y{{background:#FFC83D}} .dot.g{{background:#22C55E}}
  .ui-body{{padding:38px 40px}} .prompt-box{{min-height:112px;padding:22px 26px;border-radius:16px;background:#050D21;border:2px solid #FFC83D;font-size:30px;font-weight:800;text-align:left;line-height:1.4}}
  .caret{{display:inline-block;width:5px;height:32px;background:#FFC83D;vertical-align:middle;margin-left:5px}}
  .caret-sm{{display:inline-block;width:4px;height:28px;background:#FFC83D;vertical-align:middle;margin-left:5px;border-radius:2px}}
  .big-btn-wrap{{position:relative;margin-top:26px}} .big-gen-btn{{padding:26px 68px;border-radius:22px;background:linear-gradient(90deg,#2F80FF,#FFC83D);color:#07122B;font-size:48px;font-weight:900;box-shadow:0 0 46px rgba(47,128,255,0.6)}}
  .big-cursor{{position:absolute;left:180px;top:92px;width:54px;height:54px;filter:drop-shadow(0 8px 14px rgba(0,0,0,0.65))}}
  .flash-card,.role-hero{{padding:48px 72px;border-radius:28px;background:rgba(11,27,63,0.92);border:3px solid #2F80FF;min-width:680px}}
  .flash-icon,.role-big-icon{{font-size:84px;margin-bottom:14px}} .flash-title,.role-hero-title{{font-size:66px;font-weight:900;letter-spacing:1px;line-height:1.05}} .flash-sub{{margin-top:16px;font-size:30px;font-weight:700;color:#CBD5E1;min-height:42px}}
  .big-q{{font-size:170px;font-weight:900;line-height:0.95;color:#FFC83D;text-shadow:0 0 48px rgba(255,200,61,0.75)}}
  .hero-l1{{font-size:102px;font-weight:900;line-height:1.04;color:#FFF}} .hero-l2{{font-size:112px;font-weight:900;line-height:1.04;color:#FFC83D;text-shadow:0 0 48px rgba(255,200,61,0.65)}} .hero-sub{{margin-top:24px;font-size:32px;font-weight:800;color:#93C5FD;min-height:44px}}
  .neq-row{{display:flex;align-items:center;gap:34px}} .neq-box{{padding:38px 54px;border-radius:24px;font-size:46px;font-weight:900;background:rgba(11,27,63,0.92)}} .neq-box.bad{{border:3px solid #FF5C5C;color:#FCA5A5}} .neq-box.good{{border:3px solid #22C55E;color:#FFC83D;box-shadow:0 0 40px rgba(34,197,94,0.3)}} .neq-sym{{font-size:110px;font-weight:900;color:#FFC83D}}
  .zp-row{{display:flex;align-items:center;gap:36px}} .zp-w{{font-size:126px;font-weight:900;line-height:1}} .zp-w.red{{color:#FF5C5C}} .zp-w.gold{{color:#FFC83D;text-shadow:0 0 46px rgba(255,200,61,0.65)}}
  .pil-row{{display:flex;gap:28px}} .pil-card{{padding:34px 40px;border-radius:22px;background:rgba(11,27,63,0.92);border:2.5px solid #22C55E;display:flex;flex-direction:column;align-items:center;gap:14px}} .pil-t{{font-size:30px;font-weight:900}}
  .progress-track{{position:absolute;left:0;right:0;bottom:0;height:6px;background:rgba(255,255,255,0.12);z-index:30}} .progress-fill{{height:100%;width:0%;background:linear-gradient(90deg,#2F80FF,#FFC83D)}}
</style>
</head>
<body>
<div id="stage" data-composition-id="root" data-width="1280" data-height="720" data-start="0" data-duration="{total_dur:.2f}">
  <div class="grid-floor" id="gridFloor"></div>
  <canvas id="particles" width="1280" height="720"></canvas>
  <div class="ambient-layer" id="ambientLayer">
    <div class="orbit-ring" id="orbit1"></div>
    <div class="orbit-ring r2" id="orbit2"></div>
    <div class="stream-line" id="st1" style="top:19%;"></div>
    <div class="stream-line" id="st2" style="top:54%;"></div>
    <div class="stream-line" id="st3" style="top:82%;"></div>
    {"".join(ambient_html)}
  </div>
  <div class="light-sweep" id="sweep"></div>
  <div class="brand-bug"><span>SANSKAROOT</span> • CLAUDE V4.3 STORY-FLOW HOOK</div>
  {"".join(sections)}
  <div class="progress-track"><div class="progress-fill" id="pFill"></div></div>
</div>
<script src="./node_modules/gsap/dist/gsap.min.js"></script>
<script>
function seeded(i){{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);}}
const ctx=document.getElementById("particles").getContext("2d");
const pts=Array.from({{length:64}},(_,i)=>({{x:seeded(i*2)*1280,y:seeded(i*2+1)*720,r:1.5+seeded(i*3)*3.0,sp:28+seeded(i*5)*48,g:i%3===0}}));
const TYPING={typing_json};
const AMB={ambient_meta};
{timer_js}
function syncAll(t){{
  ctx.clearRect(0,0,1280,720);
  for(let i=0;i<pts.length;i++){{
    const p=pts[i];
    ctx.beginPath();
    ctx.arc((p.x+t*p.sp*0.7)%1280,(p.y-t*p.sp+14400)%720,p.r,0,Math.PI*2);
    ctx.fillStyle=p.g?`rgba(255,200,61,${{(0.28+0.45*Math.abs(Math.sin(t*2.1+i))).toFixed(2)}})`:`rgba(47,128,255,${{(0.25+0.42*Math.abs(Math.sin(t*1.9+i))).toFixed(2)}})`;
    ctx.fill();
  }}
  for(const a of AMB){{
    const el=document.getElementById(a.id);
    if(el){{
      const dx=Math.sin(t*0.55+a.phase)*26;
      const dy=Math.cos(t*0.48+a.phase)*18;
      const rot=Math.sin(t*0.35+a.phase)*9;
      el.style.transform=`translate(${{dx.toFixed(1)}}px,${{dy.toFixed(1)}}px) rotate(${{rot.toFixed(1)}}deg)`;
    }}
  }}
  const st1=document.getElementById("st1"),st2=document.getElementById("st2"),st3=document.getElementById("st3");
  if(st1) st1.style.transform=`translateX(${{((t*220)%1950).toFixed(1)}}px)`;
  if(st2) st2.style.transform=`translateX(${{(1950-((t*180)%1950)).toFixed(1)}}px)`;
  if(st3) st3.style.transform=`translateX(${{((t*250)%1950).toFixed(1)}}px)`;
  const blink=Math.sin(t*11)>0?"1":"0.15";
  const carets=document.querySelectorAll(".caret,.caret-sm");
  for(let i=0;i<carets.length;i++){{carets[i].style.opacity=blink;}}
  {timer_upd}
  for(const td of TYPING){{
    const el=document.getElementById(td.el);
    if(el){{
      const p=Math.max(0,Math.min(1,(t-td.start)/td.dur));
      el.textContent=td.text.slice(0,Math.floor(p*td.text.length));
    }}
  }}
}}
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true,onUpdate:()=>syncAll(tl.time())}});
tl.to("#pFill",{{width:"100%",duration:{total_dur:.3f},ease:"none"}},0);
tl.to("#gridFloor",{{y:90,duration:{total_dur:.3f},ease:"none"}},0);
tl.to("#orbit1",{{rotation:220,duration:{total_dur:.3f},ease:"none"}},0);
tl.to("#orbit2",{{rotation:-140,duration:{total_dur:.3f},ease:"none"}},0);
{"".join(shot_js_lines)}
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

    if args.generate_tts:
        import azure_tts
        voice_mp3 = AUDIO_DIR / "story-hook-full.mp3"
        res = azure_tts.synthesize(
            text=STORY_SCRIPT,
            out_mp3=voice_mp3,
            voice="hi-IN-SwaraNeural",
            emotion="storyteller",
            lang="hi-IN",
        )
        v_dur = ffprobe_dur(voice_mp3)
        print(f"[TTS] single-arc storyteller: {res['engine']} dur={v_dur:.2f}s chars={res['chars']} used={res['monthly_used']}/450000")
        total_dur = round(v_dur + 0.85, 2)
    else:
        voice_mp3 = None
        total_dur = 62.0

    # Map 18 rapid shots evenly across exact measured documentary voice duration
    n = len(SHOT_DEFS)
    shot_dur = total_dur / n
    shots = []
    for i, sh in enumerate(SHOT_DEFS):
        st = round(i * shot_dur, 3)
        en = round((i + 1) * shot_dur, 3) if i < n - 1 else total_dur
        shots.append({**sh, "start": st, "end": en, "dur": round(en - st, 3)})

    max_shot = max(s["dur"] for s in shots)
    print(f"[SHOTS] count={len(shots)}, avg={shot_dur:.2f}s, max={max_shot:.2f}s, total={total_dur:.2f}s")
    if max_shot > 5.0:
        raise SystemExit(f"RULE #7 VIOLATION: max shot duration {max_shot:.2f}s > 5.0s!")

    if args.generate_tts and voice_mp3 is not None:
        inputs = ["-i", str(voice_mp3)]
        filters = ["[0:a]adelay=180|180,volume=1.05[v0]"]
        idx = 1
        sfx_labels = []
        for s in shots:
            spath = sfx[s["sfx"]]
            inputs += ["-i", str(spath)]
            ms = int(s["start"] * 1000)
            vol = 0.28 if s["sfx"] == "whoosh" else 0.36
            filters.append(f"[{idx}:a]adelay={ms}|{ms},volume={vol}[s{idx}]")
            sfx_labels.append(f"[s{idx}]")
            idx += 1
        all_labels = "[v0]" + "".join(sfx_labels)
        filters.append(
            f"{all_labels}amix=inputs={idx}:duration=longest:dropout_transition=0,"
            f"apad=whole_dur={total_dur:.2f},atrim=0:{total_dur:.2f},"
            f"loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
        )
        mixed_m4a = AUDIO_DIR / "hook-v4-3-mixed.m4a"
        subprocess.check_call(
            ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", str(mixed_m4a)]
        )
        print(f"[AUDIO] Saved {mixed_m4a}")

    out_html = ROOT / "index.html"
    out_html.write_text(build_html(shots, total_dur), encoding="utf-8")
    (BUILD_DIR / "shots_manifest.json").write_text(
        json.dumps({"total_duration": total_dur, "max_shot_duration": max_shot, "shots": shots}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"[BUILD] Wrote {out_html}")


if __name__ == "__main__":
    main()
