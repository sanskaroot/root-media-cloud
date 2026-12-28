#!/usr/bin/env python3
"""Claude AI Masterclass v5.0 — 60s Hybrid Fusion Pilot (Best of I1, I2, I3 & Y1).

Combines all 4 reverse-engineered reference standards:
- I1 (@buildwithkodo): Cream grid editorial (#F6F4EC), segmented step bar, 100-block matrix,
  real Chrome browser cursor walkthrough, 5-pose bottom-left SVG mascot, 5-bar live waveform.
- I2 (@srtech.ai): Figma corner-handle highlight boxes, live UI/code/app proof previews with
  pink hand-drawn highlight ovals, FFmpeg waveform scissors cut, dramatic Dark Climax Flip.
- I3 (Boring Traders): Persistent 5-step pill rail with ✔ checkmarks, matrix counter, X-ray reveal.
- Y1 (@nexoratechai1): Deep obsidian cyber climax (#050907), neon emerald laser scanner popping
  feature badges, live preview toggle switches, connected stepper nodes.
- Audio: Single unbroken Azure hi-IN-SwaraNeural `storyteller` voice locked at +10% (~137 WPM)
  + Word-Synced Highlight Pill Captions + procedural 118 BPM ambient BGM ducked via
  FFmpeg `sidechaincompress` + whoosh/pop/click/chime/laser SFX mastered to -14 LUFS.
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

# ~136 words -> ~60s at locked +10% storyteller speed (~137.2 WPM)
STORY_SCRIPT = (
    "ज़रा सोचिए... आप रात को अपने कंप्यूटर के सामने बैठे हैं। "
    "दिमाग़ में एक शानदार बिज़नेस आइडिया है, लेकिन आपके पास न वेबसाइट है, न डेवलपर, न डिज़ाइनर... और न ही कोई बड़ी टीम। "
    "अब आप क्लाउड एआई को बस अपनी भाषा में समझाते हैं कि आपको क्या चाहिए... "
    "और कुछ ही सेकंड में आपके सामने लाइव वेबसाइट डिज़ाइन, पूरा बिज़नेस प्लान, चमकती प्रेज़ेंटेशन और चलने लायक़ तैयार कोड मौजूद है! "
    "यही वो पल है जब सवाल उठता है... क्या एआई सिर्फ़ जवाब देने वाली मशीन है? "
    "या फिर आपका रिसर्चर, राइटर, प्रोग्रामर, डिज़ाइनर और डिजिटल असिस्टेंट भी बन सकता है? "
    "आज हम बात कर रहे हैं क्लाउड एआई मास्टरक्लास की—जहाँ ज़ीरो से प्रो तक आप सीखेंगे कि एआई से सिर्फ़ बातचीत नहीं, असली काम कैसे करवाया जाता है। "
    "आस्क लेस... क्रिएट मोर! चलिए शुरू करते हैं।"
)

# 20 unique shots across 5 chapters (avg ~3.0s each, max <= 4.0s)
# Steps: 0=HOOK, 1=PROMPT, 2=OUTPUT, 3=CLIMAX, 4=START
SHOT_DEFS = [
    {"id": "s01", "step": 0, "theme": "light", "pose": "shocked",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "bill-clock",   "k1": "Aapke paas",         "k2": "AI Studio?",       "box": "AI Studio?",       "tag": "01 · THE HOOK"},
    {"id": "s02", "step": 0, "theme": "light", "pose": "thinking",  "cam": "pan-left",  "sfx": "pop",    "kind": "missing-team", "k1": "Bina bade budget,",  "k2": "bina team ke?",    "box": "bina team",        "tag": "01 · NO TEAM NEEDED"},
    {"id": "s03", "step": 0, "theme": "light", "pose": "pointing",  "cam": "zoom-in",   "sfx": "chime",  "kind": "matrix-100",   "k1": "100x speed se",      "k2": "execution!",       "box": "execution!",       "tag": "01 · AI MULTIPLIER"},
    {"id": "s04", "step": 1, "theme": "light", "pose": "explaining","cam": "zoom-in",   "sfx": "pop",    "kind": "browser-type", "k1": "Bas apni bhasha",    "k2": "mein likhiye…",    "box": "apni bhasha",      "tag": "02 · LIVE PROMPT", "prompt": "मेरे लिए आधुनिक बिज़नेस वेबसाइट, प्लान और कोड बनाओ…"},
    {"id": "s05", "step": 1, "theme": "light", "pose": "pointing",  "cam": "zoom-in",   "sfx": "click",  "kind": "cursor-gen",   "k1": "Ek click aur",       "k2": "jaadu dekho!",     "box": "Ek click",         "tag": "02 · ONE CLICK"},
    {"id": "s06", "step": 2, "theme": "light", "pose": "thumbsup",  "cam": "pan-right", "sfx": "chime",  "kind": "proof-web",    "k1": "Second mein ready:", "k2": "Live Website!",    "box": "Live Website!",    "tag": "03 · WEBSITE UI"},
    {"id": "s07", "step": 2, "theme": "light", "pose": "explaining","cam": "zoom-out",  "sfx": "chime",  "kind": "proof-plan",   "k1": "Poora roadmap &",    "k2": "Business Plan!",   "box": "Business Plan!",   "tag": "03 · STRATEGY"},
    {"id": "s08", "step": 2, "theme": "light", "pose": "pointing",  "cam": "pan-left",  "sfx": "pop",    "kind": "proof-code",   "k1": "Chalne layak",       "k2": "Working Code!",    "box": "Working Code!",    "tag": "03 · REAL CODE"},
    {"id": "s09", "step": 3, "theme": "dark",  "pose": "shocked",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "dark-q",       "k1": "Yahi wo pal hai…",   "k2": "AI ≠ Sirf Chat!",  "box": "Sirf Chat!",       "tag": "04 · DARK CLIMAX"},
    {"id": "s10", "step": 3, "theme": "dark",  "pose": "pointing",  "cam": "zoom-in",   "sfx": "laser",  "kind": "laser-scan",   "k1": "Asli shakti",        "k2": "scan kijiye!",     "box": "Asli shakti",      "tag": "04 · STYLE SCAN"},
    {"id": "s11", "step": 3, "theme": "dark",  "pose": "explaining","cam": "pan-right", "sfx": "pop",    "kind": "role-res",     "k1": "Role 01:",           "k2": "Deep Researcher",  "box": "Researcher",       "tag": "04 · RESEARCHER"},
    {"id": "s12", "step": 3, "theme": "dark",  "pose": "explaining","cam": "pan-left",  "sfx": "pop",    "kind": "role-write",   "k1": "Role 02:",           "k2": "Script & Writer",  "box": "Writer",           "tag": "04 · WRITER"},
    {"id": "s13", "step": 3, "theme": "dark",  "pose": "pointing",  "cam": "zoom-in",   "sfx": "pop",    "kind": "role-code",    "k1": "Role 03:",           "k2": "Full Programmer",  "box": "Programmer",       "tag": "04 · PROGRAMMER"},
    {"id": "s14", "step": 3, "theme": "dark",  "pose": "thumbsup",  "cam": "pan-right", "sfx": "pop",    "kind": "role-design",  "k1": "Role 04:",           "k2": "Modern Designer",  "box": "Designer",         "tag": "04 · DESIGNER"},
    {"id": "s15", "step": 3, "theme": "dark",  "pose": "thumbsup",  "cam": "zoom-out",  "sfx": "chime",  "kind": "role-assist",  "k1": "Role 05:",           "k2": "24/7 Assistant",   "box": "Assistant",        "tag": "04 · AUTOMATION"},
    {"id": "s16", "step": 4, "theme": "dark",  "pose": "pointing",  "cam": "zoom-in",   "sfx": "whoosh", "kind": "hero-claude",  "k1": "Swagat hai",         "k2": "Claude Masterclass","box": "Masterclass",     "tag": "05 · MASTERCLASS"},
    {"id": "s17", "step": 4, "theme": "dark",  "pose": "explaining","cam": "pan-left",  "sfx": "chime",  "kind": "zero-pro",     "k1": "Sirf baat nahi,",    "k2": "Zero se Pro!",     "box": "Zero se Pro!",     "tag": "05 · TRANSFORMATION"},
    {"id": "s18", "step": 4, "theme": "light", "pose": "pointing",  "cam": "zoom-in",   "sfx": "click",  "kind": "live-toggles", "k1": "Live control",       "k2": "aapke haath!",     "box": "Live control",     "tag": "05 · ENGINE STUDIO"},
    {"id": "s19", "step": 4, "theme": "light", "pose": "thumbsup",  "cam": "pan-right", "sfx": "chime",  "kind": "pillars",      "k1": "Bas 3 niyam",        "k2": "yaad rakhiye:",    "box": "3 niyam",          "tag": "05 · 3 PILLARS"},
    {"id": "s20", "step": 4, "theme": "light", "pose": "thumbsup",  "cam": "zoom-out",  "sfx": "whoosh", "kind": "finale-cta",   "k1": "Ask Less.",          "k2": "Create More!",     "box": "Create More!",     "tag": "05 · START NOW"},
]

STEPS = ["1 HOOK", "2 PROMPT", "3 OUTPUT", "4 CLIMAX", "5 START"]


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
    """Synthesizes a warm, modern 118 BPM tech-documentary ambient pad + soft sub pulse."""
    n = int(SR * dur)
    beat_s = 60.0 / 118.0
    # Warm Cmaj9 -> Am9 -> Fmaj9 -> G6 progression (freqs in Hz)
    chords = [
        (130.81, 196.00, 246.94, 293.66),
        (110.00, 164.81, 220.00, 246.94),
        (87.31,  174.61, 220.00, 261.63),
        (98.00,  196.00, 246.94, 293.66),
    ]
    samples = []
    for i in range(n):
        t = i / SR
        bar_idx = int(t / (beat_s * 4)) % len(chords)
        c = chords[bar_idx]
        pad = sum(math.sin(2 * math.pi * f * t) for f in c) * 0.045
        # Soft sidechain pulse every beat (118 BPM)
        bp = (t % beat_s) / beat_s
        pump = 0.55 + 0.45 * math.sin(math.pi * min(1.0, bp))
        sub = math.sin(2 * math.pi * (c[0] * 0.5) * t) * 0.06 * math.exp(-bp * 3.5)
        # Gentle high-hat tick on offbeats
        tick_p = ((t + beat_s * 0.5) % beat_s)
        tick = (math.sin(i * 1.9) * math.exp(-tick_p * 75.0) * 0.018) if tick_p < 0.06 else 0.0
        fade = min(1.0, t / 0.6) * min(1.0, max(0.0, (dur - t) / 0.6))
        samples.append((pad * pump + sub + tick) * fade)
    write_wav(path, samples)


def make_sfx():
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    w, p, c, k, l = (
        AUDIO_DIR / "whoosh.wav",
        AUDIO_DIR / "pop.wav",
        AUDIO_DIR / "chime.wav",
        AUDIO_DIR / "click.wav",
        AUDIO_DIR / "laser.wav",
    )
    n = int(SR * 0.34)
    write_wav(w, [(0.24 * (math.sin(i*0.17 + math.sin(i*0.008)*12)*0.5 + math.sin(i*0.05)*0.5) + 0.14 * math.sin(2*math.pi*(180+980*(i/n))*(i/SR))) * (math.sin(math.pi*(i/n))**1.8) for i in range(n)])
    n = int(SR * 0.10)
    write_wav(p, [0.45 * math.sin(2*math.pi*(580*math.exp(-(i/SR)*15)+120)*(i/SR)) * math.exp(-(i/SR)*44) for i in range(n)])
    n = int(SR * 0.40)
    write_wav(c, [(0.30 * math.sin(2*math.pi*880*(i/SR)) + 0.22 * math.sin(2*math.pi*1318.5*(i/SR))) * math.exp(-(i/SR)*7.2) for i in range(n)])
    n = int(SR * 0.06)
    write_wav(k, [0.55 * math.sin(2*math.pi*1650*(i/SR)) * math.exp(-(i/SR)*85) for i in range(n)])
    n = int(SR * 0.45)
    write_wav(l, [0.28 * math.sin(2*math.pi*(420 + 1200*(i/n))*(i/SR)) * math.sin(math.pi*(i/n)) for i in range(n)])
    return {"whoosh": w, "pop": p, "chime": c, "click": k, "laser": l}


def ffprobe_dur(path: Path) -> float:
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        text=True
    ).strip())


def format_headline(k1: str, k2: str, box: str) -> str:
    if box in k1:
        k1_html = k1.replace(box, f'<span class="figma-box">{box}<i class="h tl"></i><i class="h tr"></i><i class="h bl"></i><i class="h br"></i></span>', 1)
        k2_html = k2
    else:
        k1_html = k1
        k2_html = k2.replace(box, f'<span class="figma-box">{box}<i class="h tl"></i><i class="h tr"></i><i class="h bl"></i><i class="h br"></i></span>', 1)
    return f'<div class="hl-wrap"><div class="hl-line1">{k1_html}</div><div class="hl-line2">{k2_html}</div></div>'


def mascot_svg() -> str:
    """5-pose expressive SVG educator mascot in bottom-left (I1 @buildwithkodo style)."""
    head = (
        '<circle cx="65" cy="40" r="22" fill="#F2B880" stroke="#111827" stroke-width="3"/>'
        '<path d="M43 34 C44 16, 86 15, 87 34 C82 24, 52 24, 43 34 Z" fill="#1F2937" stroke="#111827" stroke-width="2.5"/>'
        '<circle cx="57" cy="41" r="2.6" fill="#111827"/><circle cx="73" cy="41" r="2.6" fill="#111827"/>'
        '<rect x="49" y="34" width="14" height="11" rx="3" fill="none" stroke="#111827" stroke-width="2.2"/>'
        '<rect x="67" y="34" width="14" height="11" rx="3" fill="none" stroke="#111827" stroke-width="2.2"/>'
        '<line x1="63" y1="39" x2="67" y2="39" stroke="#111827" stroke-width="2.2"/>'
        '<path d="M58 51 Q65 56 72 51" fill="none" stroke="#111827" stroke-width="2.4" stroke-linecap="round"/>'
    )
    body = (
        '<path d="M42 66 Q65 60 88 66 L93 114 L37 114 Z" fill="#0F172A" stroke="#111827" stroke-width="3" stroke-linejoin="round"/>'
        '<path d="M58 66 L65 82 L72 66" fill="#0D9488"/>'
        '<rect x="45" y="114" width="15" height="30" rx="5" fill="#1E293B" stroke="#111827" stroke-width="2.5"/>'
        '<rect x="70" y="114" width="15" height="30" rx="5" fill="#1E293B" stroke="#111827" stroke-width="2.5"/>'
    )
    poses = {
        "shocked": body + head + '<path d="M42 74 L26 42 L36 36" fill="none" stroke="#F2B880" stroke-width="7" stroke-linecap="round"/><path d="M88 74 L104 42 L94 36" fill="none" stroke="#F2B880" stroke-width="7" stroke-linecap="round"/>',
        "thinking": body + head + '<path d="M42 74 L30 98 L44 102" fill="none" stroke="#F2B880" stroke-width="7" stroke-linecap="round"/><path d="M88 74 L98 58 L74 56" fill="none" stroke="#F2B880" stroke-width="7" stroke-linecap="round"/>',
        "pointing": body + head + '<path d="M42 74 L28 96" fill="none" stroke="#F2B880" stroke-width="7" stroke-linecap="round"/><path d="M88 74 L118 42" fill="none" stroke="#F2B880" stroke-width="7" stroke-linecap="round"/><circle cx="120" cy="40" r="5" fill="#F2B880" stroke="#111827" stroke-width="2"/>',
        "explaining": body + head + '<path d="M42 74 L20 62" fill="none" stroke="#F2B880" stroke-width="7" stroke-linecap="round"/><path d="M88 74 L110 62" fill="none" stroke="#F2B880" stroke-width="7" stroke-linecap="round"/>',
        "thumbsup": body + head + '<path d="M42 74 L26 52" fill="none" stroke="#F2B880" stroke-width="7" stroke-linecap="round"/><path d="M88 74 L108 48" fill="none" stroke="#F2B880" stroke-width="7" stroke-linecap="round"/><circle cx="110" cy="44" r="6" fill="#22C55E" stroke="#111827" stroke-width="2"/>',
    }
    return "".join(f'<svg class="mascot-pose" id="pose-{p}" viewBox="0 0 132 150">{svg}</svg>' for p, svg in poses.items())


def shot_card_markup(sh: dict, typing_list: list[dict], t0: float, d: float) -> str:
    k, sid = sh["kind"], sh["id"]
    if k == "bill-clock":
        return (
            '<div class="split-2">'
            '<div class="mini-card red-bill pop-el"><div class="mc-lbl">TRADITIONAL TEAM BILL</div>'
            '<div class="bill-row"><span>Website + UI</span><b>₹45,000</b></div>'
            '<div class="bill-row"><span>Developer</span><b>₹60,000</b></div>'
            '<div class="bill-row"><span>Designer + Deck</span><b>₹24,650</b></div>'
            '<div class="bill-total">TOTAL: ₹1,29,650</div><div class="slash-bar"></div></div>'
            f'<div class="mini-card clk-card pop-el"><div class="mc-lbl">WITH CLAUDE AI</div>'
            f'<div class="clk-val" id="{sid}-clk">03:00:00</div>'
            '<div class="free-badge">₹0 TEAM • SOLO CREATOR</div></div></div>'
        )
    if k == "missing-team":
        items = "".join(f'<div class="miss-pill pop-el">{t}</div>' for t in ["❌ Website", "❌ Developer", "❌ Designer", "❌ Badi Team"])
        return f'<div class="miss-grid">{items}<div class="red-stamp pop-el">BINAA TEAM KE?</div></div>'
    if k == "matrix-100":
        dots = "".join(f'<i class="mx-cell" id="{sid}-m{i}"></i>' for i in range(100))
        return (
            '<div class="card-hdr"><span>AI EXECUTION MATRIX • 100 TASKS</span><span class="badge-teal" id="mx-num">0 / 100</span></div>'
            f'<div class="mx-grid">{dots}</div>'
            '<div class="card-ftr">1 Human Prompt ──► 100x Output</div>'
        )
    if k == "browser-type":
        pid = f"{sid}-pr"
        typing_list.append({"el": pid, "start": round(t0 + 0.14, 3), "dur": round(d * 0.78, 3), "text": sh["prompt"]})
        return (
            '<div class="chrome-win"><div class="chrome-top"><span class="d r"></span><span class="d y"></span><span class="d g"></span>'
            '<span class="url-bar">🔒 claude.ai/new</span></div>'
            f'<div class="chrome-body"><div class="prompt-inp"><span id="{pid}"></span><span class="caret"></span></div>'
            '<div class="prompt-chips"><span>✔ Role</span><span>✔ Context</span><span>✔ Format</span></div></div></div>'
        )
    if k == "cursor-gen":
        return (
            '<div class="chrome-win"><div class="chrome-top"><span class="d r"></span><span class="d y"></span><span class="d g"></span>'
            '<span class="url-bar">⚡ claude.ai/artifacts</span></div>'
            '<div class="chrome-body center-col">'
            f'<div class="gen-btn" id="{sid}-btn">GENERATE OUTPUT ⚡</div>'
            f'<svg class="cur-svg" id="{sid}-cur" viewBox="0 0 32 32"><path d="M5 3L27 14L17 18L13 28L5 3Z" fill="#111827" stroke="#FFF" stroke-width="2.4"/></svg>'
            '<div class="check-row"><span class="chk-pill">✔ Prompt Locked</span><span class="chk-pill">✔ Instant Artifacts</span></div></div></div>'
        )
    if k == "proof-web":
        return (
            '<div class="split-2">'
            '<div class="mini-card pop-el"><div class="mc-lbl">LIVE WEBSITE ARTIFACT</div>'
            '<div class="web-hero"><div class="wh-t">FreshCraft Studio</div><div class="wh-sub">Launch in 60 seconds</div>'
            '<div class="pink-oval-btn">Order Now →</div></div></div>'
            '<div class="mini-card dark-sub pop-el"><div class="mc-lbl" style="color:#93C5FD;">MOBILE + DESKTOP</div>'
            '<div class="stat-big">100%</div><div class="stat-lbl">Responsive Live Preview</div></div></div>'
        )
    if k == "proof-plan":
        return (
            '<div class="card-hdr"><span>30-DAY BUSINESS PLAN &amp; DECK</span><span class="pink-oval">✔ Verified Roadmap</span></div>'
            '<svg class="chart-svg" viewBox="0 0 640 160"><path d="M30 135 Q180 120 290 84 T605 22" fill="none" stroke="#0D9488" stroke-width="7" stroke-linecap="round" class="draw-line" stroke-dasharray="700" stroke-dashoffset="700"/></svg>'
            '<div class="check-row"><span class="chk-pill">✔ Budget Table</span><span class="chk-pill">✔ Target Users</span><span class="chk-pill">✔ 30-Day Plan</span></div>'
        )
    if k == "proof-code":
        return (
            '<div class="code-win"><div class="chrome-top dark"><span class="d r"></span><span class="d y"></span><span class="d g"></span><span style="margin-left:10px;color:#93C5FD;">app/page.tsx • TypeScript</span></div>'
            '<pre class="code-pre"><code><span class="kw">export default function</span> <span class="fn">LaunchApp</span>() {{\n  <span class="kw">return</span> &lt;<span class="tag">Dashboard</span> <span class="attr">live</span>={{<span class="num">true</span>}} /&gt;;\n}}</code></pre>'
            '<div class="build-ok">✔ npm run build passed • 0 Errors</div></div>'
        )
    if k == "dark-q":
        return '<div class="giant-q pop-el">?</div><div class="neq-pill pop-el">Chatbot ≠ Digital Team</div>'
    if k == "laser-scan":
        return (
            f'<div class="scan-box"><div class="laser-beam" id="{sid}-beam"></div>'
            '<div class="scan-badges"><span class="sb pop-el">✔ DEEP RESEARCH</span><span class="sb pop-el">✔ CLEAN CODE</span><span class="sb pop-el">✔ UI DESIGN</span></div></div>'
        )
    if k.startswith("role-"):
        data = {
            "role-res":    ("🔍", "#2F80FF", "RESEARCHER", "100-Page PDF ──► 10 Key Facts", "✔ Official Sources Verified"),
            "role-write":  ("✍️", "#EC4899", "WRITER", "Hindi Script + Email + Report", "✔ Zero-Fluff Storytelling"),
            "role-code":   ("💻", "#22C55E", "PROGRAMMER", "Full-Stack Code + Bug Fixes", "✔ Ready to Deploy"),
            "role-design": ("🎨", "#A78BFA", "UI DESIGNER", "Wireframe ──► Modern Deck", "✔ Interactive Artifacts"),
            "role-assist": ("⚡", "#FFC83D", "24/7 ASSISTANT", "Docs • Sheets • Chrome • Tasks", "✔ Daily Workflow Autopilot"),
        }[k]
        return (
            f'<div class="role-card pop-el" style="border-color:{data[1]};">'
            f'<div class="rc-top"><span class="rc-ic">{data[0]}</span><span class="rc-ttl" style="color:{data[1]};">{data[2]}</span></div>'
            f'<div class="rc-mid">{data[3]}</div><div class="rc-ok">{data[4]}</div></div>'
        )
    if k == "hero-claude":
        return '<div class="claude-logo pop-el">CLAUDE AI</div><div class="claude-sub pop-el">ANTHROPIC • ZERO TO PRO MASTERCLASS</div>'
    if k == "zero-pro":
        return (
            '<div class="zp-wrap"><span class="zp-z pop-el">ZERO</span>'
            '<svg width="160" height="60" viewBox="0 0 160 60"><path class="draw-line" d="M10 30 H140 M112 10 L144 30 L112 50" fill="none" stroke="#FFC83D" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="250" stroke-dashoffset="250"/></svg>'
            '<span class="zp-p pop-el">PRO</span></div>'
            '<div class="check-row"><span class="bad-pill">❌ Sirf Timepass Chat</span><span class="sb">✔ Real Work Output</span></div>'
        )
    if k == "live-toggles":
        return (
            '<div class="toggle-grid">'
            '<div class="tg-row pop-el"><span>Role + Context</span><span class="tg-on">ON ●</span></div>'
            '<div class="tg-row pop-el"><span>Artifacts Live Preview</span><span class="tg-on">ON ●</span></div>'
            '<div class="tg-row pop-el"><span>+10% Storyteller Audio</span><span class="tg-on">ON ●</span></div></div>'
        )
    if k == "pillars":
        cards = "".join(f'<div class="pil pop-el"><div class="pil-n">{i+1}</div><div class="pil-v">{t}</div></div>' for i, t in enumerate(sh["items"] if "items" in sh else ["Sahi Context", "Spasht Prompt", "Asli Output"]))
        return f'<div class="pil-wrap">{cards}</div>'
    if k == "finale-cta":
        return (
            '<div class="finale-box pop-el"><div class="fin-tag">@sanskaroot • CLAUDE MASTERCLASS</div>'
            '<div class="fin-btns"><span class="sub-btn">Subscribed ✔</span><span class="cmt-btn">Comment CLAUDE →</span></div></div>'
        )
    return ""


def group_captions(word_timings: list[dict]) -> list[dict]:
    """Groups word timings into crisp 3-5 word chunks without leaving a 1-word orphan."""
    chunks = []
    size = 4
    for i in range(0, len(word_timings), size):
        grp = word_timings[i : i + size]
        if len(grp) == 1 and chunks:
            chunks[-1]["words"].extend(grp)
            chunks[-1]["end"] = grp[-1]["end"]
        else:
            chunks.append({
                "start": grp[0]["start"],
                "end": grp[-1]["end"],
                "words": list(grp),
            })
    return chunks


def build_html(shots: list[dict], captions: list[dict], total_dur: float) -> str:
    sections = []
    typing_defs: list[dict] = []
    for sh in shots:
        markup = shot_card_markup(sh, typing_defs, sh["start"], sh["dur"])
        hl = format_headline(sh["k1"], sh["k2"], sh["box"])
        sections.append(
            f'<section class="shot" id="{sh["id"]}">'
            f'<div class="shot-hl">{hl}</div>'
            f'<div class="cam-rig" id="{sh["id"]}-cam"><div class="stage-card">{markup}</div></div>'
            f'</section>'
        )

    shot_js = []
    timer_id = None
    matrix_id = None
    for i, sh in enumerate(shots):
        t0, t1, d, sid = sh["start"], sh["end"], sh["dur"], sh["id"]
        cam_from, cam_to = {
            "zoom-in":   ("{scale:1.0,x:0}", "{scale:1.08,x:0}"),
            "zoom-out":  ("{scale:1.09,x:0}", "{scale:1.0,x:0}"),
            "pan-left":  ("{scale:1.04,x:20}", "{scale:1.04,x:-20}"),
            "pan-right": ("{scale:1.04,x:-20}", "{scale:1.04,x:20}"),
        }[sh["cam"]]
        shot_js.append(f'tl.set("#{sid}",{{opacity:1}},{t0:.3f});')
        shot_js.append(f'tl.fromTo("#{sid}-cam",{cam_from},{cam_to[:-1]},duration:{d:.3f},ease:"none",immediateRender:{"true" if i==0 else "false"}}},{t0:.3f});')
        shot_js.append(f'tl.fromTo("#{sid} .pop-el",{{y:22,scale:0.92,opacity:0}},{{y:0,scale:1,opacity:1,duration:0.38,stagger:0.1,ease:"back.out(1.6)",immediateRender:{"true" if i==0 else "false"}}},{t0+0.03:.3f});')
        shot_js.append(f'tl.fromTo("#sweep",{{x:0}},{{x:2080,duration:0.5,ease:"power2.inOut",immediateRender:{"true" if i==0 else "false"}}},{max(0, t0-0.08):.3f});')
        if sh["kind"] == "bill-clock":
            timer_id = f"{sid}-clk"
        elif sh["kind"] == "matrix-100":
            matrix_id = {"sid": sid, "start": t0, "dur": d}
        elif sh["kind"] == "cursor-gen":
            shot_js.append(f'tl.to("#{sid}-cur",{{x:84,y:-24,duration:{d*0.5:.3f},ease:"power2.inOut"}},{t0+0.18:.3f});')
            shot_js.append(f'tl.to("#{sid}-btn",{{scale:0.91,duration:0.1,yoyo:true,repeat:1}},{t0+d*0.58:.3f});')
        elif sh["kind"] in {"proof-plan", "zero-pro"}:
            shot_js.append(f'tl.to("#{sid} .draw-line",{{strokeDashoffset:0,duration:{min(0.8, d*0.55):.3f},ease:"power2.out"}},{t0+0.18:.3f});')
        elif sh["kind"] == "laser-scan":
            shot_js.append(f'tl.fromTo("#{sid}-beam",{{y:0}},{{y:220,duration:{d*0.65:.3f},ease:"power1.inOut"}},{t0+0.15:.3f});')
        shot_js.append(f'tl.set("#{sid}",{{opacity:0}},{t1:.3f});')

    steps_html = "".join(f'<span class="st-pill" id="stp-{i}">{s}</span>' for i, s in enumerate(STEPS))
    segs_html = "".join(f'<i class="seg-i" id="seg-{i}"></i>' for i in range(len(SHOT_DEFS)))
    shot_meta_json = json.dumps([{"start": s["start"], "end": s["end"], "step": s["step"], "theme": s["theme"], "pose": s["pose"], "tag": s["tag"], "idx": i+1} for i, s in enumerate(shots)])
    cap_json = json.dumps(captions, ensure_ascii=False)
    typing_json = json.dumps(typing_defs, ensure_ascii=False)
    timer_js = f'const tEl=document.getElementById("{timer_id}");' if timer_id else "const tEl=null;"
    timer_upd = f'if(tEl&&t<={shots[0]["end"]:.3f}){{const p=Math.min(1,t/{shots[0]["dur"]:.3f});const s=Math.max(1,Math.round(10800*(1-p*0.999)));tEl.textContent=`${{String(Math.floor(s/3600)).padStart(2,"0")}}:${{String(Math.floor((s%3600)/60)).padStart(2,"0")}}:${{String(s%60).padStart(2,"0")}}`;}}' if timer_id else ""
    mx_json = json.dumps(matrix_id)

    return f"""<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1280,height=720,initial-scale=1">
<title>Claude AI Masterclass v5.0 — Hybrid Fusion Pilot</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@600;700;800;900&family=Poppins:wght@700;800;900&display=swap');
  *{{box-sizing:border-box;margin:0;padding:0}}
  html,body{{width:1280px;height:720px;overflow:hidden;font-family:"Poppins","Noto Sans Devanagari",system-ui,sans-serif}}
  #stage{{position:relative;width:1280px;height:720px;overflow:hidden;background:#F6F4EC;color:#161B22}}
  #stage.dark-mode{{background:radial-gradient(circle at 50% 38%,rgba(34,197,94,0.20),rgba(5,9,7,0.96) 70%),#050907;color:#FFFFFF}}
  .grid-bg{{position:absolute;inset:0;z-index:0;background-image:linear-gradient(rgba(180,170,145,0.28) 1px,transparent 1px),linear-gradient(90deg,rgba(180,170,145,0.28) 1px,transparent 1px);background-size:40px 40px}}
  #stage.dark-mode .grid-bg{{background-image:linear-gradient(rgba(34,197,94,0.16) 1px,transparent 1px),linear-gradient(90deg,rgba(34,197,94,0.16) 1px,transparent 1px)}}
  #particles{{position:absolute;inset:0;width:1280px;height:720px;z-index:1;pointer-events:none}}
  .light-sweep{{position:absolute;top:-120px;left:-420px;width:280px;height:980px;z-index:19;pointer-events:none;background:linear-gradient(90deg,transparent,rgba(255,255,255,0.26),transparent);transform:rotate(20deg)}}

  /* Top Chrome (I1 + I3) */
  .top-bar{{position:absolute;left:28px;right:28px;top:14px;z-index:25;display:flex;align-items:center;justify-content:space-between}}
  .brand-pill{{display:flex;align-items:center;gap:8px;padding:6px 14px;border-radius:999px;background:#FFFFFF;border:1.5px solid #E5E0D0;font-size:13px;font-weight:800;box-shadow:0 4px 12px rgba(0,0,0,0.05)}}
  #stage.dark-mode .brand-pill{{background:#0F172A;border-color:#22C55E55;color:#FFF}}
  .dot-live{{width:9px;height:9px;border-radius:50%;background:#0D9488}} #stage.dark-mode .dot-live{{background:#22C55E}}
  .step-rail{{display:flex;gap:8px}}
  .st-pill{{padding:5px 12px;border-radius:999px;font-size:12px;font-weight:800;background:#EDE9DC;color:#6B7280;border:1.5px solid transparent}}
  .st-pill.active{{background:#EA580C;color:#FFF}} .st-pill.done{{background:#DCFCE7;color:#15803D;border-color:#86EFAC}}
  #stage.dark-mode .st-pill{{background:#111827;color:#9CA3AF}} #stage.dark-mode .st-pill.active{{background:#22C55E;color:#050907}} #stage.dark-mode .st-pill.done{{background:#064E3B;color:#6EE7B7}}
  .shot-num{{font-size:13px;font-weight:800;color:#6B7280}} #stage.dark-mode .shot-num{{color:#93C5FD}}
  .seg-bar{{position:absolute;left:28px;right:28px;top:54px;height:5px;display:flex;gap:4px;z-index:25}}
  .seg-i{{flex:1;border-radius:4px;background:rgba(0,0,0,0.12)}} #stage.dark-mode .seg-i{{background:rgba(255,255,255,0.15)}}
  .seg-i.on{{background:#0D9488}} #stage.dark-mode .seg-i.on{{background:#22C55E}}

  /* Shots */
  .shot{{position:absolute;inset:0;z-index:6;opacity:0;pointer-events:none}}
  .shot-hl{{position:absolute;left:165px;right:165px;top:72px;text-align:center;z-index:8}}
  .hl-line1,.hl-line2{{font-size:40px;font-weight:900;line-height:1.18}}
  .hl-line2{{color:#0D9488}} #stage.dark-mode .hl-line2{{color:#22C55E}}
  .figma-box{{position:relative;display:inline-block;padding:0 10px;margin:0 4px;border:2.5px solid #EC4899;background:rgba(236,72,153,0.12);color:#EC4899;border-radius:4px}}
  #stage.dark-mode .figma-box{{border-color:#FFC83D;background:rgba(255,200,61,0.14);color:#FFC83D}}
  .figma-box .h{{position:absolute;width:7px;height:7px;background:#FFF;border:2px solid #EC4899}}
  #stage.dark-mode .figma-box .h{{border-color:#FFC83D}}
  .h.tl{{top:-5px;left:-5px}} .h.tr{{top:-5px;right:-5px}} .h.bl{{bottom:-5px;left:-5px}} .h.br{{bottom:-5px;right:-5px}}

  .cam-rig{{position:absolute;left:170px;right:140px;top:174px;height:366px;display:flex;align-items:center;justify-content:center}}
  .stage-card{{width:100%;height:100%;border-radius:22px;background:#FFFFFF;border:2px solid #E5E0D0;box-shadow:0 20px 50px rgba(17,24,39,0.09);padding:26px 32px;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;overflow:hidden}}
  #stage.dark-mode .stage-card{{background:rgba(11,18,32,0.92);border-color:#22C55E66;box-shadow:0 24px 60px rgba(0,0,0,0.55)}}

  /* Inside Cards */
  .split-2{{display:grid;grid-template-columns:1fr 1fr;gap:24px;width:100%}}
  .mini-card{{padding:22px;border-radius:16px;background:#F9FAFB;border:2px solid #E5E7EB;position:relative;text-align:center}}
  .red-bill{{border-color:#EF4444;background:#FEF2F2}} .mc-lbl{{font-size:12px;font-weight:800;letter-spacing:1.4px;color:#6B7280;margin-bottom:10px}}
  .bill-row{{display:flex;justify-content:space-between;font-size:18px;font-weight:700;padding:4px 0;color:#374151}}
  .bill-total{{margin-top:10px;padding-top:8px;border-top:2px dashed #EF4444;font-size:24px;font-weight:900;color:#DC2626}}
  .slash-bar{{position:absolute;left:12px;right:12px;top:52%;height:5px;background:#EF4444;transform:rotate(-8deg)}}
  .clk-card{{border-color:#0D9488;background:#ECFDF5}} .clk-val{{font-size:62px;font-weight:900;color:#0F172A;line-height:1.1}}
  .free-badge{{display:inline-block;margin-top:10px;padding:6px 14px;border-radius:999px;background:#0D9488;color:#FFF;font-size:15px;font-weight:900}}
  .miss-grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px;width:84%}}
  .miss-pill{{padding:20px;border-radius:16px;background:#FEF2F2;border:2px solid #EF4444;font-size:28px;font-weight:900;color:#991B1B;text-align:center}}
  .red-stamp{{position:absolute;padding:10px 26px;border:5px solid #DC2626;border-radius:10px;background:rgba(255,255,255,0.95);color:#DC2626;font-size:34px;font-weight:900;transform:rotate(-7deg);box-shadow:0 12px 26px rgba(220,38,38,0.28)}}
  .card-hdr{{width:100%;display:flex;justify-content:space-between;align-items:center;font-size:15px;font-weight:900;margin-bottom:14px}}
  .badge-teal{{padding:5px 14px;border-radius:999px;background:#0D9488;color:#FFF;font-size:16px}}
  .pink-oval{{padding:5px 14px;border-radius:999px;border:2.5px solid #EC4899;color:#EC4899;font-size:15px;font-weight:900}}
  .mx-grid{{display:grid;grid-template-columns:repeat(20,1fr);gap:6px;width:100%}}
  .mx-cell{{height:16px;border-radius:4px;background:#E5E7EB}} .mx-cell.on{{background:#0D9488}}
  .card-ftr{{margin-top:14px;font-size:18px;font-weight:800;color:#0F172A}}
  .chrome-win{{width:100%;border-radius:16px;overflow:hidden;border:2px solid #CBD5E1;background:#FFF}}
  .chrome-top{{display:flex;align-items:center;gap:6px;padding:10px 14px;background:#F1F5F9;border-bottom:1px solid #E2E8F0}} .chrome-top.dark{{background:#1E293B;border-color:#334155}}
  .d{{width:11px;height:11px;border-radius:50%;display:inline-block}} .d.r{{background:#EF4444}} .d.y{{background:#F59E0B}} .d.g{{background:#22C55E}}
  .url-bar{{margin-left:10px;padding:4px 14px;border-radius:999px;background:#FFF;font-size:13px;font-weight:700;color:#475569}}
  .chrome-body{{padding:24px;position:relative}} .center-col{{display:flex;flex-direction:column;align-items:center;gap:16px}}
  .prompt-inp{{min-height:92px;padding:16px 20px;border-radius:12px;border:2px solid #0D9488;background:#F8FAFC;font-size:24px;font-weight:800;text-align:left;color:#0F172A}}
  .caret{{display:inline-block;width:4px;height:26px;background:#EA580C;vertical-align:middle;margin-left:4px}}
  .prompt-chips,.check-row{{display:flex;gap:12px;margin-top:14px;justify-content:center}}
  .prompt-chips span,.chk-pill{{padding:6px 14px;border-radius:999px;background:#ECFDF5;color:#047857;font-size:14px;font-weight:800;border:1px solid #A7F3D0}}
  .gen-btn{{padding:18px 44px;border-radius:16px;background:linear-gradient(90deg,#0D9488,#EA580C);color:#FFF;font-size:32px;font-weight:900;box-shadow:0 12px 28px rgba(13,148,136,0.35)}}
  .cur-svg{{position:absolute;left:360px;top:96px;width:42px;height:42px}}
  .web-hero{{padding:18px;border-radius:12px;background:linear-gradient(135deg,#FDF2F8,#FCE7F3);border:2px solid #F9A8D4}}
  .wh-t{{font-size:24px;font-weight:900;color:#111827}} .wh-sub{{font-size:14px;font-weight:700;color:#6B7280;margin:4px 0 12px}}
  .pink-oval-btn{{display:inline-block;padding:8px 20px;border-radius:999px;background:#EC4899;color:#FFF;font-size:16px;font-weight:900}}
  .dark-sub{{background:#0F172A;border-color:#2F80FF;color:#FFF}} .stat-big{{font-size:66px;font-weight:900;color:#22C55E;line-height:1}} .stat-lbl{{font-size:16px;font-weight:700;color:#CBD5E1;margin-top:6px}}
  .chart-svg{{width:100%;height:150px}}
  .code-win{{width:100%;border-radius:14px;overflow:hidden;background:#0F172A;border:2px solid #334155}}
  .code-pre{{padding:22px 26px;font-size:22px;font-family:ui-monospace,monospace;color:#E2E8F0;text-align:left;line-height:1.45}}
  .kw{{color:#C084FC}} .fn{{color:#38BDF8}} .tag{{color:#22C55E}} .attr{{color:#FBBF24}} .num{{color:#FB7185}}
  .build-ok{{padding:10px 20px;background:#064E3B;color:#6EE7B7;font-size:16px;font-weight:800}}
  .giant-q{{font-size:150px;font-weight:900;color:#FFC83D;line-height:0.9;text-shadow:0 0 40px rgba(255,200,61,0.7)}}
  .neq-pill{{margin-top:16px;padding:12px 28px;border-radius:999px;background:#7F1D1D;border:2px solid #EF4444;font-size:26px;font-weight:900;color:#FECACA}}
  .scan-box{{width:90%;height:240px;border-radius:18px;border:2px solid #22C55E;background:#091410;position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center}}
  .laser-beam{{position:absolute;left:0;right:0;top:0;height:5px;background:#22C55E;box-shadow:0 0 24px 6px rgba(34,197,94,0.85)}}
  .scan-badges{{display:flex;gap:14px}} .sb{{padding:12px 18px;border-radius:12px;background:#064E3B;border:1.5px solid #22C55E;color:#6EE7B7;font-size:20px;font-weight:900}}
  .bad-pill{{padding:12px 18px;border-radius:12px;background:#7F1D1D;border:1.5px solid #EF4444;color:#FECACA;font-size:20px;font-weight:900}}
  .role-card{{width:86%;padding:28px 36px;border-radius:20px;border:3px solid #22C55E;background:#0B1324;text-align:center}}
  .rc-top{{display:flex;align-items:center;justify-content:center;gap:16px}} .rc-ic{{font-size:52px}} .rc-ttl{{font-size:46px;font-weight:900}}
  .rc-mid{{margin-top:14px;font-size:24px;font-weight:700;color:#E2E8F0}} .rc-ok{{display:inline-block;margin-top:14px;padding:6px 16px;border-radius:999px;background:#064E3B;color:#6EE7B7;font-size:15px;font-weight:800}}
  .claude-logo{{font-size:84px;font-weight:900;color:#FFC83D;text-shadow:0 0 42px rgba(255,200,61,0.6)}} .claude-sub{{font-size:22px;font-weight:800;color:#6EE7B7;letter-spacing:2px}}
  .zp-wrap{{display:flex;align-items:center;gap:28px}} .zp-z{{font-size:86px;font-weight:900;color:#EF4444}} .zp-p{{font-size:86px;font-weight:900;color:#22C55E}}
  .toggle-grid{{width:82%;display:flex;flex-direction:column;gap:14px}}
  .tg-row{{display:flex;justify-content:space-between;align-items:center;padding:16px 24px;border-radius:14px;background:#F1F5F9;border:2px solid #CBD5E1;font-size:24px;font-weight:800}}
  .tg-on{{padding:6px 16px;border-radius:999px;background:#22C55E;color:#FFF;font-size:16px;font-weight:900}}
  .pil-wrap{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;width:100%}}
  .pil{{padding:24px 16px;border-radius:18px;background:#ECFDF5;border:2.5px solid #0D9488;text-align:center}}
  .pil-n{{width:44px;height:44px;margin:0 auto 10px;border-radius:50%;background:#0D9488;color:#FFF;font-size:22px;font-weight:900;line-height:44px}}
  .pil-v{{font-size:24px;font-weight:900;color:#0F172A}}
  .finale-box{{text-align:center}} .fin-tag{{font-size:22px;font-weight:900;color:#0D9488;margin-bottom:20px}}
  .fin-btns{{display:flex;gap:18px;justify-content:center}}
  .sub-btn{{padding:14px 28px;border-radius:999px;background:#111827;color:#FFF;font-size:22px;font-weight:900}}
  .cmt-btn{{padding:14px 28px;border-radius:999px;background:#EC4899;color:#FFF;font-size:22px;font-weight:900}}

  /* Bottom Mascot + Word-Synced Pill Caption + Waveform Footer */
  .mascot-box{{position:absolute;left:22px;bottom:48px;width:138px;height:156px;z-index:22}}
  #stage.dark-mode .mascot-box{{filter:drop-shadow(0 0 14px rgba(34,197,94,0.48))}}
  .mascot-pose{{position:absolute;inset:0;opacity:0}} .mascot-pose.on{{opacity:1}}
  .cap-wrap{{position:absolute;left:180px;right:140px;bottom:56px;z-index:24;display:flex;justify-content:center}}
  .cap-pill{{padding:10px 22px;border-radius:16px;background:#FFFFFF;border:2px solid #E5E0D0;box-shadow:0 10px 26px rgba(0,0,0,0.12);font-size:27px;font-weight:900;display:flex;gap:8px;align-items:center}}
  #stage.dark-mode .cap-pill{{background:#0F172A;border-color:#22C55E66;color:#FFF}}
  .cw{{padding:2px 6px;border-radius:8px;color:#111827}} #stage.dark-mode .cw{{color:#E2E8F0}}
  .cw.hi{{background:#EA580C;color:#FFF}} #stage.dark-mode .cw.hi{{background:#22C55E;color:#050907}}

  .ftr-bar{{position:absolute;left:28px;right:28px;bottom:14px;height:28px;z-index:25;display:flex;align-items:center;gap:14px;font-size:12px;font-weight:800;color:#6B7280}}
  #stage.dark-mode .ftr-bar{{color:#93C5FD}}
  .wf{{display:flex;align-items:flex-end;gap:3px;height:18px}} .wf i{{width:4px;border-radius:2px;background:#0D9488;display:block}}
  #stage.dark-mode .wf i{{background:#22C55E}}
  .ftr-prog{{flex:1;height:5px;border-radius:4px;background:rgba(0,0,0,0.1)}} #stage.dark-mode .ftr-prog{{background:rgba(255,255,255,0.14)}}
  .ftr-fill{{height:100%;width:0%;border-radius:4px;background:linear-gradient(90deg,#0D9488,#EC4899)}}
  #stage.dark-mode .ftr-fill{{background:linear-gradient(90deg,#22C55E,#FFC83D)}}
</style>
</head>
<body>
<div id="stage" data-composition-id="root" data-width="1280" data-height="720" data-start="0" data-duration="{total_dur:.2f}">
  <div class="grid-bg"></div>
  <canvas id="particles" width="1280" height="720"></canvas>
  <div class="light-sweep" id="sweep"></div>

  <div class="top-bar">
    <div class="brand-pill"><span class="dot-live"></span><span>@sanskaroot • CLAUDE V5 HYBRID</span></div>
    <div class="step-rail">{steps_html}</div>
    <div class="shot-num" id="shotNum">01 / {len(SHOT_DEFS):02d}</div>
  </div>
  <div class="seg-bar">{segs_html}</div>

  {"".join(sections)}

  <div class="mascot-box" id="mascotBox">{mascot_svg()}</div>
  <div class="cap-wrap"><div class="cap-pill" id="capPill"></div></div>
  <div class="ftr-bar">
    <span>SANSKAROOT V5</span>
    <div class="wf"><i id="w0"></i><i id="w1"></i><i id="w2"></i><i id="w3"></i><i id="w4"></i></div>
    <span id="ftrTag">01 · THE HOOK</span>
    <div class="ftr-prog"><div class="ftr-fill" id="ftrFill"></div></div>
  </div>
</div>
<script src="./node_modules/gsap/dist/gsap.min.js"></script>
<script>
function seeded(i){{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);}}
const ctx=document.getElementById("particles").getContext("2d");
const pts=Array.from({{length:42}},(_,i)=>({{x:seeded(i*2)*1280,y:seeded(i*2+1)*720,r:1.5+seeded(i*3)*2.4,sp:22+seeded(i*5)*34}}));
const SHOTS={shot_meta_json};
const CAPS={cap_json};
const TYPING={typing_json};
const MX={mx_json};
const stageEl=document.getElementById("stage");
const shotNumEl=document.getElementById("shotNum");
const ftrTagEl=document.getElementById("ftrTag");
const capEl=document.getElementById("capPill");
{timer_js}
let lastCap=-1;

function syncAll(t){{
  let cur=SHOTS[0];
  for(const s of SHOTS){{if(t>=s.start&&t<=s.end){{cur=s;break;}}}}
  stageEl.classList.toggle("dark-mode",cur.theme==="dark");
  shotNumEl.textContent=String(cur.idx).padStart(2,"0")+" / "+String(SHOTS.length).padStart(2,"0");
  ftrTagEl.textContent=cur.tag;
  for(let i=0;i<{len(STEPS)};i++){{
    const el=document.getElementById("stp-"+i);
    if(el){{el.classList.toggle("done",i<cur.step);el.classList.toggle("active",i===cur.step);}}
  }}
  for(let i=0;i<SHOTS.length;i++){{
    const sg=document.getElementById("seg-"+i);
    if(sg) sg.classList.toggle("on",i<cur.idx);
  }}
  for(const p of ["shocked","thinking","pointing","explaining","thumbsup"]){{
    const pe=document.getElementById("pose-"+p);
    if(pe) pe.classList.toggle("on",p===cur.pose);
  }}
  const mb=document.getElementById("mascotBox");
  if(mb) mb.style.transform=`translateY(${{(Math.sin(t*3.2)*4).toFixed(1)}}px)`;

  for(let i=0;i<5;i++){{
    const wi=document.getElementById("w"+i);
    if(wi) wi.style.height=(5+Math.round(12*Math.abs(Math.sin(t*7.5+i*1.1))))+"px";
  }}

  ctx.clearRect(0,0,1280,720);
  const dark=cur.theme==="dark";
  for(let i=0;i<pts.length;i++){{
    const p=pts[i];
    ctx.beginPath();
    ctx.arc((p.x+t*p.sp*0.6)%1280,(p.y-t*p.sp+14400)%720,p.r,0,Math.PI*2);
    ctx.fillStyle=dark?"rgba(34,197,94,0.28)":"rgba(13,148,136,0.16)";
    ctx.fill();
  }}

  {timer_upd}
  if(MX&&t>=MX.start&&t<=MX.start+MX.dur+0.2){{
    const p=Math.min(1,Math.max(0,(t-MX.start)/(MX.dur*0.82)));
    const cnt=Math.round(p*100);
    const mn=document.getElementById("mx-num");if(mn) mn.textContent=cnt+" / 100";
    for(let i=0;i<100;i++){{const ce=document.getElementById(MX.sid+"-m"+i);if(ce) ce.classList.toggle("on",i<cnt);}}
  }}
  for(const td of TYPING){{
    const el=document.getElementById(td.el);
    if(el){{const p=Math.max(0,Math.min(1,(t-td.start)/td.dur));el.textContent=td.text.slice(0,Math.floor(p*td.text.length));}}
  }}
  const blink=Math.sin(t*11)>0?"1":"0.15";
  const carets=document.querySelectorAll(".caret");
  for(let i=0;i<carets.length;i++) carets[i].style.opacity=blink;

  let ci=0;
  for(let i=0;i<CAPS.length;i++){{if(t>=CAPS[i].start){{ci=i;}}}}
  const grp=CAPS[ci];
  if(grp){{
    if(ci!==lastCap){{
      lastCap=ci;
      capEl.innerHTML=grp.words.map((w,wi)=>`<span class="cw" id="cw-${{ci}}-${{wi}}">${{w.word}}</span>`).join("");
    }}
    for(let wi=0;wi<grp.words.length;wi++){{
      const we=document.getElementById("cw-"+ci+"-"+wi);
      const w=grp.words[wi];
      if(we) we.classList.toggle("hi",t>=w.start&&t<=w.end);
    }}
  }}
}}

window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true,onUpdate:()=>syncAll(tl.time())}});
tl.to("#ftrFill",{{width:"100%",duration:{total_dur:.3f},ease:"none"}},0);
{"".join(shot_js)}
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
        voice_mp3 = AUDIO_DIR / "v5-story-voice.mp3"
        res = azure_tts.synthesize(
            text=STORY_SCRIPT,
            out_mp3=voice_mp3,
            voice="hi-IN-SwaraNeural",
            emotion="storyteller",
            lang="hi-IN",
        )
        v_dur = ffprobe_dur(voice_mp3)
        print(f"[TTS] v5 storyteller (+10%): {res['engine']} dur={v_dur:.2f}s used={res['monthly_used']}/450000")
        total_dur = round(v_dur + 0.80, 2)
        word_timings = azure_tts.align_word_timings(
            STORY_SCRIPT, v_dur, voice="hi-IN-SwaraNeural", rate="+10%", existing_boundaries=res.get("boundaries")
        )
        for w in word_timings:
            w["start"] = round(w["start"] + 0.16, 3)
            w["end"] = round(w["end"] + 0.16, 3)
    else:
        voice_mp3 = None
        total_dur = 60.0
        word_timings = azure_tts.align_word_timings(STORY_SCRIPT, 59.2, existing_boundaries=[{"offset_s": i*0.42, "duration_s": 0.4, "text": w} for i, w in enumerate(STORY_SCRIPT.split())])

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
        raise SystemExit(f"RULE #7 VIOLATION: max shot {max_shot:.2f}s > 5.0s!")

    if args.generate_tts and voice_mp3 is not None:
        bgm_wav = AUDIO_DIR / "v5-bgm.wav"
        make_bgm(bgm_wav, total_dur)

        # Build SFX track first, then duck BGM under voice via sidechaincompress -> -14 LUFS
        inputs = ["-i", str(voice_mp3), "-i", str(bgm_wav)]
        filters = [
            "[0:a]adelay=160|160,apad=whole_dur={td:.2f},atrim=0:{td:.2f},asplit=2[vmain][vsc]".format(td=total_dur),
            "[1:a]volume=0.85,apad=whole_dur={td:.2f},atrim=0:{td:.2f}[bgm]".format(td=total_dur),
            "[bgm][vsc]sidechaincompress=threshold=0.025:ratio=6:attack=25:release=260[bgm_ducked]",
        ]
        idx = 2
        sfx_labels = []
        for s in shots:
            inputs += ["-i", str(sfx[s["sfx"]])]
            ms = int(s["start"] * 1000)
            vol = 0.25 if s["sfx"] == "whoosh" else 0.34
            filters.append(f"[{idx}:a]adelay={ms}|{ms},volume={vol}[s{idx}]")
            sfx_labels.append(f"[s{idx}]")
            idx += 1
        mix_in = "[vmain][bgm_ducked]" + "".join(sfx_labels)
        filters.append(
            f"{mix_in}amix=inputs={len(sfx_labels)+2}:duration=longest:dropout_transition=0,"
            f"apad=whole_dur={total_dur:.2f},atrim=0:{total_dur:.2f},"
            f"loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
        )
        mixed_m4a = AUDIO_DIR / "v5-pilot-mixed.m4a"
        subprocess.check_call(
            ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", str(mixed_m4a)]
        )
        print(f"[AUDIO] Saved {mixed_m4a}")

    captions = group_captions(word_timings)
    out_html = ROOT / "index.html"
    out_html.write_text(build_html(shots, captions, total_dur), encoding="utf-8")
    (BUILD_DIR / "shots_manifest.json").write_text(
        json.dumps({"total_duration": total_dur, "max_shot_duration": max_shot, "shots": shots, "word_count": len(word_timings)}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"[BUILD] Wrote {out_html}")


if __name__ == "__main__":
    main()
