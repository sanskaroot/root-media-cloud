#!/usr/bin/env python3
"""Build a narration-timed, original 2D motion-graphics composition for HyperFrames."""
import json, re, glob, html, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
AUDIO = ASSETS / "narration.wav"
if not AUDIO.exists():
    raise SystemExit("Missing assets/narration.wav")
probe = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_entries", "format=duration",
    "-of", "json", str(AUDIO)
], text=True))
DURATION = float(probe["format"]["duration"])
if DURATION < 20:
    raise SystemExit("Narration unexpectedly short; stop rather than create a mismatched film.")

def load_words():
    candidates = []
    for p in ROOT.rglob("*"):
        if not p.is_file() or "node_modules" in p.parts:
            continue
        if p.suffix.lower() in (".json", ".srt", ".vtt") and any(k in p.name.lower() for k in ("transcript", "narration", "whisper", "word")):
            candidates.append(p)
    for p in candidates:
        try:
            raw = p.read_text(encoding="utf-8", errors="replace")
            if p.suffix.lower() in (".srt", ".vtt"):
                found = []
                blocks = re.split(r"\n\s*\n", raw.strip())
                for block in blocks:
                    lines = [x.strip() for x in block.splitlines() if x.strip()]
                    ts = next((x for x in lines if "-->" in x), None)
                    if not ts:
                        continue
                    a, b = [x.strip().replace(",", ".") for x in ts.split("-->")]
                    def sec(t):
                        h, m, s = t.split(":")
                        return int(h)*3600 + int(m)*60 + float(s)
                    text = " ".join(x for x in lines if x != ts and not x.isdigit())
                    if text:
                        found.append({"text": text, "start": sec(a), "end": sec(b)})
                if found:
                    return found, str(p)
            data = json.loads(raw)
            if isinstance(data, dict):
                data = data.get("words") or data.get("segments") or data.get("transcription") or data.get("result") or []
            if isinstance(data, dict):
                data = data.get("words") or data.get("segments") or []
            if isinstance(data, list):
                found = []
                for item in data:
                    if not isinstance(item, dict):
                        continue
                    text = str(item.get("text") or item.get("word") or "").strip()
                    start = item.get("start", item.get("start_time"))
                    end = item.get("end", item.get("end_time"))
                    if text and start is not None and end is not None:
                        if isinstance(start, str):
                            start = float(start)
                        if isinstance(end, str):
                            end = float(end)
                        if end > start:
                            found.append({"text": text, "start": float(start), "end": float(end)})
                if found:
                    return found, str(p)
        except Exception:
            pass
    raise SystemExit("No usable word/phrase transcript found. Do not render without checking Hindi transcription.")

words, transcript_source = load_words()
words = [w for w in words if w["start"] < DURATION and w["end"] > w["start"] and not re.fullmatch(r"[♪�\s]+", w["text"])]
if not words:
    raise SystemExit("Transcript contains no usable speech words.")

def norm(s):
    return re.sub(r"[\W_]+", "", s.lower(), flags=re.UNICODE)

def find_time(keys, fallback):
    for w in words:
        t = norm(w["text"])
        if any(norm(k) in t for k in keys):
            return max(1.0, min(DURATION - 5.0, w["start"]))
    return fallback

# Narrative beats are placed from actual speech cues; proportional fallbacks keep a complete arc.
beats = [
    ("opening", 0.0, "एक नया अध्याय", "भारतीय सेना के नए मुख्यालय की कहानी"),
    ("map", find_time(["भारत", "देश", "इंडिया"], DURATION*0.10), "भारत से दिल्ली तक", "एक नए केंद्र की ओर यात्रा"),
    ("legacy", find_time(["साउथ", "ब्लॉक", "पुराना", "इतिहास"], DURATION*0.22), "पुरानी विरासत", "साउथ ब्लॉक से नए अध्याय तक"),
    ("location", find_time(["दिल्ली", "कैंट", "मानेकशॉ"], DURATION*0.34), "दिल्ली कैंट", "मानेकशॉ सेंटर के निकट"),
    ("reveal", find_time(["शौर्य", "भवन", "मुख्यालय"], DURATION*0.44), "शौर्य भवन", "एक आधुनिक मुख्यालय का परिचय"),
    ("scale", find_time(["40", "चालीस", "पांच", "5,500", "5500", "आठ", "8"], DURATION*0.57), "विस्तार और क्षमता", "40 एकड़ • 8 मंज़िल • लगभग 5,500 कर्मी"),
    ("design", find_time(["अशोक", "चक्र", "विंग", "पूर्व", "पश्चिम"], DURATION*0.68), "प्रेरित वास्तुकला", "पूर्व और पश्चिम विंग • केंद्रीय वृत्त"),
    ("green", find_time(["ऊर्जा", "हरित", "पानी", "वर्षा", "नवीकरण"], DURATION*0.78), "स्मार्ट और हरित", "ऊर्जा दक्षता • नवीकरणीय ऊर्जा • वर्षाजल"),
    ("integration", find_time(["निदेशालय", "एक साथ", "समन्वय", "कार्यालय"], DURATION*0.87), "एक छत के नीचे", "बेहतर एकीकरण और कार्यकुशलता"),
    ("outro", max(1.0, DURATION-7.0), "शौर्य को नमन", "जय हिन्द"),
]
# Sort semantic beats by speech time, keep opening/outro fixed, and de-duplicate crowded beats.
beats = sorted(beats, key=lambda x: x[1])
clean = []
for b in beats:
    if not clean or b[1] - clean[-1][1] >= 3.8:
        clean.append(b)
if clean[-1][0] != "outro":
    clean.append(("outro", max(clean[-1][1]+3.8, DURATION-7.0), "शौर्य को नमन", "जय हिन्द"))
if len(clean) > 10:
    clean = clean[:9] + [("outro", max(clean[-1][1], DURATION-7.0), "शौर्य को नमन", "जय हिन्द")]
# Keep all starts within narration and monotonically increasing.
for i in range(1, len(clean)):
    clean[i] = (clean[i][0], max(clean[i][1], clean[i-1][1]+3.0), clean[i][2], clean[i][3])
clean[-1] = ("outro", min(max(clean[-1][1], DURATION-8.0), DURATION-3.0), clean[-1][2], clean[-1][3])

# Caption groups: 3–5 spoken words, split on natural pauses and sentence punctuation.
captions = []
group = []
for w in words:
    if group and (len(group) >= 5 or w["start"] - group[-1]["end"] > 0.48 or re.search(r"[।!?]$", group[-1]["text"])):
        captions.append(group)
        group = []
    group.append(w)
if group:
    captions.append(group)
caption_items = []
for g in captions:
    text = " ".join(x["text"] for x in g).strip()
    if not text:
        continue
    caption_items.append({"text": text, "start": max(0, g[0]["start"]), "end": min(DURATION, g[-1]["end"])})

def esc(s):
    return html.escape(s, quote=True)

def scene_markup(kind, idx, title, subtitle, start, end):
    common = f'<div class="scene-kicker">SHAURYA BHAWAN  /  {idx:02d}</div><div class="scene-copy"><div class="scene-title">{esc(title)}</div><div class="scene-sub">{esc(subtitle)}</div></div>'
    if kind == "opening":
        visual = '<div class="hero-emblem"><div class="orbit orbit-a"></div><div class="orbit orbit-b"></div><div class="chakra">✺</div><div class="hero-line"></div></div><div class="hero-side">INDIAN ARMY<br/>A NEW CHAPTER</div>'
    elif kind == "map":
        visual = '<div class="map-wrap"><svg viewBox="0 0 900 650"><path class="india-shape" d="M330 52 L410 80 455 135 520 170 548 238 600 276 565 340 535 392 500 460 445 535 400 600 360 540 325 490 290 430 255 380 220 330 238 270 270 230 260 175 300 130Z"/><path class="map-route" d="M365 170 Q450 240 500 310 T600 390"/><circle class="map-pin" cx="600" cy="390" r="15"/><circle class="map-pulse" cx="600" cy="390" r="35"/></svg><div class="map-label label-origin">INDIA</div><div class="map-label label-destination">DELHI CANTT</div><div class="map-coord">28.59° N  /  77.12° E</div></div>'
    elif kind == "location":
        visual = '<div class="location-stage"><div class="location-grid"></div><div class="location-pin"><i></i></div><div class="location-ring"></div><div class="location-route"></div><div class="location-label">DELHI CANTONMENT</div><div class="location-meta">NEAR MANEKSHAW CENTRE</div></div>'
    elif kind == "legacy":
        visual = '<div class="legacy-split"><div class="legacy-card old"><span>1931 — 2026</span><b>SOUTH<br/>BLOCK</b><i>HISTORIC CENTRE</i></div><div class="timeline-rail"><div class="timeline-dot"></div><div class="timeline-line"></div><div class="timeline-dot end"></div></div><div class="legacy-card new"><span>01 DEC 2026</span><b>SHAURYA<br/>BHAWAN</b><i>NEW HEADQUARTERS</i></div></div>'
    elif kind in ("reveal","design","outro"):
        visual = '<div class="building-stage"><div class="building-glow"></div><svg class="building-svg" viewBox="0 0 1000 620"><g class="building-back"><path d="M170 260 L430 115 500 155 245 300Z"/><path d="M500 155 L755 285 825 245 570 115Z"/></g><g class="wing wing-west"><path d="M170 260 L430 390 430 520 170 390Z"/><path d="M170 260 L430 130 430 390 170 520Z"/></g><g class="wing wing-east"><path d="M570 130 L825 260 825 520 570 390Z"/><path d="M570 130 L825 260 570 390 315 260Z"/></g><g class="central-core"><ellipse cx="500" cy="310" rx="95" ry="155"/><ellipse class="core-ring" cx="500" cy="310" rx="70" ry="120"/><path d="M500 190 V430 M430 310 H570 M450 240 L550 380 M550 240 L450 380"/></g><g class="building-lines"><path d="M170 305 L430 435 570 435 825 305 M170 350 L430 480 570 480 825 350 M170 395 L430 525 570 525 825 395"/></g></svg><div class="wing-tag west-tag">WEST WING</div><div class="wing-tag east-tag">EAST WING</div><div class="wing-tag core-tag">CENTRAL CIRCULAR CORE</div></div>'
    elif kind == "scale":
        visual = '<div class="stat-grid"><div class="stat"><strong data-count="40">0</strong><span>ACRES</span><i>SPREAD ACROSS</i></div><div class="stat"><strong data-count="8">0</strong><span>STOREYS</span><i>VERTICAL CAMPUS</i></div><div class="stat"><strong data-count="5500">0</strong><span>PERSONNEL</span><i>APPROX. OFFICE CAPACITY</i></div></div>'
    elif kind == "green":
        visual = '<div class="green-grid"><div class="green-item"><div class="green-icon sun-icon">☼</div><b>ENERGY</b><span>EFFICIENCY</span></div><div class="green-item"><div class="green-icon water-icon">≈</div><b>RAINWATER</b><span>HARVESTING</span></div><div class="green-item"><div class="green-icon leaf-icon">✦</div><b>RENEWABLE</b><span>ENERGY SYSTEMS</span></div></div><div class="green-flow"></div>'
    else:
        visual = '<div class="network-hub"><div class="hub-center">ONE<br/>ROOF</div><div class="hub-node n1">PLANNING</div><div class="hub-node n2">DIRECTORATES</div><div class="hub-node n3">COORDINATION</div><div class="hub-node n4">EFFICIENCY</div><svg viewBox="0 0 900 500"><path class="network-line" d="M450 250 L150 100 M450 250 L750 100 M450 250 L150 400 M450 250 L750 400"/></svg></div>'
    return f'<section id="scene-{idx}" class="scene scene-{kind}" data-start="{start:.3f}" data-duration="{max(0.2,end-start):.3f}" data-track-index="0"><div class="scene-grid"></div><div class="scene-glow"></div>{common}<div class="scene-visual">{visual}</div><div class="scene-footer"><span>INDIAN ARMY</span><span>JAISE VIJAY</span></div></section>'

scenes = []
for i, b in enumerate(clean, 1):
    kind, start, title, subtitle = b
    scene_end = clean[i][1] if i < len(clean) else DURATION
    scenes.append(scene_markup(kind, i, title, subtitle, b[1], scene_end))

captions_html = "\n".join(
    f'<div class="spoken-caption" id="cap-{i}" data-start="{c["start"]:.3f}" data-duration="{max(0.2,c["end"]-c["start"]):.3f}" data-track-index="1">{esc(c["text"])}</div>'
    for i, c in enumerate(caption_items)
)

# Storyboard JSON contains the actual cue anchors and transcript provenance.
storyboard = {
    "title": "Shaurya Bhawan — Hindi 2D Motion Documentary",
    "duration_seconds": round(DURATION, 3),
    "fps": 30,
    "resolution": "1920x1080",
    "transcript_source": transcript_source,
    "scene_beats": [{"kind": b[0], "start": round(b[1],3), "title": b[2], "subtitle": b[3]} for b in clean],
    "caption_groups": len(caption_items),
    "source_audio": "assets/narration.wav",
    "visual_note": "Original conceptual 2D vector/isometric artwork; not an exact architectural plan or security depiction."
}

# Director's shot treatment: explicit visual hierarchy, camera language and timed micro-beats.
DIRECTION = {
    "opening": ("Establish the film's thesis with a restrained monumental emblem.", "Slow axial push-in; orbit lines resolve into a central insignia.", "Deep field / orbit geometry / hero title / quiet metadata.", "Gold-line iris into the India map."),
    "map": ("Move from national scale to the Delhi destination.", "High-altitude cartographic push; route draws to a precise pin.", "India silhouette / route / destination pin / coordinate labels.", "Route line becomes the legacy timeline."),
    "legacy": ("Connect the historic South Block era to the new chapter.", "Lateral tracking move across a single illuminated timeline.", "Historic block / timeline rail / new headquarters marker.", "Timeline rail extends into the Delhi locator grid."),
    "location": ("Ground the story geographically without implying sensitive detail.", "Measured top-down push with a single locator pulse.", "Abstract cantonment grid / one locator / place label.", "Locator ring expands into the building's central circle."),
    "reveal": ("Introduce the conceptual headquarters as the film's hero object.", "Three-plane parallax; wings separate, then the core locks into place.", "Back plane / east-west wings / central circular motif / title.", "Architectural line sweep into the scale sequence."),
    "scale": ("Make the three verified scale facts memorable and legible.", "One deliberate counter reveal per metric; no simultaneous clutter.", "40 acres / 8 storeys / approx. 5,500 personnel; one metric hierarchy.", "Numerals resolve into architectural grid lines."),
    "design": ("Explain the East-West wing and Ashoka-Chakra-inspired central form.", "Orbit around the central form; fine linework traces the geometry.", "Conceptual wings / circular core / restrained labels.", "Circular geometry becomes the green-systems cycle."),
    "green": ("Translate official green-building features into simple visual metaphors.", "Three sequential reveals with a connecting energy/water flow.", "Energy efficiency / rainwater harvesting / renewable systems.", "Flow line branches into the directorate network."),
    "integration": ("Show multiple directorates working under one roof.", "Hub-first reveal; connections draw outward in a controlled sequence.", "Central hub / four functional nodes / connecting lines.", "Network contracts to a single central point."),
    "outro": ("Close with dignity, gratitude and a memorable final title.", "Slow push to a stable final composition; hold for the final spoken line.", "Conceptual building silhouette / title / Jai Hind / negative space.", "No further transition; clean end hold.")
}
shot_plan = []
for i, beat in enumerate(clean):
    kind, start, title, subtitle = beat
    end = clean[i + 1][1] if i + 1 < len(clean) else DURATION
    purpose, camera, layers, handoff = DIRECTION.get(kind, ("Advance the narration.", "Controlled push.", "Single hero visual and title.", "Gold-line wipe."))
    shot_plan.append({
        "shot": i + 1, "kind": kind, "in_seconds": round(start, 3), "out_seconds": round(end, 3),
        "duration_seconds": round(end - start, 3), "purpose": purpose, "camera_direction": camera,
        "layer_order_back_to_front": layers, "headline": title, "supporting_copy": subtitle,
        "caption_safe_zone": {"left": 180, "right": 180, "bottom": 112, "max_height": 142},
        "transition_out": handoff,
        "micro_beats": [
            {"at": round(start, 3), "action": "Establish composition and scene title."},
            {"at": round(min(start + 0.8, end), 3), "action": "Reveal primary visual subject."},
            {"at": round(min(start + 2.0, end), 3), "action": "Resolve secondary detail / motion accent."},
            {"at": round(max(start, end - 0.5), 3), "action": "Settle composition for next narration beat."}
        ]
    })
storyboard["director_shot_plan"] = shot_plan
storyboard["visual_acceptance"] = {"scene_local_lifetimes": True, "captions_in_dedicated_safe_band": True, "unintended_text_collisions_allowed": False, "conceptual_architecture_only": True}
(ROOT / "storyboard.json").write_text(json.dumps(storyboard, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

scene_js = []
for i, b in enumerate(clean, 1):
    start = b[1]
    scene_js.append(f'''
      // Scene {i}: {b[0]} — staggered entrances and a purposeful camera move.
      tl.set("#scene-{i}", {{ autoAlpha: 1, zIndex: 10 }}, {start:.3f});
      if ({i} > 1) tl.fromTo("#scene-{i}", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.58, ease: "power3.inOut" }}, {start:.3f});
      tl.from("#scene-{i} .scene-kicker", {{ x: -55, opacity: 0, duration: 0.45, ease: "expo.out" }}, {start+0.18:.3f});
      tl.from("#scene-{i} .scene-title", {{ y: 74, opacity: 0, scale: 0.94, duration: 0.72, ease: "back.out(1.35)" }}, {start+0.28:.3f});
      tl.from("#scene-{i} .scene-sub", {{ x: 46, opacity: 0, duration: 0.56, ease: "power2.out" }}, {start+0.56:.3f});
      tl.from("#scene-{i} .scene-footer", {{ y: 22, opacity: 0, duration: 0.42, ease: "sine.out" }}, {start+0.42:.3f});
    ''')
    if b[0] == "map":
        scene_js.append(f'''
      tl.from("#scene-{i} .india-shape", {{ scale: 0.82, transformOrigin: "50% 50%", opacity: 0, duration: 0.9, ease: "power3.out" }}, {start+0.25:.3f});
      tl.fromTo("#scene-{i} .map-route", {{ strokeDashoffset: 900 }}, {{ strokeDashoffset: 0, duration: 1.35, ease: "power2.inOut" }}, {start+0.75:.3f});
      tl.from("#scene-{i} .map-pin", {{ scale: 0, transformOrigin: "50% 50%", duration: 0.42, ease: "back.out(2)" }}, {start+1.8:.3f});
      tl.from("#scene-{i} .map-label", {{ y: 24, opacity: 0, stagger: 0.18, duration: 0.45, ease: "power3.out" }}, {start+1.1:.3f});
      tl.to("#scene-{i} .map-wrap", {{ x: -34, scale: 1.04, duration: 4.0, ease: "sine.inOut" }}, {start+1.0:.3f});
        ''')
    elif b[0] == "legacy":
        scene_js.append(f'''
      tl.from("#scene-{i} .legacy-card.old", {{ x: -110, rotateY: -8, opacity: 0, duration: 0.75, ease: "power3.out" }}, {start+0.55:.3f});
      tl.from("#scene-{i} .legacy-card.new", {{ x: 110, rotateY: 8, opacity: 0, duration: 0.75, ease: "expo.out" }}, {start+0.78:.3f});
      tl.fromTo("#scene-{i} .timeline-line", {{ scaleX: 0, transformOrigin: "left center" }}, {{ scaleX: 1, duration: 1.0, ease: "power2.inOut" }}, {start+1.05:.3f});
        ''')
    elif b[0] in ("reveal","design","outro"):
        scene_js.append(f'''
      tl.from("#scene-{i} .building-glow", {{ scale: 0.2, opacity: 0, duration: 1.0, ease: "power2.out" }}, {start+0.45:.3f});
      tl.from("#scene-{i} .wing-west", {{ x: -140, y: 55, opacity: 0, duration: 0.9, ease: "power3.out" }}, {start+0.72:.3f});
      tl.from("#scene-{i} .wing-east", {{ x: 140, y: 55, opacity: 0, duration: 0.9, ease: "expo.out" }}, {start+0.88:.3f});
      tl.from("#scene-{i} .central-core", {{ scale: 0.2, rotation: -90, transformOrigin: "50% 50%", opacity: 0, duration: 0.85, ease: "back.out(1.5)" }}, {start+1.25:.3f});
      tl.from("#scene-{i} .building-lines path", {{ scaleX: 0, transformOrigin: "left center", stagger: 0.13, duration: 0.4, ease: "power2.out" }}, {start+1.55:.3f});
      tl.from("#scene-{i} .wing-tag", {{ y: 30, opacity: 0, stagger: 0.16, duration: 0.5, ease: "power2.out" }}, {start+2.0:.3f});
      tl.to("#scene-{i} .core-ring", {{ rotation: 360, transformOrigin: "50% 50%", duration: {min(8.0,max(0.5,DURATION-start-2.2)):.3f}, ease: "none" }}, {min(start+2.0,DURATION-0.5):.3f});
        ''')
    elif b[0] == "scale":
        scene_js.append(f'''
      tl.from("#scene-{i} .stat", {{ y: 85, opacity: 0, scale: 0.9, stagger: 0.2, duration: 0.7, ease: "back.out(1.45)" }}, {start+0.65:.3f});
      document.querySelectorAll("#scene-{i} [data-count]").forEach(function(el) {{
        var target = Number(el.getAttribute("data-count"));
        var counter = {{ value: 0 }};
        tl.to(counter, {{ value: target, duration: 1.65, ease: "power2.out", onUpdate: function() {{ el.textContent = Math.round(counter.value).toLocaleString("en-IN"); }} }}, {start+1.1:.3f});
      }});
        ''')
    elif b[0] == "green":
        scene_js.append(f'''
      tl.from("#scene-{i} .green-item", {{ y: 90, opacity: 0, rotate: -4, stagger: 0.22, duration: 0.72, ease: "back.out(1.35)" }}, {start+0.65:.3f});
      tl.fromTo("#scene-{i} .green-flow", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 1.4, ease: "power2.inOut" }}, {start+1.0:.3f});
      tl.to("#scene-{i} .green-icon", {{ y: -12, rotation: 8, stagger: 0.2, yoyo: true, repeat: 2, duration: 0.65, ease: "sine.inOut" }}, {start+2.0:.3f});
        ''')
    elif b[0] == "integration":
        scene_js.append(f'''
      tl.from("#scene-{i} .hub-center", {{ scale: 0, opacity: 0, duration: 0.6, ease: "back.out(1.8)" }}, {start+0.75:.3f});
      tl.from("#scene-{i} .hub-node", {{ scale: 0.5, opacity: 0, stagger: 0.16, duration: 0.48, ease: "back.out(1.6)" }}, {start+1.2:.3f});
      tl.fromTo("#scene-{i} .network-line", {{ strokeDashoffset: 650 }}, {{ strokeDashoffset: 0, duration: 1.1, ease: "power2.inOut" }}, {start+0.95:.3f});
        ''')

# End each scene at its narration-derived boundary so stale scenes cannot cover later typography.
for i in range(len(clean) - 1):
    boundary = clean[i + 1][1]
    scene_js.append(f'tl.set("#scene-{i+1}", {{ autoAlpha: 0 }}, {boundary:.3f});')

# Keep a distinct, finite ambient motion alive through each scene's breathing phase.
for i, b in enumerate(clean, 1):
    start = b[1]
    end = clean[i][1] if i < len(clean) else DURATION
    span = max(3.0, end - start)
    dur = max(0.7, (span - 2.2) / 2.0)
    kind = b[0]
    target = {
        "opening": f'"#scene-{i} .orbit-a", {{ rotation: 360, duration: {dur:.3f}, repeat: 1, yoyo: true, ease: "sine.inOut", transformOrigin: "50% 50%" }}',
        "map": f'"#scene-{i} .map-pin", {{ y: -16, duration: {dur:.3f}, repeat: 1, yoyo: true, ease: "sine.inOut" }}',
        "legacy": f'"#scene-{i} .legacy-split", {{ y: -18, duration: {dur:.3f}, repeat: 1, yoyo: true, ease: "sine.inOut" }}',
        "location": f'"#scene-{i} .location-stage", {{ x: -22, duration: {dur:.3f}, repeat: 1, yoyo: true, ease: "sine.inOut" }}',
        "reveal": f'"#scene-{i} .building-stage", {{ y: -16, duration: {dur:.3f}, repeat: 1, yoyo: true, ease: "sine.inOut" }}',
        "scale": f'"#scene-{i} .stat-grid", {{ x: -18, duration: {dur:.3f}, repeat: 1, yoyo: true, ease: "sine.inOut" }}',
        "design": f'"#scene-{i} .building-stage", {{ x: -18, duration: {dur:.3f}, repeat: 1, yoyo: true, ease: "sine.inOut" }}',
        "green": f'"#scene-{i} .green-grid", {{ y: -14, duration: {dur:.3f}, repeat: 1, yoyo: true, ease: "sine.inOut" }}',
        "integration": f'"#scene-{i} .network-hub", {{ y: -16, duration: {dur:.3f}, repeat: 1, yoyo: true, ease: "sine.inOut" }}',
        "outro": f'"#scene-{i} .building-stage", {{ scale: 1.035, duration: {dur:.3f}, repeat: 1, yoyo: true, ease: "sine.inOut" }}'
    }.get(kind)
    if target:
        scene_js.append(f"      tl.to({target}, {min(start+2.0, DURATION-dur):.3f});")

caption_js = []
for i, c in enumerate(caption_items):
    st = max(0.0, c["start"])
    en = max(st+0.2, c["end"])
    caption_js.append(f'''
      tl.fromTo("#cap-{i}", {{ opacity: 0, y: 28, scale: 0.97 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.18, ease: "back.out(1.45)" }}, {st:.3f});
      tl.to("#cap-{i}", {{ opacity: 0, y: -12, duration: 0.12, ease: "power2.in" }}, {max(st,en-0.12):.3f});
      tl.set("#cap-{i}", {{ opacity: 0, visibility: "hidden" }}, {en:.3f});
    ''')

html_doc = """<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=1920,height=1080,initial-scale=1"/>
<title>Shaurya Bhawan — 2D Motion Documentary</title>
<script src="./node_modules/gsap/dist/gsap.min.js"></script>
<style>
*{box-sizing:border-box} html,body{margin:0;width:1920px;height:1080px;overflow:hidden;background:#101C2B;color:#F3EBDD}
@font-face{font-family:"Noto Serif Devanagari";src:url("capture/assets/fonts/noto-serif-devanagari.ttf") format("truetype");font-weight:400 700;font-display:swap}
@font-face{font-family:"Noto Sans Devanagari";src:url("capture/assets/fonts/noto-sans-devanagari.ttf") format("truetype");font-weight:400 800;font-display:swap}
body{font-family:"Noto Serif Devanagari","Noto Sans Devanagari",serif}
#root{position:relative;width:1920px;height:1080px;overflow:hidden;background:#101C2B}
.scene{position:absolute;inset:0;width:1920px;height:1080px;overflow:hidden;background:#101C2B;color:#F3EBDD;opacity:0;visibility:hidden;isolation:isolate}
.scene-grid{position:absolute;inset:0;opacity:.16;background-image:linear-gradient(rgba(143,168,184,.18) 1px,transparent 1px),linear-gradient(90deg,rgba(143,168,184,.18) 1px,transparent 1px);background-size:72px 72px;mask-image:linear-gradient(90deg,black,transparent 95%)}
.scene-glow{position:absolute;width:980px;height:980px;right:-240px;top:-340px;border-radius:50%;background:radial-gradient(circle,rgba(201,164,92,.16),rgba(201,164,92,0) 68%)}
.scene-kicker{position:absolute;left:118px;top:94px;font:700 22px "IBM Plex Mono",monospace;letter-spacing:.22em;color:#C9A45C}
.scene-copy{position:absolute;left:118px;top:205px;width:790px;z-index:5}
.scene-title{font-size:94px;font-weight:900;line-height:1.18;letter-spacing:-.035em;color:#F3EBDD;text-shadow:0 14px 42px rgba(0,0,0,.24)}
.scene-sub{margin-top:26px;font-size:36px;line-height:1.5;color:#B8C7CE;max-width:760px}
.scene-visual{position:absolute;right:90px;top:145px;width:900px;height:620px;display:flex;align-items:center;justify-content:center}
.scene-footer{position:absolute;left:118px;right:118px;bottom:62px;display:flex;justify-content:space-between;border-top:1px solid rgba(201,164,92,.5);padding-top:18px;font:600 18px "IBM Plex Mono",monospace;letter-spacing:.2em;color:#8FA8B8}
.spoken-caption{position:absolute;z-index:1000;left:180px;right:180px;bottom:112px;max-height:142px;overflow:hidden;white-space:normal;overflow-wrap:anywhere;text-align:center;font-size:40px;font-weight:800;line-height:1.32;color:#FFF8E9;text-shadow:0 3px 18px #000;background:linear-gradient(180deg,rgba(16,28,43,.76),rgba(16,28,43,.98));border:1px solid rgba(201,164,92,.62);border-radius:14px;padding:14px 30px;opacity:0;visibility:hidden}
.scene-opening .scene-copy{top:300px;width:820px}.scene-opening .scene-title{font-size:112px}.scene-opening .scene-visual{right:70px;top:180px}
.hero-emblem{position:relative;width:560px;height:560px;display:grid;place-items:center}
.orbit{position:absolute;border:2px solid rgba(201,164,92,.55);border-radius:50%;inset:20px}
.orbit-b{inset:85px;border-style:dashed;transform:rotate(25deg)}
.chakra{font-size:250px;color:#C9A45C;text-shadow:0 0 70px rgba(201,164,92,.45)}
.hero-line{position:absolute;width:700px;height:2px;background:linear-gradient(90deg,transparent,#C9A45C,transparent);bottom:25px}
.hero-side{position:absolute;right:40px;bottom:30px;font:600 18px "IBM Plex Mono",monospace;line-height:2.1;letter-spacing:.2em;color:#8FA8B8}
.location-stage{position:relative;width:850px;height:620px;border:1px solid rgba(143,168,184,.3);background:radial-gradient(circle at 52% 48%,rgba(201,164,92,.15),rgba(16,28,43,0) 60%);overflow:hidden}.location-grid{position:absolute;inset:0;background-image:linear-gradient(30deg,transparent 48%,rgba(143,168,184,.25) 49%,transparent 50%),linear-gradient(120deg,transparent 48%,rgba(143,168,184,.2) 49%,transparent 50%);background-size:110px 110px}.location-pin{position:absolute;left:52%;top:43%;width:42px;height:42px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#B84A3A;border:4px solid #F3EBDD;box-shadow:0 0 45px rgba(184,74,58,.55)}.location-pin i{display:block;width:12px;height:12px;border-radius:50%;background:#F3EBDD;margin:11px}.location-ring{position:absolute;left:calc(52% - 100px);top:calc(43% - 100px);width:200px;height:200px;border:3px solid #C9A45C;border-radius:50%;opacity:.65}.location-route{position:absolute;left:14%;top:65%;width:74%;height:3px;background:linear-gradient(90deg,transparent,#C9A45C,transparent);transform:rotate(-18deg)}.location-label{position:absolute;left:50%;top:63%;transform:translateX(-50%);font:800 30px "IBM Plex Mono",monospace;color:#F3C96A;letter-spacing:.12em}.location-meta{position:absolute;left:50%;top:73%;transform:translateX(-50%);font:18px "IBM Plex Mono",monospace;color:#8FA8B8;letter-spacing:.1em}.map-wrap{width:860px;height:640px;position:relative}.map-wrap svg{width:100%;height:100%;overflow:visible}
.india-shape{fill:#203449;stroke:#C9A45C;stroke-width:4;filter:drop-shadow(0 20px 35px rgba(0,0,0,.4))}
.map-route{fill:none;stroke:#F3C96A;stroke-width:7;stroke-linecap:round;stroke-dasharray:900;stroke-dashoffset:900}
.map-pin{fill:#B84A3A;stroke:#F3EBDD;stroke-width:5}.map-pulse{fill:none;stroke:#C9A45C;stroke-width:4;opacity:.65}
.map-label{position:absolute;font:700 22px "IBM Plex Mono",monospace;letter-spacing:.12em;color:#F3EBDD}.label-origin{left:210px;top:140px}.label-destination{right:20px;bottom:125px;color:#F3C96A}.map-coord{position:absolute;right:0;top:40px;color:#8FA8B8;font:18px "IBM Plex Mono",monospace}
.legacy-split{width:900px;display:flex;align-items:center;justify-content:space-between;gap:30px}
.legacy-card{width:330px;height:400px;border:1px solid rgba(201,164,92,.6);background:linear-gradient(145deg,#203449,#14213D);padding:42px;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 24px 70px rgba(0,0,0,.35)}
.legacy-card.old{border-color:#8FA8B8;background:linear-gradient(145deg,#334452,#1B263B)}
.legacy-card span{font:700 18px "IBM Plex Mono",monospace;color:#C9A45C}.legacy-card b{font-size:56px;line-height:1.1}.legacy-card i{font:16px "IBM Plex Mono",monospace;color:#8FA8B8;font-style:normal}
.timeline-rail{height:4px;width:120px;background:#C9A45C;position:relative}.timeline-dot{position:absolute;left:0;top:-8px;width:20px;height:20px;border-radius:50%;background:#F3C96A}.timeline-dot.end{left:auto;right:0}
.building-stage{position:relative;width:1000px;height:650px;display:grid;place-items:center}
.building-glow{position:absolute;width:650px;height:460px;border-radius:50%;background:radial-gradient(ellipse,rgba(201,164,92,.22),rgba(201,164,92,0) 70%)}
.building-svg{width:100%;height:100%;overflow:visible;filter:drop-shadow(0 30px 45px rgba(0,0,0,.35))}
.building-back path{fill:#415A77;stroke:#C9A45C;stroke-width:4}
.wing path{fill:#203449;stroke:#C9A45C;stroke-width:5}.wing-east path{fill:#2A4055}
.central-core ellipse{fill:#101C2B;stroke:#C9A45C;stroke-width:8}.central-core .core-ring{fill:none;stroke:#F3C96A;stroke-width:5;stroke-dasharray:16 12}
.central-core path{stroke:#C9A45C;stroke-width:5;fill:none}.building-lines path{stroke:#8FA8B8;stroke-width:5;fill:none;opacity:.8}
.wing-tag{position:absolute;font:700 18px "IBM Plex Mono",monospace;color:#F3C96A;letter-spacing:.14em}.west-tag{left:20px;top:300px}.east-tag{right:5px;top:300px}.core-tag{left:365px;bottom:35px}
.stat-grid{width:900px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.stat{height:350px;padding:35px 28px;border-top:4px solid #C9A45C;background:linear-gradient(150deg,rgba(32,52,73,.94),rgba(16,28,43,.78));display:flex;flex-direction:column;justify-content:center;box-shadow:0 20px 60px rgba(0,0,0,.24)}
.stat strong{font:900 92px "IBM Plex Mono",monospace;color:#F3C96A;letter-spacing:-.06em}.stat span{font:700 23px "IBM Plex Mono",monospace;letter-spacing:.12em;color:#F3EBDD;margin-top:12px}.stat i{font:16px "IBM Plex Mono",monospace;color:#8FA8B8;font-style:normal;margin-top:22px}
.green-grid{width:880px;display:grid;grid-template-columns:repeat(3,1fr);gap:25px}
.green-item{height:330px;border:1px solid rgba(143,168,184,.5);background:rgba(32,52,73,.86);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px}
.green-icon{font-size:100px;color:#F3C96A}.green-item b{font:700 24px "IBM Plex Mono",monospace;letter-spacing:.1em}.green-item span{font:18px "IBM Plex Mono",monospace;color:#8FA8B8}
.green-flow{position:absolute;left:70px;right:70px;bottom:80px;height:4px;background:linear-gradient(90deg,#8FA8B8,#C9A45C,#708D81);transform-origin:left}
.network-hub{position:relative;width:900px;height:560px}.network-hub svg{position:absolute;inset:0;width:100%;height:100%}.network-line{stroke:#C9A45C;stroke-width:5;fill:none;stroke-dasharray:650;stroke-dashoffset:650}
.hub-center{position:absolute;left:365px;top:185px;width:170px;height:170px;border-radius:50%;display:grid;place-items:center;text-align:center;background:#C9A45C;color:#101C2B;font:900 26px "IBM Plex Mono",monospace;z-index:2;box-shadow:0 0 65px rgba(201,164,92,.28)}
.hub-node{position:absolute;width:210px;padding:22px 10px;text-align:center;border:1px solid #8FA8B8;background:#203449;color:#F3EBDD;font:700 18px "IBM Plex Mono",monospace;z-index:2}
.n1{left:20px;top:45px}.n2{right:20px;top:45px}.n3{left:20px;bottom:35px}.n4{right:20px;bottom:35px}
.scene-outro .scene-copy{top:390px}.scene-outro .scene-title{font-size:116px}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-width="1920" data-height="1080" data-start="0" data-duration="@@DURATION@@">
@@SCENES@@
<div class="caption-layer">@@CAPTIONS@@</div>
<audio id="narration" data-start="0" data-duration="@@DURATION@@" data-track-index="1" src="assets/narration.wav"></audio>
</div>
<script>
window.__timelines = window.__timelines || {};
var tl = gsap.timeline({ paused: true });
@@TIMELINE@@
window.__timelines["main"] = tl;
</script>
</body>
</html>
"""
html_doc = html_doc.replace("@@DURATION@@", f"{DURATION:.3f}")
html_doc = html_doc.replace("@@SCENES@@", "\n".join(scenes))
html_doc = html_doc.replace("@@CAPTIONS@@", captions_html)
html_doc = html_doc.replace("@@TIMELINE@@", "\n".join(scene_js + caption_js))
(ROOT / "index.html").write_text(html_doc, encoding="utf-8")
print(json.dumps({"duration_seconds": round(DURATION,3), "scenes": len(clean), "caption_groups": len(caption_items), "transcript_source": transcript_source, "composition": "index.html"}, ensure_ascii=False, indent=2))
