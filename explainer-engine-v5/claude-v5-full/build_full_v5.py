#!/usr/bin/env python3
"""Claude AI Masterclass v5.0 — Full 16-Scene Hybrid Fusion Documentary Builder.

Strictly implements register/MASTER_EXPLAINER_ENGINE_V5_BENCHMARK.md:
- All 16 scenes from scenes.json (~8,677 chars, full Hindi script preserved 100%)
- Every scene subdivided into rapid 2.6-3.8s interactive shots (hard cap <= 4.5s, avg ~3.2s)
- Dual Modes: v5-Editorial-Light (#F6F4EC) <-> v5-Cyber-Dark Climax (#050907)
- Best-of-All-4 Visual Components: Figma corner-handle headline boxes, 100-block matrix,
  Chrome prompt typing, mouse cursor clicks, live storefront/code/plan/toggle/laser-scan cards,
  5-pose SVG educator mascot, 5-step pill rail, segmented bar, 5-bar waveform footer,
  Word-Synced Floating Pill Captions (align_word_timings), +10% Azure hi-IN-SwaraNeural
  storyteller audio + continuous 118 BPM sidechain-ducked BGM + SFX (-14 LUFS).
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
STEPS = ["1 INTRO", "2 PROMPT", "3 BUILD", "4 SCALE", "5 MASTER"]

# Rich per-scene shot templates mapped dynamically across exact measured narration duration.
# If a scene runs longer than len(shots)*3.6s, shots cycle/extend cleanly with fresh camera/pose angles
# or each scene defines 12-18 distinct shots so max shot duration is ALWAYS <= 4.2s.
SCENE_SHOTS = {
    "scene-01": [
        {"step": 0, "theme": "light", "pose": "shocked",    "cam": "zoom-in",   "sfx": "whoosh", "kind": "bill-clock",   "k1": "Aapke paas",         "k2": "AI Studio?",       "box": "AI Studio?",     "tag": "01 · THE HOOK"},
        {"step": 0, "theme": "light", "pose": "thinking",   "cam": "pan-left",  "sfx": "pop",    "kind": "missing-team", "k1": "Na website,",        "k2": "na badi team?",    "box": "badi team?",     "tag": "01 · NO TEAM NEEDED"},
        {"step": 0, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "chime",  "kind": "matrix-100",   "k1": "100x speed se",      "k2": "execution!",       "box": "execution!",     "tag": "01 · AI MULTIPLIER"},
        {"step": 0, "theme": "light", "pose": "explaining", "cam": "zoom-in",   "sfx": "pop",    "kind": "browser-type", "k1": "Bas apni bhasha",    "k2": "mein likhiye…",    "box": "apni bhasha",    "tag": "01 · LIVE PROMPT", "prompt": "मेरे लिए आधुनिक बिज़नेस वेबसाइट, प्लान और कोड बनाओ…"},
        {"step": 0, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "click",  "kind": "cursor-gen",   "k1": "Ek click aur",       "k2": "output dekho!",    "box": "Ek click",       "tag": "01 · ONE CLICK",   "btn": "GENERATE OUTPUT ⚡"},
        {"step": 0, "theme": "light", "pose": "thumbsup",   "cam": "pan-right", "sfx": "chime",  "kind": "proof-web",    "k1": "Website design",     "k2": "seconds mein!",    "box": "seconds mein!",  "tag": "01 · WEBSITE UI"},
        {"step": 0, "theme": "light", "pose": "explaining", "cam": "zoom-out",  "sfx": "chime",  "kind": "proof-plan",   "k1": "Business plan &",    "k2": "presentation!",    "box": "presentation!",  "tag": "01 · BUSINESS PLAN"},
        {"step": 0, "theme": "light", "pose": "pointing",   "cam": "pan-left",  "sfx": "pop",    "kind": "proof-code",   "k1": "Kaam karne layak",   "k2": "ready code!",      "box": "ready code!",    "tag": "01 · WORKING CODE"},
        {"step": 0, "theme": "dark",  "pose": "shocked",    "cam": "zoom-in",   "sfx": "whoosh", "kind": "dark-q",       "k1": "Ab bada sawaal…",    "k2": "AI ≠ Sirf Q&A!",   "box": "Sirf Q&A!",      "tag": "01 · BIG QUESTION", "qsub": "Kya AI sirf jawaab dene wali machine hai?"},
        {"step": 0, "theme": "dark",  "pose": "pointing",   "cam": "zoom-in",   "sfx": "laser",  "kind": "laser-scan",   "k1": "Asli shakti",        "k2": "scan kijiye!",     "box": "Asli shakti",    "tag": "01 · ROLE SCAN", "badges": ["✔ RESEARCHER", "✔ WRITER", "✔ PROGRAMMER"]},
        {"step": 0, "theme": "dark",  "pose": "explaining", "cam": "pan-right", "sfx": "pop",    "kind": "role-card",    "k1": "Aapka naya",         "k2": "Digital Team!",    "box": "Digital Team!",  "tag": "01 · 5 ROLES", "icon": "⚡", "color": "#22C55E", "title": "5-IN-1 ASSISTANT", "mid": "Researcher • Writer • Coder • Designer • Guide", "ok": "✔ 24/7 Active"},
        {"step": 0, "theme": "dark",  "pose": "thumbsup",   "cam": "zoom-out",  "sfx": "whoosh", "kind": "hero-claude",  "k1": "Swagat hai",         "k2": "Claude Masterclass","box": "Masterclass",   "tag": "01 · CLAUDE AI", "big": "CLAUDE AI", "sub": "ZERO TO PRO • ASLI KAAM"},
        {"step": 0, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "chime",  "kind": "zero-pro",     "k1": "Sirf baat nahi,",    "k2": "asli kaam!",       "box": "asli kaam!",     "tag": "01 · ASK LESS", "left": "CHAT", "right": "WORK", "bad": "❌ Timepass Q&A", "good": "✔ Real Execution"},
        {"step": 0, "theme": "light", "pose": "thumbsup",   "cam": "pan-right", "sfx": "whoosh", "kind": "pillars",      "k1": "Ask Less.",          "k2": "Create More!",     "box": "Create More!",   "tag": "01 · LET'S START", "items": ["Deep Research", "Live Artifacts", "Real Code"]},
    ],
    "scene-02": [
        {"step": 0, "theme": "light", "pose": "thinking",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "hero-claude",  "k1": "Sabse pehle:",       "k2": "Claude AI kya hai?","box": "Claude AI",     "tag": "02 · INTRO", "big": "ANTHROPIC", "sub": "AI ASSISTANT • BEYOND CHAT"},
        {"step": 0, "theme": "light", "pose": "explaining", "cam": "pan-left",  "sfx": "pop",    "kind": "browser-type", "k1": "Saamanya bhasha",    "k2": "mein baat karein", "box": "Saamanya bhasha","tag": "02 · NATURAL LANG", "prompt": "लंबे डॉक्यूमेंट, लेखन, रिसर्च और कोड समझाओ…"},
        {"step": 0, "theme": "light", "pose": "pointing",   "cam": "pan-right", "sfx": "chime",  "kind": "role-card",    "k1": "Research aur",       "k2": "lambi files!",     "box": "lambi files!",   "tag": "02 · LONG DOCS", "icon": "📚", "color": "#0D9488", "title": "LONG DOCUMENTS", "mid": "100+ Page PDFs • Reports • Contracts", "ok": "✔ Deep Context Window"},
        {"step": 0, "theme": "light", "pose": "explaining", "cam": "zoom-in",   "sfx": "pop",    "kind": "proof-code",   "k1": "Lekhan aur",         "k2": "clean coding!",    "box": "clean coding!",  "tag": "02 · CODE & WRITE"},
        {"step": 0, "theme": "dark",  "pose": "shocked",    "cam": "zoom-in",   "sfx": "whoosh", "kind": "split-compare","k1": "ChatGPT ka",         "k2": "clone mat samjho!","box": "clone",          "tag": "02 · NOT A CLONE", "btag": "❌ GALTI", "bttl": "Sirf Doosra Naam", "btxt": "Har AI ki alag taqat aur seema hoti hai", "gtag": "✅ SACHAI", "gttl": "Claude ki Pehchan", "gtxt": "Long docs, crisp writing & complex instructions"},
        {"step": 0, "theme": "dark",  "pose": "pointing",   "cam": "zoom-out",  "sfx": "laser",  "kind": "laser-scan",   "k1": "Claude ki 3",        "k2": "khaas khoobiyan",  "box": "3",              "tag": "02 · CORE STRENGTHS", "badges": ["✔ LONG CONTEXT", "✔ CLEAN WRITING", "✔ COMPLEX CODE"]},
        {"step": 0, "theme": "light", "pose": "explaining", "cam": "pan-left",  "sfx": "chime",  "kind": "matrix-100",   "k1": "Jatil nirdesh,",     "k2": "sateek kaam!",     "box": "sateek kaam!",   "tag": "02 · PRECISION"},
        {"step": 0, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "click",  "kind": "live-toggles", "k1": "Sahi tareeka",       "k2": "seekh liya toh…",  "box": "Sahi tareeka",   "tag": "02 · WORKFLOW", "rows": ["Deep Reading Mode", "Structured Writing", "Code & Logic Engine"]},
        {"step": 0, "theme": "light", "pose": "thumbsup",   "cam": "pan-right", "sfx": "chime",  "kind": "zero-pro",     "k1": "Sirf tool nahi,",    "k2": "kaam ka hissa!",   "box": "kaam ka hissa!", "tag": "02 · DAILY PARTNER", "left": "TOOL", "right": "PARTNER", "bad": "❌ Sirf Q&A", "good": "✔ Workflow Partner"},
        {"step": 0, "theme": "light", "pose": "thumbsup",   "cam": "zoom-out",  "sfx": "pop",    "kind": "pillars",      "k1": "Taiyar ho jaiye",    "k2": "aage badhne ko!",  "box": "aage badhne",    "tag": "02 · READY", "items": ["Read Deeply", "Write Better", "Build Faster"]},
    ],
    "scene-03": [
        {"step": 1, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "browser-type", "k1": "Step 1: Official",    "k2": "website kholiye",  "box": "website",        "tag": "03 · ACCOUNT", "prompt": "https://claude.ai — Account Banaiye aur Login Karein"},
        {"step": 1, "theme": "light", "pose": "explaining", "cam": "pan-left",  "sfx": "click",  "kind": "cursor-gen",   "k1": "Login complete",     "k2": "karein!",          "box": "Login",          "tag": "03 · SIGN IN", "btn": "CONTINUE WITH GOOGLE →"},
        {"step": 1, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "pop",    "kind": "flow-steps",   "k1": "Claude ka main",     "k2": "interface khulega","box": "interface",      "tag": "03 · INTERFACE", "steps": ["1. Sidebar History", "2. Model Picker", "3. Prompt Box", "4. Artifacts View"]},
        {"step": 1, "theme": "dark",  "pose": "thinking",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "dark-q",       "k1": "Ek mahatvapurn",     "k2": "baat samjhiye!",   "box": "baat samjhiye!", "tag": "03 · MODEL CHOICE", "qsub": "Har model har kaam ke liye ek jaisa nahi hota!"},
        {"step": 1, "theme": "dark",  "pose": "explaining", "cam": "pan-right", "sfx": "pop",    "kind": "split-compare","k1": "Kaam ke hisaab",     "k2": "se model chunein", "box": "model chunein",  "tag": "03 · FAST VS DEEP", "btag": "FAST CHAT", "bttl": "Saamanya Baatcheet", "btxt": "Quick questions, short summaries & daily tasks", "gtag": "DEEP REASONING", "gttl": "Jatil Kaam ke Liye", "gtxt": "Complex coding, deep analysis & strategy"},
        {"step": 1, "theme": "dark",  "pose": "pointing",   "cam": "zoom-out",  "sfx": "laser",  "kind": "laser-scan",   "k1": "Usage limits ka",    "k2": "dhyan rakhein!",   "box": "Usage limits",   "tag": "03 · LIMITS CHECK", "badges": ["✔ MESSAGE QUOTA", "✔ FILE LIMITS", "✔ RIGHT MODEL"]},
        {"step": 1, "theme": "light", "pose": "thumbsup",   "cam": "pan-left",  "sfx": "chime",  "kind": "live-toggles", "k1": "Paid plan se",       "k2": "pehle Free try!",  "box": "Free try!",      "tag": "03 · FREE FIRST", "rows": ["Try Free Tier First", "Test Usage Limits", "Upgrade Only If Needed"]},
        {"step": 1, "theme": "light", "pose": "thumbsup",   "cam": "zoom-in",   "sfx": "chime",  "kind": "pillars",      "k1": "Smart Model",        "k2": "Selection Rule:",  "box": "Smart Model",    "tag": "03 · SUMMARY", "items": ["Official Site", "Match Task", "Free First"]},
    ],
    "scene-04": [
        {"step": 1, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "hero-claude",  "k1": "Sabse zaroori",      "k2": "Prompt Engineering!","box": "Prompt Engineering!","tag": "04 · PROMPTING", "big": "PROMPT", "sub": "BETTER INPUT = 10X BETTER OUTPUT"},
        {"step": 1, "theme": "light", "pose": "shocked",    "cam": "pan-left",  "sfx": "pop",    "kind": "browser-type", "k1": "Galat / Kamzor",     "k2": "Prompt dekho:",    "box": "Kamzor",         "tag": "04 · WEAK PROMPT", "prompt": "मेरे लिए एक बिजनेस प्लान बनाओ।"},
        {"step": 1, "theme": "light", "pose": "thinking",   "cam": "zoom-out",  "sfx": "pop",    "kind": "missing-team", "k1": "Isme kya-kya",       "k2": "missing hai?",     "box": "missing",        "tag": "04 · WHY IT FAILS", "items": ["❌ Koi Role nahi", "❌ Koi Context nahi", "❌ Koi Target nahi", "❌ Koi Format nahi"], "stamp": "GENERIC JAWAB!"},
        {"step": 1, "theme": "light", "pose": "explaining", "cam": "zoom-in",   "sfx": "chime",  "kind": "browser-type", "k1": "Ab Power Prompt",    "k2": "dekhiye:",         "box": "Power Prompt",   "tag": "04 · STRONG PROMPT", "prompt": "तुम बिजनेस कंसल्टेंट बनो। बिहार में कम बजट के 3 आइडिया, लागत, जोखिम और 30-दिन प्लान दो।"},
        {"step": 1, "theme": "light", "pose": "pointing",   "cam": "pan-right", "sfx": "pop",    "kind": "split-compare","k1": "Dono outputs mein",  "k2": "zameen-aasman!",   "box": "zameen-aasman!", "tag": "04 · COMPARISON", "btag": "❌ WEAK", "bttl": "General Gyaan", "btxt": "Bina budget, bina market ke generic points", "gtag": "✅ STRONG", "gttl": "30-Day Bihar Action Plan", "gtxt": "Exact cost, customer, earning & risk breakdown"},
        {"step": 1, "theme": "dark",  "pose": "pointing",   "cam": "zoom-in",   "sfx": "laser",  "kind": "pillars",      "k1": "Golden 4-Part",      "k2": "Prompt Formula:",  "box": "4-Part",         "tag": "04 · 4 PRINCIPLES", "items": ["1. Role + 2. Context", "3. Clear Goal", "4. Exact Format"]},
        {"step": 1, "theme": "dark",  "pose": "explaining", "cam": "pan-left",  "sfx": "chime",  "kind": "proof-plan",   "k1": "30-din ka",          "k2": "Action Plan ready!","box": "Action Plan",   "tag": "04 · REAL RESULT"},
        {"step": 1, "theme": "dark",  "pose": "thinking",   "cam": "zoom-in",   "sfx": "pop",    "kind": "dark-q",       "k1": "Pehla jawab",        "k2": "pasand na aaye?",  "box": "pasand na aaye?","tag": "04 · ITERATE", "qsub": "Naya chat shuru karne ki zaroorat nahi!"},
        {"step": 1, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "click",  "kind": "cursor-gen",   "k1": "Usi chat mein",      "k2": "sudhaar bolein!",  "box": "Usi chat",       "tag": "04 · REFINE", "btn": "REFINE IN SAME CHAT ↻"},
        {"step": 1, "theme": "light", "pose": "thumbsup",   "cam": "zoom-out",  "sfx": "chime",  "kind": "live-toggles", "k1": "Behtar nirdesh =",   "k2": "Behtar parinaam!", "box": "Behtar parinaam!","tag": "04 · LOCKED", "rows": ["Role Assigned", "Full Context Given", "Format Specified"]},
    ],
    "scene-05": [
        {"step": 2, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "hero-claude",  "k1": "Claude ki jaadui",   "k2": "takat: Artifacts!","box": "Artifacts!",     "tag": "05 · ARTIFACTS", "big": "ARTIFACTS", "sub": "IDEAS ──► INTERACTIVE PROTOTYPE"},
        {"step": 2, "theme": "light", "pose": "explaining", "cam": "pan-left",  "sfx": "pop",    "kind": "browser-type", "k1": "Website prototype",  "k2": "maang kar dekho",  "box": "prototype",      "tag": "05 · PROMPT", "prompt": "मेरे बिजनेस के लिए एक आधुनिक वेबसाइट प्रोटोटाइप बनाओ…"},
        {"step": 2, "theme": "light", "pose": "thumbsup",   "cam": "pan-right", "sfx": "chime",  "kind": "proof-web",    "k1": "Sirf text nahi,",    "k2": "Live Output!",     "box": "Live Output!",   "tag": "05 · LIVE PREVIEW"},
        {"step": 2, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "click",  "kind": "live-toggles", "k1": "Live badlav",        "k2": "karwaiye:",        "box": "Live badlav",    "tag": "05 · ITERATE UI", "rows": ["Design Aadhunik Banao", "Mobile Screen Optimize", "Naya Section Jodo"]},
        {"step": 2, "theme": "light", "pose": "explaining", "cam": "zoom-out",  "sfx": "chime",  "kind": "zero-pro",     "k1": "Idea se Prototype",  "k2": "ki doori khatam!", "box": "doori khatam!",  "tag": "05 · FAST LAUNCH", "left": "IDEA", "right": "UI", "bad": "❌ Hafton ka Wait", "good": "✔ Turant Prototype"},
        {"step": 2, "theme": "dark",  "pose": "shocked",    "cam": "zoom-in",   "sfx": "whoosh", "kind": "missing-team", "k1": "Lekin ek badi",      "k2": "saavdhani!",       "box": "saavdhani!",     "tag": "05 · SAFETY CHECK", "items": ["⚠️ Security Check", "⚠️ Auth & Data", "⚠️ Mobile Test", "⚠️ Code Audit"], "stamp": "NOT PROD READY!"},
        {"step": 2, "theme": "dark",  "pose": "thumbsup",   "cam": "pan-right", "sfx": "chime",  "kind": "pillars",      "k1": "Launch se pehle",    "k2": "jaanch zaroori!",  "box": "jaanch zaroori!","tag": "05 · VERIFY", "items": ["Prototype Fast", "Inspect Security", "Test Before Live"]},
    ],
    "scene-06": [
        {"step": 2, "theme": "light", "pose": "shocked",    "cam": "zoom-in",   "sfx": "whoosh", "kind": "matrix-100",   "k1": "100 pannon ki",      "k2": "bhaari PDF?",      "box": "100 pannon",     "tag": "06 · 100 PAGES"},
        {"step": 2, "theme": "light", "pose": "pointing",   "cam": "pan-left",  "sfx": "click",  "kind": "cursor-gen",   "k1": "File upload karke",  "k2": "sawaal poochhein", "box": "upload",         "tag": "06 · UPLOAD DOC", "btn": "UPLOAD 100-PAGE PDF 📄"},
        {"step": 2, "theme": "light", "pose": "explaining", "cam": "zoom-in",   "sfx": "pop",    "kind": "flow-steps",   "k1": "Claude se yeh",      "k2": "4 kaam karwaiye:", "box": "4 kaam",         "tag": "06 · 4 PROMPTS", "steps": ["1. Poora Saaransh", "2. Top 10 Points", "3. Risk & Galtiyan", "4. Clean Report"]},
        {"step": 2, "theme": "light", "pose": "pointing",   "cam": "pan-right", "sfx": "chime",  "kind": "proof-plan",   "k1": "Lambi file se",      "k2": "Structured Report!","box": "Structured Report!","tag": "06 · REPORT"},
        {"step": 2, "theme": "dark",  "pose": "shocked",    "cam": "zoom-in",   "sfx": "laser",  "kind": "laser-scan",   "k1": "Par ek zaroori",     "k2": "saavdhani!",       "box": "saavdhani!",     "tag": "06 · FACT CHECK", "badges": ["⚠️ MISREAD RISK", "⚠️ MISSING DATA", "✔ CHECK SOURCE"]},
        {"step": 2, "theme": "dark",  "pose": "thinking",   "cam": "zoom-out",  "sfx": "whoosh", "kind": "split-compare","k1": "Kanooni ya paiso",   "k2": "ka faisla?",       "box": "faisla?",        "tag": "06 · VERIFY", "btag": "❌ BLIND TRUST", "bttl": "AI Summary Maan Lena", "btxt": "AI kabhi-kabhi galat aankda padh sakta hai", "gtag": "✅ SMART RULE", "gttl": "Mool Dastavez Check", "gtxt": "Legal, financial & key stats khud verify karein"},
        {"step": 2, "theme": "light", "pose": "thumbsup",   "cam": "pan-left",  "sfx": "chime",  "kind": "pillars",      "k1": "Document Analysis",  "k2": "Golden Rule:",     "box": "Golden Rule:",   "tag": "06 · SUMMARY", "items": ["Fast Summary", "Spot Risks", "Verify Original"]},
    ],
    "scene-07": [
        {"step": 2, "theme": "light", "pose": "thinking",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "dark-q",       "k1": "Market research",    "k2": "sirf guess se?",   "box": "guess",          "tag": "07 · RESEARCH", "qsub": "Naye business ya tech mein chahiye Sahi Tathya!"},
        {"step": 2, "theme": "light", "pose": "pointing",   "cam": "pan-left",  "sfx": "pop",    "kind": "live-toggles", "k1": "Web Search +",       "k2": "Deep Research!",   "box": "Deep Research!", "tag": "07 · SEARCH TOOLS", "rows": ["Live Web Search", "Multi-Source Compare", "Structured Citation"]},
        {"step": 2, "theme": "light", "pose": "explaining", "cam": "zoom-in",   "sfx": "pop",    "kind": "browser-type", "k1": "Live Example:",      "k2": "Rooftop Solar!",   "box": "Rooftop Solar!", "tag": "07 · LIVE QUERY", "prompt": "भारत में Rooftop Solar सब्सिडी, लागत और आधिकारिक स्रोतों की तुलना करो।"},
        {"step": 2, "theme": "light", "pose": "pointing",   "cam": "pan-right", "sfx": "chime",  "kind": "proof-plan",   "k1": "Yojana, Subsidy &",  "k2": "Cost Comparison!", "box": "Comparison!",    "tag": "07 · DATA CHART"},
        {"step": 2, "theme": "light", "pose": "explaining", "cam": "zoom-out",  "sfx": "pop",    "kind": "role-card",    "k1": "Aadhikarik sroton",  "k2": "ko prathmikta!",   "box": "sroton",         "tag": "07 · OFFICIAL DATA", "icon": "🔎", "color": "#0D9488", "title": "SOURCE PRIORITY", "mid": "Govt Portals • Official Rules • Latest Dates", "ok": "✔ Verified References"},
        {"step": 2, "theme": "dark",  "pose": "shocked",    "cam": "zoom-in",   "sfx": "whoosh", "kind": "hero-claude",  "k1": "Yaad rakhiye:",       "k2": "VERIFY FIRST!",    "box": "VERIFY FIRST!",  "tag": "07 · CRITICAL RULE", "big": "VERIFY", "sub": "AI KA JAWAB ANTIM SATYA NAHI HAI!"},
        {"step": 2, "theme": "dark",  "pose": "pointing",   "cam": "pan-left",  "sfx": "laser",  "kind": "laser-scan",   "k1": "Har khabar mein",    "k2": "3 cheez check:",   "box": "3 cheez",        "tag": "07 · 3 CHECKS", "badges": ["✔ SOURCE LINK", "✔ EXACT DATE", "✔ REAL RULES"]},
        {"step": 2, "theme": "light", "pose": "thumbsup",   "cam": "zoom-out",  "sfx": "chime",  "kind": "pillars",      "k1": "Research ka",        "k2": "Pro Tareeka:",     "box": "Pro Tareeka:",   "tag": "07 · DONE", "items": ["Search Multi-Source", "Prioritize Official", "Verify Dates"]},
    ],
    "scene-08": [
        {"step": 3, "theme": "light", "pose": "shocked",    "cam": "zoom-in",   "sfx": "whoosh", "kind": "missing-team", "k1": "Roz ki sabse",      "k2": "badi samasya!",    "box": "samasya!",       "tag": "08 · THE PROBLEM", "items": ["😩 Naya Chat Kholo", "😩 Phir Context Do", "😩 Goal Samjhao", "😩 Stage Batao"], "stamp": "TIME WASTE!"},
        {"step": 3, "theme": "light", "pose": "pointing",   "cam": "pan-left",  "sfx": "chime",  "kind": "hero-claude",  "k1": "Iska hal hai:",      "k2": "Claude Projects!", "box": "Projects!",      "tag": "08 · WORKSPACES", "big": "PROJECTS", "sub": "HAR KAAM KA ALAG ORGANIZED WORKSPACE"},
        {"step": 3, "theme": "light", "pose": "explaining", "cam": "pan-right", "sfx": "pop",    "kind": "role-card",    "k1": "Project 01:",        "k2": "Aapka Business!",  "box": "Business!",      "tag": "08 · PROJECT 1", "icon": "💼", "color": "#0D9488", "title": "BUSINESS SPACE", "mid": "Strategy Docs • Pitch • Goals Stored", "ok": "✔ Context Always Ready"},
        {"step": 3, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "pop",    "kind": "role-card",    "k1": "Project 02:",        "k2": "Video Production!","box": "Video",          "tag": "08 · PROJECT 2", "icon": "🎬", "color": "#EC4899", "title": "VIDEO STUDIO", "mid": "Scripts • Style Guide • Benchmarks", "ok": "✔ Zero Repeat Intro"},
        {"step": 3, "theme": "light", "pose": "thumbsup",   "cam": "zoom-out",  "sfx": "pop",    "kind": "role-card",    "k1": "Project 03:",        "k2": "Software Dev!",    "box": "Software Dev!",  "tag": "08 · PROJECT 3", "icon": "💻", "color": "#2563EB", "title": "DEV WORKSPACE", "mid": "Codebase Rules • Stack • Architecture", "ok": "✔ Clean Separation"},
        {"step": 3, "theme": "light", "pose": "thumbsup",   "cam": "pan-left",  "sfx": "chime",  "kind": "matrix-100",   "k1": "Har kaam ka",        "k2": "Context set!",     "box": "Context set!",   "tag": "08 · ORGANIZED"},
    ],
    "scene-09": [
        {"step": 3, "theme": "light", "pose": "thinking",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "dark-q",       "k1": "Memory aur",         "k2": "Context ka fark?", "box": "fark?",          "tag": "09 · MEMORY", "qsub": "Kya AI hamesha har purani baat yaad rakhta hai?"},
        {"step": 3, "theme": "light", "pose": "explaining", "cam": "pan-left",  "sfx": "pop",    "kind": "live-toggles", "k1": "Aapki pasand aur",   "k2": "prathmiktaein:",   "box": "prathmiktaein:", "tag": "09 · PREFERENCES", "rows": ["Tone & Language Saved", "Role Preferences", "Context Carry-Over"]},
        {"step": 3, "theme": "dark",  "pose": "shocked",    "cam": "zoom-in",   "sfx": "whoosh", "kind": "split-compare","k1": "Memory ≠",           "k2": "Project Rules!",   "box": "Project Rules!", "tag": "09 · DIFFERENCE", "btag": "MEMORY", "bttl": "Useful Preferences", "btxt": "Helpful hints, par har purani line yaad nahi rehti", "gtag": "PROJECT DOCS", "gttl": "Written Instructions", "gtxt": "Spasht nirdesh aur files hamesha reliable!"},
        {"step": 3, "theme": "dark",  "pose": "pointing",   "cam": "pan-right", "sfx": "laser",  "kind": "laser-scan",   "k1": "Myth bust",          "k2": "karein!",          "box": "Myth bust",      "tag": "09 · REALITY CHECK", "badges": ["❌ 100% RECALL MYTH", "✔ EXPLICIT RULES", "✔ ORGANIZED FILES"]},
        {"step": 3, "theme": "light", "pose": "pointing",   "cam": "zoom-out",  "sfx": "chime",  "kind": "flow-steps",   "k1": "Behtar tareeka:",    "k2": "Likho + Sajaao!",  "box": "Likho",          "tag": "09 · BEST PRACTICE", "steps": ["1. Spasht Nirdesh", "2. Project Files", "3. Clear Format", "4. Reliable Output"]},
        {"step": 3, "theme": "light", "pose": "thumbsup",   "cam": "pan-left",  "sfx": "chime",  "kind": "pillars",      "k1": "Memory + Docs =",    "k2": "Zero Confusion!",  "box": "Zero Confusion!","tag": "09 · LOCKED", "items": ["Save Preferences", "Write Rules", "Keep Clean Docs"]},
    ],
    "scene-10": [
        {"step": 3, "theme": "light", "pose": "thinking",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "flow-steps",   "k1": "Data doosre",        "k2": "apps mein hai?",   "box": "apps",           "tag": "10 · CONNECTORS", "steps": ["Google Drive", "GitHub Repos", "Calendar / Mail", "External Tools"]},
        {"step": 3, "theme": "light", "pose": "pointing",   "cam": "pan-left",  "sfx": "pop",    "kind": "live-toggles", "k1": "Connectors aur",     "k2": "Integrations!",    "box": "Connectors",     "tag": "10 · INTEGRATE", "rows": ["Connect Supported Apps", "Sync External Data", "Automate Context"]},
        {"step": 3, "theme": "dark",  "pose": "shocked",    "cam": "zoom-in",   "sfx": "whoosh", "kind": "hero-claude",  "k1": "Yahan sabse",        "k2": "badi baat: SAFETY!","box": "SAFETY!",       "tag": "10 · SECURITY ALERT", "big": "SECURITY", "sub": "CONNECT KARNE SE PEHLE PERMISSIONS CHECK KAREIN!"},
        {"step": 3, "theme": "dark",  "pose": "pointing",   "cam": "pan-right", "sfx": "laser",  "kind": "laser-scan",   "k1": "2 sawal har",        "k2": "connector se:",    "box": "2 sawal",        "tag": "10 · AUDIT ACCESS", "badges": ["👁️ KYA PADH SAKTA?", "✏️ KYA LIKH SAKTA?", "🔒 SCOPE CHECK"]},
        {"step": 3, "theme": "dark",  "pose": "shocked",    "cam": "zoom-out",  "sfx": "pop",    "kind": "missing-team", "k1": "Andhadhundh",        "k2": "access mat do!",   "box": "mat do!",        "tag": "10 · WARNING", "items": ["🔓 Read All Data?", "🔓 Delete Rights?", "🔓 Unknown Plugin?", "🔓 Blind Trust?"], "stamp": "CHECK FIRST!"},
        {"step": 3, "theme": "light", "pose": "thumbsup",   "cam": "pan-left",  "sfx": "chime",  "kind": "pillars",      "k1": "Permission",         "k2": "Checklist:",       "box": "Permission",     "tag": "10 · SAFE RULE", "items": ["Audit Read Scope", "Limit Write Scope", "Least Privilege"]},
    ],
    "scene-11": [
        {"step": 3, "theme": "light", "pose": "thinking",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "missing-team", "k1": "Roz wahi kaam,",     "k2": "wahi prompt?",     "box": "wahi prompt?",   "tag": "11 · REPEAT PAIN", "items": ["🔁 Same Prompt", "🔁 Same Format", "🔁 Same Rules", "⏳ Daily Waste"], "stamp": "AUTOMATE IT!"},
        {"step": 3, "theme": "light", "pose": "pointing",   "cam": "pan-left",  "sfx": "chime",  "kind": "hero-claude",  "k1": "Ek baar banao:",     "k2": "Claude Skills!",   "box": "Skills!",        "tag": "11 · SKILLS", "big": "SKILLS", "sub": "EK RECIPE LIKHO — BAAR-BAAR SAME QUALITY PAO"},
        {"step": 3, "theme": "light", "pose": "explaining", "cam": "pan-right", "sfx": "pop",    "kind": "role-card",    "k1": "Skill Example 1:",   "k2": "Report Builder",   "box": "Report Builder", "tag": "11 · SKILL 1", "icon": "📊", "color": "#0D9488", "title": "REPORT SKILL", "mid": "Fixed Sections • KPIs • Exact Branding", "ok": "✔ 1-Command Output"},
        {"step": 3, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "pop",    "kind": "role-card",    "k1": "Skill Example 2:",   "k2": "Code Reviewer",    "box": "Code Reviewer",  "tag": "11 · SKILL 2", "icon": "🛠️", "color": "#2563EB", "title": "CODE REVIEW SKILL", "mid": "Bugs • Security • Style Rules Checked", "ok": "✔ Consistent Audit"},
        {"step": 3, "theme": "light", "pose": "thumbsup",   "cam": "zoom-out",  "sfx": "pop",    "kind": "role-card",    "k1": "Skill Example 3:",   "k2": "Video Script!",    "box": "Video Script!",  "tag": "11 · SKILL 3", "icon": "🎬", "color": "#EC4899", "title": "SCRIPT SKILL", "mid": "Hook • Pacing • Hinglish Story Flow", "ok": "✔ Ready to Shoot"},
        {"step": 3, "theme": "dark",  "pose": "explaining", "cam": "pan-left",  "sfx": "click",  "kind": "live-toggles", "k1": "Par use karne se",   "k2": "pehle samjho!",    "box": "pehle samjho!",  "tag": "11 · VERIFY SKILL", "rows": ["Read Skill Instructions", "Check Behavior Rules", "Test Output Quality"]},
    ],
    "scene-12": [
        {"step": 3, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "voice-stage",  "k1": "Sirf likhkar nahi,", "k2": "Bolkar kaam!",     "box": "Bolkar",         "tag": "12 · VOICE MODE"},
        {"step": 3, "theme": "light", "pose": "explaining", "cam": "pan-left",  "sfx": "pop",    "kind": "role-card",    "k1": "Chalte-phirte",      "k2": "Brainstorming!",   "box": "Brainstorming!", "tag": "12 · ON THE GO", "icon": "🎙️", "color": "#0D9488", "title": "LIVE VOICE CHAT", "mid": "Discuss Ideas • Ask Questions Hands-Free", "ok": "✔ Natural Conversation"},
        {"step": 3, "theme": "light", "pose": "pointing",   "cam": "pan-right", "sfx": "click",  "kind": "browser-type", "k1": "Baat ke beech",      "k2": "nirdesh badlein!", "box": "nirdesh badlein!","tag": "12 · LIVE EDIT", "prompt": "रुको, इसे और छोटा करो और 3 उदाहरण जोड़ दो…"},
        {"step": 3, "theme": "dark",  "pose": "thinking",   "cam": "zoom-in",   "sfx": "pop",    "kind": "split-compare","k1": "Plan & Platform",    "k2": "seema samjhein",   "box": "seema",          "tag": "12 · AVAILABILITY", "btag": "NOTE", "bttl": "Har Jagah Same Nahi", "btxt": "Voice features app, OS aur plan ke hisaab se badalte hain", "gtag": "PRO TIP", "gttl": "Idea Capture", "gtxt": "Voice mein soch bolein, chat mein polish karein"},
        {"step": 3, "theme": "light", "pose": "thumbsup",   "cam": "zoom-out",  "sfx": "chime",  "kind": "pillars",      "k1": "Voice Mode",         "k2": "Smart Use:",       "box": "Voice Mode",     "tag": "12 · SUMMARY", "items": ["Speak Naturally", "Iterate Live", "Check Plan Limits"]},
    ],
    "scene-13": [
        {"step": 3, "theme": "light", "pose": "explaining", "cam": "zoom-in",   "sfx": "whoosh", "kind": "flow-steps",   "k1": "Har professional",   "k2": "ki zaroorat:",     "box": "zaroorat:",      "tag": "13 · DOCS & DECKS", "steps": ["Business Deck", "Client Proposal", "Clean Reports", "Simple Guides"]},
        {"step": 3, "theme": "light", "pose": "pointing",   "cam": "pan-left",  "sfx": "pop",    "kind": "browser-type", "k1": "10-Slide Deck",      "k2": "ka Prompt:",       "box": "10-Slide Deck",  "tag": "13 · SLIDE PROMPT", "prompt": "10 स्लाइड का बिजनेस डेक बनाओ — हर स्लाइड का संदेश और बोलने के नोट्स दो।"},
        {"step": 3, "theme": "light", "pose": "pointing",   "cam": "pan-right", "sfx": "chime",  "kind": "proof-plan",   "k1": "Structure + Draft",  "k2": "seconds mein!",    "box": "seconds mein!",  "tag": "13 · STRUCTURE"},
        {"step": 3, "theme": "light", "pose": "explaining", "cam": "zoom-in",   "sfx": "pop",    "kind": "role-card",    "k1": "Har slide mein",     "k2": "speaker notes!",   "box": "speaker notes!", "tag": "13 · NOTES READY", "icon": "📑", "color": "#EC4899", "title": "10-SLIDE BLUEPRINT", "mid": "Key Message + Supporting Stats + Script Notes", "ok": "✔ Ready to Present"},
        {"step": 3, "theme": "dark",  "pose": "thinking",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "split-compare","k1": "Sirf sundar shabd",  "k2": "kaafi nahi!",      "box": "kaafi nahi!",    "tag": "13 · QUALITY", "btag": "❌ FLUFF DECK", "bttl": "Sirf Badi Baatein", "btxt": "Bina data aur sahi kahani ke presentation beasar hai", "gtag": "✅ WINNING DECK", "gttl": "Facts + Clear Story", "gtxt": "Audience ke kaam ki sachhi jankari aur numbers"},
        {"step": 3, "theme": "light", "pose": "thumbsup",   "cam": "zoom-out",  "sfx": "chime",  "kind": "pillars",      "k1": "Docs & Slides",      "k2": "3 Rules:",         "box": "3 Rules:",       "tag": "13 · SUMMARY", "items": ["Clear Structure", "Verified Facts", "Audience Story"]},
    ],
    "scene-14": [
        {"step": 4, "theme": "dark",  "pose": "pointing",   "cam": "zoom-in",   "sfx": "whoosh", "kind": "hero-claude",  "k1": "Sabse shaktishali:", "k2": "Coding & Auto!",   "box": "Coding & Auto!", "tag": "14 · CLAUDE CODE", "big": "CLAUDE CODE", "sub": "BUILD • DEBUG • REFACTOR • AUTOMATE"},
        {"step": 4, "theme": "dark",  "pose": "explaining", "cam": "pan-left",  "sfx": "pop",    "kind": "browser-type", "k1": "AI ko clear",        "k2": "coding nirdesh:",  "box": "coding nirdesh:","tag": "14 · CODE PROMPTS", "prompt": "पहले मौजूदा कोड समझो, बग खोजो, फिर सुरक्षित बदलाव की योजना बनाओ।"},
        {"step": 4, "theme": "dark",  "pose": "pointing",   "cam": "zoom-in",   "sfx": "pop",    "kind": "proof-code",   "k1": "Code likhna &",      "k2": "bugs pakadna!",    "box": "bugs pakadna!",  "tag": "14 · DEBUG"},
        {"step": 4, "theme": "dark",  "pose": "shocked",    "cam": "pan-right", "sfx": "whoosh", "kind": "split-compare","k1": "Code likhvana ≠",    "k2": "Safe Software!",   "box": "Safe Software!", "tag": "14 · REALITY", "btag": "❌ RAW AI CODE", "bttl": "Seedhe Live Kar Dena", "btxt": "Hidden bugs, security holes aur production crash!", "gtag": "✅ ENGINEERING", "gttl": "Test + Review + Git", "gtxt": "Har change pe automated test aur backup"},
        {"step": 4, "theme": "dark",  "pose": "pointing",   "cam": "zoom-in",   "sfx": "laser",  "kind": "laser-scan",   "k1": "Deploy se pehle",    "k2": "3 Safety Gates:",  "box": "3 Safety Gates:","tag": "14 · SAFETY GATES", "badges": ["✔ UNIT TESTS", "✔ SECURITY AUDIT", "✔ GIT BACKUP"]},
        {"step": 4, "theme": "light", "pose": "shocked",    "cam": "zoom-out",  "sfx": "click",  "kind": "missing-team", "k1": "Bina jaanche",       "k2": "Prod mein mat bhejo!","box": "mat bhejo!",   "tag": "14 · PROD GUARD", "items": ["🧪 Test Run", "🔐 Secrets Safe", "📦 Version Control", "👀 Human Review"], "stamp": "TEST FIRST!"},
        {"step": 4, "theme": "light", "pose": "thumbsup",   "cam": "pan-left",  "sfx": "chime",  "kind": "live-toggles", "k1": "Safe AI Coding",     "k2": "Checklist:",       "box": "Safe AI Coding", "tag": "14 · CHECKLIST", "rows": ["Understand Existing Code", "Run Full Tests", "Backup via Git"]},
    ],
    "scene-15": [
        {"step": 4, "theme": "dark",  "pose": "shocked",    "cam": "zoom-in",   "sfx": "whoosh", "kind": "hero-claude",  "k1": "Kadwi sachai:",      "k2": "AI CAN BE WRONG!", "box": "BE WRONG!",      "tag": "15 · TRUTH CHECK", "big": "NOT PERFECT", "sub": "CONFIDENT JAWAB BHI GALAT HO SAKTA HAI!"},
        {"step": 4, "theme": "dark",  "pose": "thinking",   "cam": "pan-left",  "sfx": "pop",    "kind": "missing-team", "k1": "3 khatre jinse",     "k2": "bachna zaroori:",  "box": "bachna",         "tag": "15 · HALLUCINATION", "items": ["⚠️ Purani Info", "⚠️ Galat Tathya", "⚠️ Fake Confidence", "⚠️ Data Leak Risk"], "stamp": "STAY ALERT!"},
        {"step": 4, "theme": "dark",  "pose": "pointing",   "cam": "zoom-in",   "sfx": "laser",  "kind": "laser-scan",   "k1": "Niyam #1:",          "k2": "Tathya Verify!",   "box": "Verify!",        "tag": "15 · RULE 1", "badges": ["✔ CROSS-CHECK FACTS", "✔ OFFICIAL DOCS", "✔ ZERO ASSUMPTIONS"]},
        {"step": 4, "theme": "dark",  "pose": "explaining", "cam": "pan-right", "sfx": "pop",    "kind": "role-card",    "k1": "Niyam #2:",          "k2": "Private Data Safe!","box": "Private Data", "tag": "15 · RULE 2", "icon": "🛡️", "color": "#EF4444", "title": "PRIVACY SHIELD", "mid": "No Passwords • No OTP • No Bank / Aadhaar", "ok": "✔ Protect Sensitive Data"},
        {"step": 4, "theme": "light", "pose": "pointing",   "cam": "zoom-in",   "sfx": "click",  "kind": "live-toggles", "k1": "Niyam #3:",          "k2": "Action Check!",    "box": "Action Check!",  "tag": "15 · RULE 3", "rows": ["Verify External Actions", "Inspect File Changes", "Review Before Deploy"]},
        {"step": 4, "theme": "light", "pose": "thumbsup",   "cam": "zoom-out",  "sfx": "chime",  "kind": "zero-pro",     "k1": "AI madad karega,",   "k2": "Zimmedari Aapki!", "box": "Zimmedari Aapki!","tag": "15 · OWNERSHIP", "left": "SPEED", "right": "TRUST", "bad": "❌ Blind Autopilot", "good": "✔ Human In Loop"},
    ],
    "scene-16": [
        {"step": 4, "theme": "light", "pose": "explaining", "cam": "zoom-in",   "sfx": "whoosh", "kind": "zero-pro",     "k1": "Toh aaj humne",      "k2": "kya seekha?",      "box": "seekha?",        "tag": "16 · RECAP", "left": "CHATBOT", "right": "SYSTEM", "bad": "❌ Sirf Q&A", "good": "✔ Complete AI Workflow"},
        {"step": 4, "theme": "light", "pose": "pointing",   "cam": "pan-left",  "sfx": "chime",  "kind": "matrix-100",   "k1": "Research, Docs,",    "k2": "Code & Workflows!","box": "Workflows!",     "tag": "16 · CAPABILITIES"},
        {"step": 4, "theme": "light", "pose": "thinking",   "cam": "pan-right", "sfx": "pop",    "kind": "split-compare","k1": "Sabse badi baat",    "k2": "Aapka Tareeka!",   "box": "Aapka Tareeka!", "tag": "16 · THE SECRET", "btag": "❌ WEAK QUESTION", "bttl": "Saamanya Jawaab", "btxt": "Adhoora sawaal poochhoge toh adhoora output milega", "gtag": "✅ PRO WORKFLOW", "gttl": "Context + Clarity", "gtxt": "Spasht nirdesh, jaanch aur lagatar sudhaar"},
        {"step": 4, "theme": "dark",  "pose": "pointing",   "cam": "zoom-in",   "sfx": "laser",  "kind": "pillars",      "k1": "4-Step Success",     "k2": "Formula:",         "box": "Formula:",       "tag": "16 · FORMULA", "items": ["Sahi Context", "Spasht Nirdesh", "Jaanch + Sudhaar"]},
        {"step": 4, "theme": "dark",  "pose": "thumbsup",   "cam": "zoom-in",   "sfx": "chime",  "kind": "hero-claude",  "k1": "Aaj hi shuru",       "k2": "kijiye ek kaam!",  "box": "shuru",          "tag": "16 · TAKE ACTION", "big": "LEARN → BUILD", "sub": "EK CHHOTA KAAM CHUNO AUR APNA WORKFLOW BANAO"},
        {"step": 4, "theme": "light", "pose": "pointing",   "cam": "pan-left",  "sfx": "click",  "kind": "cursor-gen",   "k1": "Comment mein",       "k2": "zaroor bataiye:",  "box": "Comment",        "tag": "16 · POLL", "btn": "RESEARCH • BUSINESS • CODE • CONTENT"},
        {"step": 4, "theme": "light", "pose": "thumbsup",   "cam": "zoom-out",  "sfx": "whoosh", "kind": "finale-cta",   "k1": "Seekhte Rahiye.",    "k2": "Banate Rahiye!",   "box": "Banate Rahiye!", "tag": "16 · FINALE"},
    ],
}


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
    """Synthesizes a seamless 118 BPM tech-documentary ambient pad + soft sub pulse."""
    n = int(SR * dur)
    beat_s = 60.0 / 118.0
    chords = [
        (130.81, 196.00, 246.94, 293.66),
        (110.00, 164.81, 220.00, 246.94),
        (87.31,  174.61, 220.00, 261.63),
        (98.00,  196.00, 246.94, 293.66),
    ]
    samples = []
    for i in range(n):
        t = i / SR
        c = chords[int(t / (beat_s * 4)) % len(chords)]
        pad = sum(math.sin(2 * math.pi * f * t) for f in c) * 0.044
        bp = (t % beat_s) / beat_s
        pump = 0.55 + 0.45 * math.sin(math.pi * min(1.0, bp))
        sub = math.sin(2 * math.pi * (c[0] * 0.5) * t) * 0.055 * math.exp(-bp * 3.5)
        tick_p = (t + beat_s * 0.5) % beat_s
        tick = (math.sin(i * 1.9) * math.exp(-tick_p * 75.0) * 0.016) if tick_p < 0.06 else 0.0
        fade = min(1.0, t / 0.35) * min(1.0, max(0.0, (dur - t) / 0.35))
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
    if box and box in k1:
        k1_html = k1.replace(box, f'<span class="figma-box">{box}<i class="h tl"></i><i class="h tr"></i><i class="h bl"></i><i class="h br"></i></span>', 1)
        k2_html = k2
    elif box and box in k2:
        k1_html = k1
        k2_html = k2.replace(box, f'<span class="figma-box">{box}<i class="h tl"></i><i class="h tr"></i><i class="h bl"></i><i class="h br"></i></span>', 1)
    else:
        k1_html, k2_html = k1, k2
    return f'<div class="hl-wrap"><div class="hl-line1">{k1_html}</div><div class="hl-line2">{k2_html}</div></div>'


def mascot_svg() -> str:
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
        raw_items = sh.get("items", ["❌ Website", "❌ Developer", "❌ Designer", "❌ Badi Team"])
        items = "".join(f'<div class="miss-pill pop-el">{t}</div>' for t in raw_items)
        stamp = sh.get("stamp", "BINAA TEAM KE?")
        return f'<div class="miss-grid">{items}<div class="red-stamp pop-el">{stamp}</div></div>'
    if k == "matrix-100":
        dots = "".join(f'<i class="mx-cell" id="{sid}-m{i}"></i>' for i in range(100))
        return (
            '<div class="card-hdr"><span>AI EXECUTION MATRIX • 100 UNITS</span><span class="badge-teal" id="mx-num">0 / 100</span></div>'
            f'<div class="mx-grid">{dots}</div>'
            '<div class="card-ftr">1 Human Prompt ──► 100x Output</div>'
        )
    if k == "browser-type":
        pid = f"{sid}-pr"
        typing_list.append({"el": pid, "start": round(t0 + 0.14, 3), "dur": round(d * 0.78, 3), "text": sh.get("prompt", "Claude AI — Sahi Context + Spasht Format")})
        return (
            '<div class="chrome-win"><div class="chrome-top"><span class="d r"></span><span class="d y"></span><span class="d g"></span>'
            '<span class="url-bar">🔒 claude.ai</span></div>'
            f'<div class="chrome-body"><div class="prompt-inp"><span id="{pid}"></span><span class="caret"></span></div>'
            '<div class="prompt-chips"><span>✔ Role</span><span>✔ Context</span><span>✔ Format</span></div></div></div>'
        )
    if k == "cursor-gen":
        btn = sh.get("btn", "GENERATE OUTPUT ⚡")
        return (
            '<div class="chrome-win"><div class="chrome-top"><span class="d r"></span><span class="d y"></span><span class="d g"></span>'
            '<span class="url-bar">⚡ claude.ai/workspace</span></div>'
            '<div class="chrome-body center-col">'
            f'<div class="gen-btn" id="{sid}-btn">{btn}</div>'
            f'<svg class="cur-svg" id="{sid}-cur" viewBox="0 0 32 32"><path d="M5 3L27 14L17 18L13 28L5 3Z" fill="#111827" stroke="#FFF" stroke-width="2.4"/></svg>'
            '<div class="check-row"><span class="chk-pill">✔ Verified Input</span><span class="chk-pill">✔ Live Output</span></div></div></div>'
        )
    if k == "proof-web":
        return (
            '<div class="split-2">'
            '<div class="mini-card pop-el"><div class="mc-lbl">LIVE WEBSITE ARTIFACT</div>'
            '<div class="web-hero"><div class="wh-t">FreshCraft Studio</div><div class="wh-sub">Interactive UI Prototype</div>'
            '<div class="pink-oval-btn">Live Preview →</div></div></div>'
            '<div class="mini-card dark-sub pop-el"><div class="mc-lbl" style="color:#93C5FD;">MOBILE + DESKTOP</div>'
            '<div class="stat-big">100%</div><div class="stat-lbl">Responsive Live Preview</div></div></div>'
        )
    if k == "proof-plan":
        return (
            '<div class="card-hdr"><span>STRUCTURED REPORT &amp; ACTION PLAN</span><span class="pink-oval">✔ Verified Blueprint</span></div>'
            '<svg class="chart-svg" viewBox="0 0 640 160"><path d="M30 135 Q180 120 290 84 T605 22" fill="none" stroke="#0D9488" stroke-width="7" stroke-linecap="round" class="draw-line" stroke-dasharray="700" stroke-dashoffset="700"/></svg>'
            '<div class="check-row"><span class="chk-pill">✔ Key Metrics</span><span class="chk-pill">✔ Risk Audit</span><span class="chk-pill">✔ Clear Steps</span></div>'
        )
    if k == "proof-code":
        return (
            '<div class="code-win"><div class="chrome-top dark"><span class="d r"></span><span class="d y"></span><span class="d g"></span><span style="margin-left:10px;color:#93C5FD;">app/page.tsx • TypeScript</span></div>'
            '<pre class="code-pre"><code><span class="kw">export default function</span> <span class="fn">ClaudeBuild</span>() {{\n  <span class="kw">return</span> &lt;<span class="tag">ProductionApp</span> <span class="attr">verified</span>={{<span class="num">true</span>}} /&gt;;\n}}</code></pre>'
            '<div class="build-ok">✔ Tests Passed • Security Checked • Ready</div></div>'
        )
    if k == "dark-q":
        qsub = sh.get("qsub", "Chatbot ≠ Digital Team")
        return f'<div class="giant-q pop-el">?</div><div class="neq-pill pop-el">{qsub}</div>'
    if k == "laser-scan":
        badges = "".join(f'<span class="sb pop-el">{b}</span>' for b in sh.get("badges", ["✔ RESEARCH", "✔ CLEAN CODE", "✔ SECURITY"]))
        return f'<div class="scan-box"><div class="laser-beam" id="{sid}-beam"></div><div class="scan-badges">{badges}</div></div>'
    if k == "role-card":
        return (
            f'<div class="role-card pop-el" style="border-color:{sh.get("color","#22C55E")};">'
            f'<div class="rc-top"><span class="rc-ic">{sh.get("icon","⚡")}</span><span class="rc-ttl" style="color:{sh.get("color","#22C55E")};">{sh.get("title","CLAUDE")}</span></div>'
            f'<div class="rc-mid">{sh.get("mid","")}</div><div class="rc-ok">{sh.get("ok","✔ Verified")}</div></div>'
        )
    if k == "hero-claude":
        return f'<div class="claude-logo pop-el">{sh.get("big","CLAUDE AI")}</div><div class="claude-sub pop-el">{sh.get("sub","")}</div>'
    if k == "split-compare":
        return (
            '<div class="split-2">'
            f'<div class="mini-card red-bill pop-el"><div class="mc-lbl" style="color:#DC2626;">{sh["btag"]}</div>'
            f'<div class="cmp-ttl">{sh["bttl"]}</div><div class="cmp-txt">{sh["btxt"]}</div></div>'
            f'<div class="mini-card clk-card pop-el"><div class="mc-lbl" style="color:#047857;">{sh["gtag"]}</div>'
            f'<div class="cmp-ttl" style="color:#065F46;">{sh["gttl"]}</div><div class="cmp-txt" style="color:#0F172A;">{sh["gtxt"]}</div></div></div>'
        )
    if k == "flow-steps":
        cells = "".join(f'<div class="fl-box pop-el"><div class="fl-n">{i+1}</div><div class="fl-t">{t}</div></div>' for i, t in enumerate(sh.get("steps", [])))
        return f'<div class="fl-row">{cells}</div>'
    if k == "zero-pro":
        return (
            f'<div class="zp-wrap"><span class="zp-z pop-el">{sh.get("left","ZERO")}</span>'
            '<svg width="160" height="60" viewBox="0 0 160 60"><path class="draw-line" d="M10 30 H140 M112 10 L144 30 L112 50" fill="none" stroke="#FFC83D" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="250" stroke-dashoffset="250"/></svg>'
            f'<span class="zp-p pop-el">{sh.get("right","PRO")}</span></div>'
            f'<div class="check-row"><span class="bad-pill">{sh.get("bad","❌ Normal")}</span><span class="sb">{sh.get("good","✔ Pro Workflow")}</span></div>'
        )
    if k == "live-toggles":
        rows = "".join(f'<div class="tg-row pop-el"><span>{r}</span><span class="tg-on">ON ●</span></div>' for r in sh.get("rows", ["Role + Context", "Live Preview", "Safety Check"]))
        return f'<div class="toggle-grid">{rows}</div>'
    if k == "voice-stage":
        bars = "".join(f'<i class="vs-b" id="{sid}-vb{i}"></i>' for i in range(18))
        return f'<div class="vs-mic pop-el">🎙️ VOICE MODE LIVE</div><div class="vs-wave">{bars}</div><div class="vs-sub">Hands-Free Ideation • Instant Refinement</div>'
    if k == "pillars":
        cards = "".join(f'<div class="pil pop-el"><div class="pil-n">{i+1}</div><div class="pil-v">{t}</div></div>' for i, t in enumerate(sh.get("items", ["Context", "Clarity", "Verify"])))
        return f'<div class="pil-wrap">{cards}</div>'
    if k == "finale-cta":
        return (
            '<div class="finale-box pop-el"><div class="fin-tag">@sanskaroot • CLAUDE AI MASTERCLASS V5</div>'
            '<div class="fin-btns"><span class="sub-btn">Subscribed ✔</span><span class="cmt-btn">Comment CLAUDE →</span></div></div>'
        )
    return ""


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


def expand_shots(raw_shots: list[dict], total_dur: float, scene_num: int) -> list[dict]:
    """Ensures every shot duration is strictly <= 4.0s by appending fresh variation beats if needed."""
    min_count = max(len(raw_shots), math.ceil(total_dur / 3.8))
    expanded = []
    cams = ["zoom-in", "pan-left", "zoom-out", "pan-right"]
    for i in range(min_count):
        base = dict(raw_shots[i % len(raw_shots)])
        base["id"] = f"sc{scene_num:02d}_s{i+1:02d}"
        if i >= len(raw_shots):
            base["cam"] = cams[i % len(cams)]
        expanded.append(base)
    shot_dur = total_dur / len(expanded)
    out = []
    for i, sh in enumerate(expanded):
        st = round(i * shot_dur, 3)
        en = round((i + 1) * shot_dur, 3) if i < len(expanded) - 1 else total_dur
        out.append({**sh, "start": st, "end": en, "dur": round(en - st, 3)})
    return out


def build_scene_html(scene_num: int, total_scenes: int, shots: list[dict], captions: list[dict], total_dur: float) -> str:
    sections = []
    typing_defs: list[dict] = []
    for sh in shots:
        markup = shot_card_markup(sh, typing_defs, sh["start"], sh["dur"])
        hl = format_headline(sh["k1"], sh["k2"], sh.get("box", ""))
        sections.append(
            f'<section class="shot" id="{sh["id"]}">'
            f'<div class="shot-hl">{hl}</div>'
            f'<div class="cam-rig" id="{sh["id"]}-cam"><div class="stage-card">{markup}</div></div>'
            f'</section>'
        )

    shot_js = []
    timer_ids, matrix_defs, voice_defs = [], [], []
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
            timer_ids.append({"id": f"{sid}-clk", "start": t0, "dur": d})
        elif sh["kind"] == "matrix-100":
            matrix_defs.append({"sid": sid, "start": t0, "dur": d})
        elif sh["kind"] == "voice-stage":
            voice_defs.append({"sid": sid, "start": t0, "end": t1})
        elif sh["kind"] == "cursor-gen":
            shot_js.append(f'tl.to("#{sid}-cur",{{x:84,y:-24,duration:{d*0.5:.3f},ease:"power2.inOut"}},{t0+0.18:.3f});')
            shot_js.append(f'tl.to("#{sid}-btn",{{scale:0.91,duration:0.1,yoyo:true,repeat:1}},{t0+d*0.58:.3f});')
        elif sh["kind"] in {"proof-plan", "zero-pro"}:
            shot_js.append(f'tl.to("#{sid} .draw-line",{{strokeDashoffset:0,duration:{min(0.8, d*0.55):.3f},ease:"power2.out"}},{t0+0.18:.3f});')
        elif sh["kind"] == "laser-scan":
            shot_js.append(f'tl.fromTo("#{sid}-beam",{{y:0}},{{y:220,duration:{d*0.65:.3f},ease:"power1.inOut"}},{t0+0.15:.3f});')
        shot_js.append(f'tl.set("#{sid}",{{opacity:0}},{t1:.3f});')

    steps_html = "".join(f'<span class="st-pill" id="stp-{i}">{s}</span>' for i, s in enumerate(STEPS))
    segs_html = "".join(f'<i class="seg-i" id="seg-{i}"></i>' for i in range(len(shots)))
    shot_meta_json = json.dumps([{"start": s["start"], "end": s["end"], "step": s["step"], "theme": s["theme"], "pose": s["pose"], "tag": s["tag"], "idx": i+1} for i, s in enumerate(shots)])
    cap_json = json.dumps(captions, ensure_ascii=False)
    typing_json = json.dumps(typing_defs, ensure_ascii=False)
    timers_json = json.dumps(timer_ids)
    mx_json = json.dumps(matrix_defs)
    vs_json = json.dumps(voice_defs)

    return f"""<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1280,height=720,initial-scale=1">
<title>Claude AI Masterclass v5.0 — Scene {scene_num:02d}</title>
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

  .split-2{{display:grid;grid-template-columns:1fr 1fr;gap:24px;width:100%}}
  .mini-card{{padding:22px;border-radius:16px;background:#F9FAFB;border:2px solid #E5E7EB;position:relative;text-align:center}}
  .red-bill{{border-color:#EF4444;background:#FEF2F2}} .mc-lbl{{font-size:12px;font-weight:800;letter-spacing:1.4px;color:#6B7280;margin-bottom:10px}}
  .cmp-ttl{{font-size:26px;font-weight:900;color:#991B1B;margin-bottom:8px}} .cmp-txt{{font-size:18px;font-weight:700;color:#374151;line-height:1.35}}
  .bill-row{{display:flex;justify-content:space-between;font-size:18px;font-weight:700;padding:4px 0;color:#374151}}
  .bill-total{{margin-top:10px;padding-top:8px;border-top:2px dashed #EF4444;font-size:24px;font-weight:900;color:#DC2626}}
  .slash-bar{{position:absolute;left:12px;right:12px;top:52%;height:5px;background:#EF4444;transform:rotate(-8deg)}}
  .clk-card{{border-color:#0D9488;background:#ECFDF5}} .clk-val{{font-size:62px;font-weight:900;color:#0F172A;line-height:1.1}}
  .free-badge{{display:inline-block;margin-top:10px;padding:6px 14px;border-radius:999px;background:#0D9488;color:#FFF;font-size:15px;font-weight:900}}
  .miss-grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px;width:84%;position:relative}}
  .miss-pill{{padding:20px;border-radius:16px;background:#FEF2F2;border:2px solid #EF4444;font-size:25px;font-weight:900;color:#991B1B;text-align:center}}
  .red-stamp{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(-7deg);padding:8px 22px;border:5px solid #DC2626;border-radius:10px;background:rgba(255,255,255,0.96);color:#DC2626;font-size:28px;font-weight:900;box-shadow:0 12px 26px rgba(220,38,38,0.28);white-space:nowrap}}
  .card-hdr{{width:100%;display:flex;justify-content:space-between;align-items:center;font-size:15px;font-weight:900;margin-bottom:14px}}
  .badge-teal{{padding:5px 14px;border-radius:999px;background:#0D9488;color:#FFF;font-size:16px}}
  .pink-oval{{padding:5px 14px;border-radius:999px;border:2.5px solid #EC4899;color:#EC4899;font-size:15px;font-weight:900}}
  .mx-grid{{display:grid;grid-template-columns:repeat(20,1fr);gap:6px;width:100%}}
  .mx-cell{{height:16px;border-radius:4px;background:#E5E7EB}} .mx-cell.on{{background:#0D9488}}
  .card-ftr{{margin-top:14px;font-size:18px;font-weight:800;color:#0F172A}} #stage.dark-mode .card-ftr{{color:#E2E8F0}}
  .chrome-win{{width:100%;border-radius:16px;overflow:hidden;border:2px solid #CBD5E1;background:#FFF}}
  .chrome-top{{display:flex;align-items:center;gap:6px;padding:10px 14px;background:#F1F5F9;border-bottom:1px solid #E2E8F0}} .chrome-top.dark{{background:#1E293B;border-color:#334155}}
  .d{{width:11px;height:11px;border-radius:50%;display:inline-block}} .d.r{{background:#EF4444}} .d.y{{background:#F59E0B}} .d.g{{background:#22C55E}}
  .url-bar{{margin-left:10px;padding:4px 14px;border-radius:999px;background:#FFF;font-size:13px;font-weight:700;color:#475569}}
  .chrome-body{{padding:24px;position:relative}} .center-col{{display:flex;flex-direction:column;align-items:center;gap:16px}}
  .prompt-inp{{min-height:92px;padding:16px 20px;border-radius:12px;border:2px solid #0D9488;background:#F8FAFC;font-size:23px;font-weight:800;text-align:left;color:#0F172A}}
  .caret{{display:inline-block;width:4px;height:24px;background:#EA580C;vertical-align:middle;margin-left:4px}}
  .prompt-chips,.check-row{{display:flex;gap:12px;margin-top:14px;justify-content:center;flex-wrap:wrap}}
  .prompt-chips span,.chk-pill{{padding:6px 14px;border-radius:999px;background:#ECFDF5;color:#047857;font-size:14px;font-weight:800;border:1px solid #A7F3D0}}
  .gen-btn{{padding:16px 38px;border-radius:16px;background:linear-gradient(90deg,#0D9488,#EA580C);color:#FFF;font-size:28px;font-weight:900;box-shadow:0 12px 28px rgba(13,148,136,0.35)}}
  .cur-svg{{position:absolute;left:360px;top:96px;width:42px;height:42px}}
  .web-hero{{padding:18px;border-radius:12px;background:linear-gradient(135deg,#FDF2F8,#FCE7F3);border:2px solid #F9A8D4}}
  .wh-t{{font-size:24px;font-weight:900;color:#111827}} .wh-sub{{font-size:14px;font-weight:700;color:#6B7280;margin:4px 0 12px}}
  .pink-oval-btn{{display:inline-block;padding:8px 20px;border-radius:999px;background:#EC4899;color:#FFF;font-size:16px;font-weight:900}}
  .dark-sub{{background:#0F172A;border-color:#2F80FF;color:#FFF}} .stat-big{{font-size:66px;font-weight:900;color:#22C55E;line-height:1}} .stat-lbl{{font-size:16px;font-weight:700;color:#CBD5E1;margin-top:6px}}
  .chart-svg{{width:100%;height:150px}}
  .code-win{{width:100%;border-radius:14px;overflow:hidden;background:#0F172A;border:2px solid #334155}}
  .code-pre{{padding:22px 26px;font-size:21px;font-family:ui-monospace,monospace;color:#E2E8F0;text-align:left;line-height:1.45}}
  .kw{{color:#C084FC}} .fn{{color:#38BDF8}} .tag{{color:#22C55E}} .attr{{color:#FBBF24}} .num{{color:#FB7185}}
  .build-ok{{padding:10px 20px;background:#064E3B;color:#6EE7B7;font-size:16px;font-weight:800}}
  .giant-q{{font-size:144px;font-weight:900;color:#FFC83D;line-height:0.9;text-shadow:0 0 40px rgba(255,200,61,0.7)}}
  .neq-pill{{margin-top:16px;padding:12px 26px;border-radius:999px;background:#7F1D1D;border:2px solid #EF4444;font-size:24px;font-weight:900;color:#FECACA}}
  .scan-box{{width:92%;height:240px;border-radius:18px;border:2px solid #22C55E;background:#091410;position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center}}
  .laser-beam{{position:absolute;left:0;right:0;top:0;height:5px;background:#22C55E;box-shadow:0 0 24px 6px rgba(34,197,94,0.85)}}
  .scan-badges{{display:flex;gap:14px;flex-wrap:wrap;justify-content:center;padding:0 16px}} .sb{{padding:12px 18px;border-radius:12px;background:#064E3B;border:1.5px solid #22C55E;color:#6EE7B7;font-size:19px;font-weight:900}}
  .bad-pill{{padding:12px 18px;border-radius:12px;background:#7F1D1D;border:1.5px solid #EF4444;color:#FECACA;font-size:19px;font-weight:900}}
  .role-card{{width:88%;padding:28px 34px;border-radius:20px;border:3px solid #22C55E;background:#0B1324;text-align:center}}
  .rc-top{{display:flex;align-items:center;justify-content:center;gap:16px}} .rc-ic{{font-size:50px}} .rc-ttl{{font-size:44px;font-weight:900}}
  .rc-mid{{margin-top:14px;font-size:23px;font-weight:700;color:#E2E8F0}} .rc-ok{{display:inline-block;margin-top:14px;padding:6px 16px;border-radius:999px;background:#064E3B;color:#6EE7B7;font-size:15px;font-weight:800}}
  .claude-logo{{font-size:78px;font-weight:900;color:#FFC83D;text-shadow:0 0 42px rgba(255,200,61,0.6)}} #stage:not(.dark-mode) .claude-logo{{color:#0D9488;text-shadow:none}}
  .claude-sub{{font-size:21px;font-weight:800;color:#6EE7B7;letter-spacing:1.5px;margin-top:10px}} #stage:not(.dark-mode) .claude-sub{{color:#374151}}
  .fl-row{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;width:100%}}
  .fl-box{{padding:22px 14px;border-radius:16px;background:#F8FAFC;border:2px solid #0D9488;text-align:center}}
  .fl-n{{width:38px;height:38px;margin:0 auto 10px;border-radius:50%;background:#0D9488;color:#FFF;font-size:18px;font-weight:900;line-height:38px}}
  .fl-t{{font-size:19px;font-weight:800;color:#0F172A}}
  .zp-wrap{{display:flex;align-items:center;gap:26px}} .zp-z{{font-size:76px;font-weight:900;color:#EF4444}} .zp-p{{font-size:76px;font-weight:900;color:#22C55E}}
  .toggle-grid{{width:84%;display:flex;flex-direction:column;gap:14px}}
  .tg-row{{display:flex;justify-content:space-between;align-items:center;padding:16px 24px;border-radius:14px;background:#F1F5F9;border:2px solid #CBD5E1;font-size:23px;font-weight:800;color:#0F172A}}
  .tg-on{{padding:6px 16px;border-radius:999px;background:#22C55E;color:#FFF;font-size:15px;font-weight:900}}
  .vs-mic{{padding:10px 24px;border-radius:999px;background:#0D9488;color:#FFF;font-size:20px;font-weight:900;margin-bottom:22px}}
  .vs-wave{{display:flex;align-items:center;gap:10px;height:110px}} .vs-b{{width:14px;border-radius:8px;background:linear-gradient(180deg,#0D9488,#EC4899);display:block}}
  .vs-sub{{margin-top:20px;font-size:18px;font-weight:800;color:#475569}}
  .pil-wrap{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;width:100%}}
  .pil{{padding:24px 16px;border-radius:18px;background:#ECFDF5;border:2.5px solid #0D9488;text-align:center}}
  .pil-n{{width:44px;height:44px;margin:0 auto 10px;border-radius:50%;background:#0D9488;color:#FFF;font-size:22px;font-weight:900;line-height:44px}}
  .pil-v{{font-size:23px;font-weight:900;color:#0F172A}}
  .finale-box{{text-align:center}} .fin-tag{{font-size:22px;font-weight:900;color:#0D9488;margin-bottom:20px}}
  .fin-btns{{display:flex;gap:18px;justify-content:center}}
  .sub-btn{{padding:14px 28px;border-radius:999px;background:#111827;color:#FFF;font-size:22px;font-weight:900}}
  .cmt-btn{{padding:14px 28px;border-radius:999px;background:#EC4899;color:#FFF;font-size:22px;font-weight:900}}

  .mascot-box{{position:absolute;left:22px;bottom:48px;width:138px;height:156px;z-index:22}}
  #stage.dark-mode .mascot-box{{filter:drop-shadow(0 0 14px rgba(34,197,94,0.48))}}
  .mascot-pose{{position:absolute;inset:0;opacity:0}} .mascot-pose.on{{opacity:1}}
  .cap-wrap{{position:absolute;left:180px;right:140px;bottom:56px;z-index:24;display:flex;justify-content:center}}
  .cap-pill{{padding:10px 22px;border-radius:16px;background:#FFFFFF;border:2px solid #E5E0D0;box-shadow:0 10px 26px rgba(0,0,0,0.12);font-size:25px;font-weight:900;display:flex;gap:7px;align-items:center;white-space:nowrap}}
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
    <div class="brand-pill"><span class="dot-live"></span><span>@sanskaroot • CH {scene_num:02d}/{total_scenes:02d}</span></div>
    <div class="step-rail">{steps_html}</div>
    <div class="shot-num" id="shotNum">01 / {len(shots):02d}</div>
  </div>
  <div class="seg-bar">{segs_html}</div>

  {"".join(sections)}

  <div class="mascot-box" id="mascotBox">{mascot_svg()}</div>
  <div class="cap-wrap"><div class="cap-pill" id="capPill"></div></div>
  <div class="ftr-bar">
    <span>SANSKAROOT V5</span>
    <div class="wf"><i id="w0"></i><i id="w1"></i><i id="w2"></i><i id="w3"></i><i id="w4"></i></div>
    <span id="ftrTag">{shots[0]["tag"]}</span>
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
const TIMERS={timers_json};
const MXS={mx_json};
const VSS={vs_json};
const stageEl=document.getElementById("stage");
const shotNumEl=document.getElementById("shotNum");
const ftrTagEl=document.getElementById("ftrTag");
const capEl=document.getElementById("capPill");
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

  for(const tm of TIMERS){{
    const el=document.getElementById(tm.id);
    if(el&&t>=tm.start&&t<=tm.start+tm.dur+0.2){{
      const p=Math.min(1,Math.max(0,(t-tm.start)/tm.dur));
      const s=Math.max(1,Math.round(10800*(1-p*0.999)));
      el.textContent=`${{String(Math.floor(s/3600)).padStart(2,"0")}}:${{String(Math.floor((s%3600)/60)).padStart(2,"0")}}:${{String(s%60).padStart(2,"0")}}`;
    }}
  }}
  for(const mx of MXS){{
    if(t>=mx.start&&t<=mx.start+mx.dur+0.2){{
      const p=Math.min(1,Math.max(0,(t-mx.start)/(mx.dur*0.82)));
      const cnt=Math.round(p*100);
      const mn=document.getElementById("mx-num");if(mn) mn.textContent=cnt+" / 100";
      for(let i=0;i<100;i++){{const ce=document.getElementById(mx.sid+"-m"+i);if(ce) ce.classList.toggle("on",i<cnt);}}
    }}
  }}
  for(const vs of VSS){{
    if(t>=vs.start&&t<=vs.end+0.2){{
      for(let i=0;i<18;i++){{
        const b=document.getElementById(vs.sid+"-vb"+i);
        if(b) b.style.height=(18+Math.round(78*Math.abs(Math.sin(t*6.4+i*0.55))))+"px";
      }}
    }}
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
    data = json.loads((ROOT / "scenes.json").read_text(encoding="utf-8"))
    scenes = data["scenes"]
    total_scenes = len(scenes)

    import azure_tts
    manifest = []
    max_shot_global = 0.0
    total_dur_all = 0.0
    total_shots_all = 0

    for idx, sc in enumerate(scenes, start=1):
        sid = sc["id"]
        text = sc["narration"]
        raw_shots = SCENE_SHOTS[sid]

        if args.generate_tts:
            voice_mp3 = AUDIO_DIR / f"{sid}-voice.mp3"
            res = azure_tts.synthesize(
                text=text,
                out_mp3=voice_mp3,
                voice="hi-IN-SwaraNeural",
                emotion="storyteller",
                lang="hi-IN",
            )
            v_dur = ffprobe_dur(voice_mp3)
            total_dur = round(v_dur + 0.55, 2)
            word_timings = azure_tts.align_word_timings(
                text, v_dur, voice="hi-IN-SwaraNeural", rate="+10%", existing_boundaries=res.get("boundaries")
            )
            for w in word_timings:
                w["start"] = round(w["start"] + 0.14, 3)
                w["end"] = round(w["end"] + 0.14, 3)
        else:
            voice_mp3 = None
            # Estimate duration at locked +10% (~137.2 WPM = 2.287 words/s) for offline dry-run
            words = [w for w in text.split() if w.strip()]
            v_dur = max(24.0, round(len(words) / 2.287, 2))
            total_dur = round(v_dur + 0.55, 2)
            word_timings = azure_tts.align_word_timings(
                text, v_dur, existing_boundaries=[{"offset_s": i * (v_dur / len(words)), "duration_s": (v_dur / len(words)) * 0.9, "text": w} for i, w in enumerate(words)]
            )

        shots = expand_shots(raw_shots, total_dur, idx)
        max_sc_shot = max(s["dur"] for s in shots)
        max_shot_global = max(max_shot_global, max_sc_shot)
        total_dur_all += total_dur
        total_shots_all += len(shots)

        if max_sc_shot > 5.0:
            raise SystemExit(f"RULE #7 VIOLATION in {sid}: max shot {max_sc_shot:.2f}s > 5.0s!")

        if args.generate_tts and voice_mp3 is not None:
            bgm_wav = AUDIO_DIR / f"{sid}-bgm.wav"
            make_bgm(bgm_wav, total_dur)
            inputs = ["-i", str(voice_mp3), "-i", str(bgm_wav)]
            filters = [
                f"[0:a]adelay=140|140,apad=whole_dur={total_dur:.2f},atrim=0:{total_dur:.2f},asplit=2[vmain][vsc]",
                f"[1:a]volume=0.82,apad=whole_dur={total_dur:.2f},atrim=0:{total_dur:.2f}[bgm]",
                "[bgm][vsc]sidechaincompress=threshold=0.025:ratio=6:attack=25:release=260[bgm_ducked]",
            ]
            a_idx = 2
            sfx_labels = []
            for s in shots:
                inputs += ["-i", str(sfx[s["sfx"]])]
                ms = int(s["start"] * 1000)
                vol = 0.24 if s["sfx"] == "whoosh" else 0.32
                filters.append(f"[{a_idx}:a]adelay={ms}|{ms},volume={vol}[s{a_idx}]")
                sfx_labels.append(f"[s{a_idx}]")
                a_idx += 1
            mix_in = "[vmain][bgm_ducked]" + "".join(sfx_labels)
            filters.append(
                f"{mix_in}amix=inputs={len(sfx_labels)+2}:duration=longest:dropout_transition=0,"
                f"apad=whole_dur={total_dur:.2f},atrim=0:{total_dur:.2f},"
                f"loudnorm=I=-14:TP=-1.5:LRA=11[aout]"
            )
            mixed_m4a = AUDIO_DIR / f"{sid}-mixed.m4a"
            subprocess.check_call(
                ["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", str(mixed_m4a)]
            )

        captions = group_captions(word_timings)
        html_path = BUILD_DIR / f"{sid}.html"
        html_path.write_text(build_scene_html(idx, total_scenes, shots, captions, total_dur), encoding="utf-8")
        manifest.append({"id": sid, "duration_s": total_dur, "shot_count": len(shots), "max_shot_s": max_sc_shot})
        print(f"[{sid}] dur={total_dur:.2f}s shots={len(shots)} max_shot={max_sc_shot:.2f}s -> {html_path.name}")

    (BUILD_DIR / "manifest.json").write_text(
        json.dumps({
            "scenes_count": total_scenes,
            "total_shots": total_shots_all,
            "total_duration_s": round(total_dur_all, 2),
            "max_shot_s": max_shot_global,
            "scenes": manifest,
        }, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"[FULL-V5] scenes={total_scenes}, total_shots={total_shots_all}, max_shot={max_shot_global:.2f}s, total_dur={total_dur_all:.2f}s")


if __name__ == "__main__":
    main()
