#!/usr/bin/env python3
"""Full 16-scene Claude AI Masterclass v4.1 builder — ZERO audio overlap, single consistent Azure hi-IN-SwaraNeural voice, unique kinetic layouts, SFX."""
import argparse
import html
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


def write_wav(path: Path, samples: list[float]):
    with wave.open(str(path), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        buf = bytearray()
        for s in samples:
            buf.extend(struct.pack("<h", int(max(-1.0, min(1.0, s)) * 32767)))
        wf.writeframes(bytes(buf))


def ensure_sfx():
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    whoosh = AUDIO_DIR / "whoosh.wav"
    chime = AUDIO_DIR / "chime.wav"
    pop = AUDIO_DIR / "pop.wav"
    if not whoosh.exists():
        n = int(SR * 0.42)
        write_wav(whoosh, [
            (0.25 * (math.sin(i*0.17 + math.sin(i*0.008)*12)*0.5 + math.sin(i*0.05)*0.5) + 0.16 * math.sin(2*math.pi*(180+900*(i/n))*(i/SR))) * (math.sin(math.pi*(i/n))**1.8)
            for i in range(n)
        ])
    if not chime.exists():
        n = int(SR * 0.48)
        write_wav(chime, [
            (0.32 * math.sin(2*math.pi*880*(i/SR)) + 0.22 * math.sin(2*math.pi*1318.5*(i/SR))) * math.exp(-(i/SR)*6.5)
            for i in range(n)
        ])
    if not pop.exists():
        n = int(SR * 0.11)
        write_wav(pop, [
            0.44 * math.sin(2*math.pi*(560*math.exp(-(i/SR)*14)+120)*(i/SR)) * math.exp(-(i/SR)*42)
            for i in range(n)
        ])
    return whoosh, chime, pop


def get_duration(mp3: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(mp3)],
        text=True,
    ).strip()
    return float(out)


def render_body(scene: dict) -> tuple[str, str]:
    ly = scene["layout"]
    if ly == "timer-hook":
        body = f"""
        <div class="kicker" id="el1">{scene['kicker']}</div>
        <div class="digital-clock" id="clock">03:00:00</div>
        <div class="gold-sub" id="el2">{scene['sub']}</div>"""
        js = """
        tl.from("#el1",{y:-26,opacity:0,duration:0.45,ease:"power3.out"},0.15);
        tl.from("#clock",{scale:0.82,opacity:0,duration:0.5,ease:"back.out(1.6)"},0.35);
        tl.from("#el2",{y:26,opacity:0,duration:0.45,ease:"power3.out"},1.3);
        tl.to("#clock",{scale:1.1,duration:0.6,yoyo:true,repeat:1,ease:"sine.inOut"},Math.max(2,DUR*0.4));
        const clockEl=document.getElementById("clock");
        extraSync=(t)=>{const p=Math.min(1,t/Math.min(6,DUR*0.5));const s=Math.max(10,Math.round(10800*(1-p*0.999)));clockEl.textContent=`${String(Math.floor(s/3600)).padStart(2,"0")}:${String(Math.floor((s%3600)/60)).padStart(2,"0")}:${String(s%60).padStart(2,"0")}`;};"""
        return body, js

    if ly == "hero-statement":
        body = f"""
        <div style="text-align:center;">
          <div class="hero-l1" id="el1">{scene['line1']}</div>
          <div class="hero-l2" id="el2">{scene['line2']}</div>
          <div class="hero-sub" id="el3">{scene['sub']}</div>
        </div>"""
        js = """
        tl.from("#el1",{x:-80,opacity:0,duration:0.48,ease:"power3.out"},0.15);
        tl.from("#el2",{x:80,scale:0.88,opacity:0,duration:0.52,ease:"back.out(1.6)"},0.65);
        tl.from("#el3",{y:26,opacity:0,duration:0.45,ease:"power2.out"},1.35);
        tl.to("#el2",{scale:1.08,duration:0.7,yoyo:true,repeat:1,ease:"sine.inOut"},Math.max(2.2,DUR*0.5));"""
        return body, js

    if ly == "split-compare":
        body = f"""
        <div class="cmp-wrap">
          <div class="cmp-card cmp-bad" id="c-bad">
            <div class="cmp-tag" style="color:#FF5C5C;">{scene['badTag']}</div>
            <div class="cmp-h">{scene['badTitle']}</div>
            <div class="cmp-p">{scene['badBody']}</div>
          </div>
          <div class="neq-mid" id="c-neq">≠</div>
          <div class="cmp-card cmp-good" id="c-good">
            <div class="cmp-tag" style="color:#22C55E;">{scene['goodTag']}</div>
            <div class="cmp-h">{scene['goodTitle']}</div>
            <div class="cmp-p">{scene['goodBody']}</div>
          </div>
        </div>"""
        js = """
        tl.from("#c-bad",{x:-70,opacity:0,duration:0.5,ease:"power3.out"},0.25);
        tl.from("#c-neq",{scale:0.3,opacity:0,duration:0.42,ease:"back.out(2.0)"},1.1);
        tl.from("#c-good",{x:70,opacity:0,duration:0.5,ease:"power3.out"},1.65);
        tl.to("#c-good",{scale:1.05,duration:0.65,yoyo:true,repeat:1,ease:"sine.inOut"},Math.max(2.8,DUR*0.55));"""
        return body, js

    if ly == "roles-grid":
        cards = "".join(
            f'<div class="role-card" id="rc{i}"><div class="role-icon">{ic}</div><div class="role-name">{nm}</div><div class="role-hi">{ds}</div></div>'
            for i, (ic, nm, ds) in enumerate(scene["cards"])
        )
        body = f'<div class="sec-head" id="el1">{scene["heading"]}</div><div class="roles-row">{cards}</div>'
        js = """
        tl.from("#el1",{y:-24,opacity:0,duration:0.45,ease:"power3.out"},0.15);
        tl.from(".role-card",{y:40,scale:0.85,opacity:0,duration:0.48,stagger:0.35,ease:"back.out(1.5)"},0.6);"""
        return body, js

    if ly == "pillars-check":
        cols = ["#22C55E", "#FFC83D", "#2F80FF"]
        cards = "".join(
            f"""<div class="out-card" id="p{i}">
              <svg class="check-circle" viewBox="0 0 64 64" fill="none">
                <circle cx="32" cy="32" r="28" stroke="{cols[i%3]}" stroke-width="4" fill="rgba(47,128,255,0.12)"/>
                <path class="chk" d="M20 33 L28 41 L45 23" stroke="{cols[i%3]}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="48" stroke-dashoffset="48"/>
              </svg>
              <div class="out-title">{nm}</div>
              <div class="out-desc">{ds}</div>
            </div>"""
            for i, (ic, nm, ds) in enumerate(scene["cards"])
        )
        body = f'<div class="sec-head" id="el1">{scene["heading"]}</div><div class="out-grid">{cards}</div>'
        js = """
        tl.from("#el1",{y:-24,opacity:0,duration:0.45,ease:"power3.out"},0.15);
        tl.from(".out-card",{y:42,scale:0.88,opacity:0,duration:0.5,stagger:0.45,ease:"back.out(1.5)"},0.6);
        tl.to(".chk",{strokeDashoffset:0,duration:0.55,stagger:0.45,ease:"power2.out"},1.1);"""
        return body, js

    if ly == "flow-steps":
        items = []
        for i, (ic, nm, ds) in enumerate(scene["steps"]):
            items.append(f'<div class="flow-card" id="fs{i}"><div class="role-icon">{ic}</div><div class="role-name">{nm}</div><div class="role-hi">{ds}</div></div>')
            if i < len(scene["steps"]) - 1:
                items.append(f'<svg width="46" height="32" viewBox="0 0 46 32" fill="none"><path class="f-arr" d="M2 16 H40 M28 5 L42 16 L28 27" stroke="#FFC83D" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="80" stroke-dashoffset="80"/></svg>')
        body = f'<div class="sec-head" id="el1">{scene["heading"]}</div><div class="flow-row">{"".join(items)}</div>'
        js = """
        tl.from("#el1",{y:-24,opacity:0,duration:0.45,ease:"power3.out"},0.15);
        tl.from(".flow-card",{y:36,scale:0.88,opacity:0,duration:0.45,stagger:0.45,ease:"back.out(1.5)"},0.55);
        tl.to(".f-arr",{strokeDashoffset:0,duration:0.45,stagger:0.45,ease:"power2.out"},0.95);"""
        return body, js

    if ly == "live-ui":
        body = f"""
        <div class="ui-window" id="uiWin">
          <div class="ui-bar"><div class="dots"><span class="dot r"></span><span class="dot y"></span><span class="dot g"></span></div><div>{scene['barTitle']}</div></div>
          <div class="ui-body">
            <div class="prompt-label">{scene['promptLabel']}</div>
            <div class="prompt-box"><span id="typed"></span><span class="caret" id="caret"></span></div>
            <div class="ui-footer">
              <div class="chip-row"><div class="ui-chip">{scene['chip1']}</div><div class="ui-chip gold">{scene['chip2']}</div></div>
              <div class="gen-btn" id="genBtn">{scene['btn']}</div>
            </div>
          </div>
          <svg class="mouse-cursor" id="cursor" viewBox="0 0 32 32" fill="none"><path d="M5 3L27 14L17 18L13 28L5 3Z" fill="#FFFFFF" stroke="#07122B" stroke-width="2.4" stroke-linejoin="round"/></svg>
        </div>"""
        escaped_t = json.dumps(scene["typedText"], ensure_ascii=False)
        js = f"""
        tl.from("#uiWin",{{scale:0.9,y:36,opacity:0,duration:0.5,ease:"power3.out"}},0.2);
        tl.to("#cursor",{{x:560,y:40,duration:0.9,ease:"power2.inOut"}},Math.max(2.5,DUR*0.62));
        tl.to("#genBtn",{{scale:0.92,duration:0.1,yoyo:true,repeat:1}},Math.max(3.5,DUR*0.62+0.95));
        const PTXT={escaped_t};const te=document.getElementById("typed");const ce=document.getElementById("caret");
        extraSync=(t)=>{{const n=Math.floor(Math.max(0,Math.min(1,(t-0.7)/Math.min(4.0,DUR*0.4)))*PTXT.length);te.textContent=PTXT.slice(0,n);ce.style.opacity=Math.floor(t*4)%2===0?"1":"0.15";}};"""
        return body, js

    if ly == "code-editor":
        esc = html.escape(scene["codeText"])
        body = f"""
        <div class="ui-window" id="uiWin">
          <div class="ui-bar"><div class="dots"><span class="dot r"></span><span class="dot y"></span><span class="dot g"></span></div><div>{scene['barTitle']}</div></div>
          <div class="ui-body"><pre class="code-box" id="cbox"></pre></div>
        </div>"""
        js_txt = json.dumps(scene["codeText"], ensure_ascii=False)
        js = f"""
        tl.from("#uiWin",{{scale:0.9,y:36,opacity:0,duration:0.5,ease:"power3.out"}},0.2);
        const CTXT={js_txt};const cb=document.getElementById("cbox");
        extraSync=(t)=>{{const n=Math.floor(Math.max(0,Math.min(1,(t-0.5)/Math.min(8.0,DUR*0.55)))*CTXT.length);cb.textContent=CTXT.slice(0,n);}};"""
        return body, js

    if ly == "voice-wave":
        bars = "".join(f'<div class="vw-bar" style="width:14px;height:{32+(i%5)*18}px;border-radius:99px;background:linear-gradient(180deg,#2F80FF,#FFC83D);"></div>' for i in range(20))
        body = f'<div class="sec-head" id="el1">{scene["heading"]}</div><div class="vw-wrap">{bars}</div><div class="hero-sub" id="el2" style="margin-top:28px;">{scene["sub"]}</div>'
        js = """
        tl.from("#el1",{y:-22,opacity:0,duration:0.45,ease:"power3.out"},0.15);
        tl.from("#el2",{y:22,opacity:0,duration:0.45,ease:"power3.out"},0.65);
        const vwb=Array.from(document.querySelectorAll(".vw-bar"));
        extraSync=(t)=>{vwb.forEach((b,i)=>{b.style.transform=`scaleY(${(0.35+Math.abs(Math.sin(t*5.4+i*0.52))*0.95).toFixed(2)})`;});};"""
        return body, js

    if ly == "zero-pro":
        body = f"""
        <div class="zp-badge" id="zb">{scene['badge']}</div>
        <div class="zp-row">
          <div class="zp-word zp-zero" id="zl">{scene['left']}</div>
          <svg width="160" height="70" viewBox="0 0 160 70" fill="none"><path id="za" d="M8 35 H140 M112 12 L144 35 L112 58" stroke="#FFC83D" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="260" stroke-dashoffset="260"/></svg>
          <div class="zp-word zp-pro" id="zr">{scene['right']}</div>
        </div>
        <div class="gold-sub" id="zs" style="margin-top:28px;">{scene['sub']}</div>"""
        js = """
        tl.from("#zb",{y:-20,opacity:0,duration:0.4,ease:"back.out(1.6)"},0.15);
        tl.from("#zl",{x:-70,opacity:0,duration:0.45,ease:"back.out(1.5)"},0.45);
        tl.to("#za",{strokeDashoffset:0,duration:0.6,ease:"power2.out"},0.85);
        tl.from("#zr",{x:70,opacity:0,duration:0.45,ease:"back.out(1.8)"},1.3);
        tl.from("#zs",{y:24,opacity:0,duration:0.45,ease:"power3.out"},1.8);"""
        return body, js

    return "", ""


def build_html(scene: dict, idx: int, total: int, dur: float) -> str:
    body, extra_js = render_body(scene)
    return f"""<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1280,height=720,initial-scale=1">
<title>{scene['id']} — Claude AI Masterclass v4.1</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@600;700;800;900&family=Poppins:wght@700;800;900&display=swap');
  *{{box-sizing:border-box;margin:0;padding:0}}
  html,body{{width:1280px;height:720px;overflow:hidden;background:#07122B;color:#FFF;font-family:"Poppins","Noto Sans Devanagari",system-ui,sans-serif}}
  #stage{{position:relative;width:1280px;height:720px;overflow:hidden;background:radial-gradient(circle at 50% 44%,rgba(47,128,255,0.28),rgba(47,128,255,0.06) 44%,transparent 72%),linear-gradient(155deg,#07122B,#0A1C42 52%,#050C1F)}}
  .grid-floor{{position:absolute;inset:-90px;z-index:0;background-image:linear-gradient(rgba(27,58,107,0.65) 1px,transparent 1px),linear-gradient(90deg,rgba(27,58,107,0.65) 1px,transparent 1px);background-size:54px 54px;transform:perspective(650px) rotateX(22deg);transform-origin:50% 66%;opacity:0.55}}
  #particles{{position:absolute;inset:0;width:1280px;height:720px;z-index:1;pointer-events:none}}
  .light-sweep{{position:absolute;top:-120px;left:-420px;width:340px;height:980px;z-index:3;pointer-events:none;background:linear-gradient(90deg,transparent,rgba(255,255,255,0.14),transparent);transform:rotate(22deg)}}
  .brand-bug{{position:absolute;left:34px;top:24px;z-index:25;font-size:13px;font-weight:800;letter-spacing:3px;color:rgba(255,255,255,0.65)}} .brand-bug span{{color:#FFC83D}}
  .scene-num{{position:absolute;right:34px;top:24px;z-index:25;font-size:13px;font-weight:800;letter-spacing:2px;color:#93C5FD}}
  .main{{position:absolute;inset:0;z-index:5;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:48px 64px}}
  .kicker{{font-size:28px;font-weight:800;color:#93C5FD;margin-bottom:18px}}
  .digital-clock{{font-size:124px;font-weight:900;letter-spacing:4px;line-height:1;padding:20px 46px;border-radius:26px;background:rgba(11,27,63,0.78);border:2px solid rgba(47,128,255,0.58);text-shadow:0 0 36px rgba(47,128,255,0.85);box-shadow:0 24px 60px rgba(0,0,0,0.5)}}
  .gold-sub{{margin-top:24px;font-size:36px;font-weight:900;color:#FFC83D;text-shadow:0 0 30px rgba(255,200,61,0.5)}}
  .hero-l1{{font-size:90px;font-weight:900;line-height:1.05;color:#FFF}}
  .hero-l2{{font-size:100px;font-weight:900;line-height:1.05;color:#FFC83D;text-shadow:0 0 44px rgba(255,200,61,0.6)}}
  .hero-sub{{margin-top:24px;font-size:26px;font-weight:700;color:#93C5FD;text-align:center}}
  .sec-head{{font-size:40px;font-weight:900;color:#FFC83D;margin-bottom:28px;text-align:center}}
  .cmp-wrap{{display:flex;align-items:center;gap:28px;width:1080px}}
  .cmp-card{{flex:1;padding:34px 30px;border-radius:22px;background:rgba(11,27,63,0.88);box-shadow:0 22px 48px rgba(0,0,0,0.5)}}
  .cmp-bad{{border:2.5px solid #FF5C5C}} .cmp-good{{border:2.5px solid #22C55E;box-shadow:0 22px 48px rgba(0,0,0,0.5),0 0 30px rgba(34,197,94,0.22)}}
  .cmp-tag{{font-size:15px;font-weight:900;letter-spacing:2px;margin-bottom:12px}} .cmp-h{{font-size:32px;font-weight:900;margin-bottom:12px}} .cmp-p{{font-size:19px;font-weight:600;color:#CBD5E1;line-height:1.45}}
  .neq-mid{{font-size:92px;font-weight:900;color:#FFC83D;text-shadow:0 0 34px rgba(255,200,61,0.6)}}
  .roles-row{{display:grid;grid-template-columns:repeat(5,1fr);gap:18px;width:1120px}}
  .role-card,.flow-card{{padding:24px 14px;border-radius:20px;text-align:center;background:rgba(11,27,63,0.86);border:2px solid rgba(47,128,255,0.45);box-shadow:0 18px 40px rgba(0,0,0,0.45)}}
  .role-icon{{font-size:42px;margin-bottom:10px}} .role-name{{font-size:20px;font-weight:900}} .role-hi{{font-size:14.5px;font-weight:700;color:#FFC83D;margin-top:5px}}
  .flow-row{{display:flex;align-items:center;gap:10px;width:1140px;justify-content:center}} .flow-card{{flex:1}}
  .out-grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;width:1040px}}
  .out-card{{padding:32px 24px;border-radius:22px;text-align:center;background:rgba(11,27,63,0.86);border:2px solid rgba(47,128,255,0.45);box-shadow:0 20px 44px rgba(0,0,0,0.45)}}
  .check-circle{{width:66px;height:66px;margin:0 auto 14px}} .out-title{{font-size:25px;font-weight:900}} .out-desc{{font-size:16.5px;font-weight:600;color:#93C5FD;margin-top:8px}}
  .ui-window{{width:980px;border-radius:22px;overflow:hidden;background:rgba(10,22,48,0.94);border:2px solid rgba(47,128,255,0.56);box-shadow:0 28px 70px rgba(0,0,0,0.62);position:relative}}
  .ui-bar{{display:flex;align-items:center;justify-content:space-between;padding:14px 20px;background:rgba(20,38,76,0.96);border-bottom:1px solid rgba(255,255,255,0.12);font-size:14px;font-weight:700;color:#93C5FD}}
  .dots{{display:flex;gap:8px}} .dot{{width:12px;height:12px;border-radius:50%}} .dot.r{{background:#FF5C5C}} .dot.y{{background:#FFC83D}} .dot.g{{background:#22C55E}}
  .ui-body{{padding:30px 36px 34px}} .prompt-label{{font-size:14px;font-weight:800;letter-spacing:2px;color:#FFC83D;margin-bottom:10px}}
  .prompt-box{{min-height:104px;padding:18px 22px;border-radius:16px;background:#061024;border:2px solid rgba(255,200,61,0.55);font-size:25px;font-weight:700;line-height:1.4}}
  .caret{{display:inline-block;width:4px;height:28px;background:#FFC83D;vertical-align:middle;margin-left:4px}}
  .ui-footer{{margin-top:22px;display:flex;align-items:center;justify-content:space-between}} .chip-row{{display:flex;gap:10px}}
  .ui-chip{{padding:8px 16px;border-radius:999px;font-size:14px;font-weight:800;background:rgba(47,128,255,0.18);border:1.5px solid rgba(47,128,255,0.5);color:#BAE6FD}} .ui-chip.gold{{background:rgba(255,200,61,0.18);border-color:#FFC83D;color:#FFC83D}}
  .gen-btn{{padding:14px 32px;border-radius:14px;background:linear-gradient(90deg,#2F80FF,#FFC83D);color:#07122B;font-size:19px;font-weight:900}}
  .mouse-cursor{{position:absolute;left:260px;top:205px;width:34px;height:34px;z-index:15}}
  .code-box{{font-family:"Noto Sans Devanagari",ui-monospace,monospace;font-size:20px;line-height:1.6;color:#E2E8F0;background:#050D21;padding:22px 24px;border-radius:14px;border:1.5px solid rgba(47,128,255,0.35);min-height:220px;white-space:pre-wrap}}
  .vw-wrap{{display:flex;align-items:center;justify-content:center;gap:12px;height:170px;padding:0 40px;border-radius:22px;background:rgba(11,27,63,0.8);border:2px solid rgba(47,128,255,0.4)}}
  .zp-badge{{padding:8px 22px;border-radius:999px;margin-bottom:22px;font-size:16px;font-weight:800;letter-spacing:3px;color:#07122B;background:#FFC83D}}
  .zp-row{{display:flex;align-items:center;gap:36px}} .zp-word{{font-size:118px;font-weight:900;line-height:1}} .zp-zero{{color:#FF5C5C}} .zp-pro{{color:#FFC83D;text-shadow:0 0 40px rgba(255,200,61,0.6)}}
  .progress-track{{position:absolute;left:0;right:0;bottom:0;height:6px;background:rgba(255,255,255,0.1);z-index:30}} .progress-fill{{height:100%;width:0%;background:linear-gradient(90deg,#2F80FF,#FFC83D)}}
</style>
</head>
<body>
<div id="stage" data-composition-id="root" data-width="1280" data-height="720" data-start="0" data-duration="{dur:.2f}">
  <div class="grid-floor" id="gridFloor"></div>
  <canvas id="particles" width="1280" height="720"></canvas>
  <div class="light-sweep" id="sweep"></div>
  <div class="brand-bug"><span>SANSKAROOT</span> • CLAUDE AI MASTERCLASS</div>
  <div class="scene-num">{idx:02d} / {total:02d}</div>
  <main class="main">{body}</main>
  <div class="progress-track"><div class="progress-fill" id="pFill"></div></div>
</div>
<script src="./node_modules/gsap/dist/gsap.min.js"></script>
<script>
function seeded(i){{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);}}
const ctx=document.getElementById("particles").getContext("2d");
const pts=Array.from({{length:46}},(_,i)=>({{x:seeded(i*2)*1280,y:seeded(i*2+1)*720,r:1.5+seeded(i*3)*2.6,sp:14+seeded(i*5)*26,g:i%4===0}}));
const DUR={dur:.3f};let extraSync=()=>{{}};
function drawP(t){{ctx.clearRect(0,0,1280,720);for(let i=0;i<pts.length;i++){{const p=pts[i];ctx.beginPath();ctx.arc((p.x+t*p.sp*0.5)%1280,(p.y-t*p.sp+14400)%720,p.r,0,Math.PI*2);ctx.fillStyle=p.g?`rgba(255,200,61,${{(0.22+0.34*Math.abs(Math.sin(t*1.4+i))).toFixed(2)}})`:`rgba(47,128,255,${{(0.22+0.34*Math.abs(Math.sin(t*1.4+i))).toFixed(2)}})`;ctx.fill();}}}}
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true,onUpdate:()=>{{const t=tl.time();drawP(t);extraSync(t);}}}});
tl.to("#pFill",{{width:"100%",duration:DUR,ease:"none"}},0);
tl.to("#gridFloor",{{y:40,duration:DUR,ease:"none"}},0);
tl.fromTo("#sweep",{{x:0}},{{x:2080,duration:0.8,ease:"power2.inOut"}},0.08);
{extra_js}
drawP(0);extraSync(0);
window.__timelines.root=tl;
</script>
</body>
</html>"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate-tts", action="store_true")
    args = parser.parse_args()

    data = json.loads((ROOT / "scenes.json").read_text(encoding="utf-8"))
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    whoosh, chime, pop = ensure_sfx()

    manifest = {"title": data["title"], "scenes": []}
    total = 0.0

    for idx, scene in enumerate(data["scenes"], start=1):
        sid = scene["id"]
        mp3 = AUDIO_DIR / f"{sid}.mp3"
        mixed = AUDIO_DIR / f"{sid}-mixed.m4a"
        if args.generate_tts:
            import azure_tts
            res = azure_tts.synthesize(
                text=scene["narration"],
                out_mp3=mp3,
                voice=data.get("voice", "hi-IN-SwaraNeural"),
                emotion=scene.get("emotion", "teach"),
                lang="hi-IN",
            )
            audio_dur = get_duration(mp3)
            dur = round(audio_dur + 0.65, 2)
            # Clean non-overlapping per-scene audio: single voice + whoosh entry + optional chime/pop
            sfx_path = chime if scene["layout"] in ("pillars-check", "flow-steps") else (pop if scene["layout"] == "live-ui" else None)
            if sfx_path:
                fc = (
                    f"[0:a]adelay=150|150,volume=1.0[v];"
                    f"[1:a]volume=0.35[w];"
                    f"[2:a]adelay=1100|1100,volume=0.38[s];"
                    f"[v][w][s]amix=inputs=3:duration=longest:dropout_transition=0,apad=whole_dur={dur:.2f},atrim=0:{dur:.2f},loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
                )
                subprocess.check_call(["ffmpeg", "-y", "-i", str(mp3), "-i", str(whoosh), "-i", str(sfx_path), "-filter_complex", fc, "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", str(mixed)])
            else:
                fc = (
                    f"[0:a]adelay=150|150,volume=1.0[v];"
                    f"[1:a]volume=0.35[w];"
                    f"[v][w]amix=inputs=2:duration=longest:dropout_transition=0,apad=whole_dur={dur:.2f},atrim=0:{dur:.2f},loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
                )
                subprocess.check_call(["ffmpeg", "-y", "-i", str(mp3), "-i", str(whoosh), "-filter_complex", fc, "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", str(mixed)])
            print(f"[SCENE] {sid}: engine={res['engine']}, audio={audio_dur:.2f}s, scene_dur={dur:.2f}s, used={res['monthly_used']}/450000")
        else:
            words = len(scene["narration"].split())
            dur = round(max(12.0, words / 2.25 + 1.0), 2)
            print(f"[DRY] {sid} ({scene['layout']}): est_dur={dur:.2f}s")

        (BUILD_DIR / f"{sid}.html").write_text(build_html(scene, idx, len(data["scenes"]), dur), encoding="utf-8")
        manifest["scenes"].append({"id": sid, "layout": scene["layout"], "duration": dur, "mixed_audio": f"assets/audio/{sid}-mixed.m4a" if args.generate_tts else None})
        total += dur

    manifest["total_duration"] = round(total, 2)
    (BUILD_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nDONE! {len(manifest['scenes'])} scenes built. Total runtime: {total:.1f}s ({total/60:.1f} min).")


if __name__ == "__main__":
    main()
