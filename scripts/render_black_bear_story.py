#!/usr/bin/env python3
"""Build a full-length, narration-led 2D animated story from approved M4A audio."""
import json, math, subprocess
from pathlib import Path

OUT = Path("output")
ASSETS = OUT / "scenes"
ASSETS.mkdir(parents=True, exist_ok=True)
W, H = 1280, 720
FONT = "Noto Sans Devanagari"

SCENES = [
    ("घना जंगल और दो दोस्त", "forest", "दोस्ती की शुरुआत"),
    ("हाथी अंकल का नीम दातून", "neem", "हाथी अंकल दाँत साफ करते हैं"),
    ("भालू के मन में सवाल", "talk", "काला भालू सीखना चाहता है"),
    ("दाँतों की सफाई की सीख", "lesson", "नियमित सफाई अच्छी आदत है"),
    ("परिवार और पड़ोस में सीख", "family", "भालू सबको बताता है"),
    ("स्कूल में अच्छी बात", "school", "सीख सबके साथ बाँटो"),
    ("सुबह और रात की आदत", "home", "रोज़ की दिनचर्या"),
    ("कहानी की सीख", "ending", "सीखो और दूसरों को सिखाओ"),
]

def svg_scene(title, subtitle, kind, idx):
    # Original, lightweight vector artwork. Character silhouettes remain consistent across scenes.
    sky = ["#f7dca8", "#f5e6c8", "#dcefcf", "#f7e2b4"][idx % 4]
    trees = "".join(
        f'<g opacity=".92"><rect x="{x}" y="350" width="28" height="230" rx="12" fill="#80502e"/>'
        f'<circle cx="{x+14}" cy="330" r="{r}" fill="{c}"/></g>'
        for x, r, c in [(40,110,"#477d45"),(220,85,"#5c914c"),(1010,100,"#477d45"),(1170,125,"#5c914c")]
    )
    bear = '''
      <g transform="translate(350 430)">
       <ellipse cx="0" cy="65" rx="92" ry="112" fill="#211b1a"/>
       <circle cx="0" cy="-50" r="83" fill="#211b1a"/>
       <circle cx="-57" cy="-112" r="27" fill="#211b1a"/><circle cx="57" cy="-112" r="27" fill="#211b1a"/>
       <circle cx="-57" cy="-112" r="12" fill="#bd8067"/><circle cx="57" cy="-112" r="12" fill="#bd8067"/>
       <ellipse cx="0" cy="-25" rx="48" ry="35" fill="#e8d4b7"/>
       <ellipse cx="0" cy="-39" rx="15" ry="11" fill="#171313"/>
       <circle cx="-30" cy="-65" r="10" fill="white"/><circle cx="30" cy="-65" r="10" fill="white"/>
       <circle cx="-28" cy="-65" r="5" fill="#171313"/><circle cx="32" cy="-65" r="5" fill="#171313"/>
       <path d="M-18 -2 Q0 15 20 -2" fill="none" stroke="#6b3a2b" stroke-width="6" stroke-linecap="round"/>
       <ellipse cx="-54" cy="154" rx="38" ry="20" fill="#171313"/><ellipse cx="54" cy="154" rx="38" ry="20" fill="#171313"/>
      </g>'''
    elephant = '''
      <g transform="translate(790 420)">
       <ellipse cx="0" cy="40" rx="135" ry="150" fill="#92999c"/>
       <circle cx="0" cy="-95" r="105" fill="#aab0b2"/>
       <ellipse cx="-100" cy="-112" rx="57" ry="85" fill="#d18f83"/>
       <ellipse cx="100" cy="-112" rx="57" ry="85" fill="#d18f83"/>
       <path d="M-20 -30 C-80 25 -58 115 -5 100 C35 88 0 40 24 8" fill="none" stroke="#92999c" stroke-width="42" stroke-linecap="round"/>
       <ellipse cx="-38" cy="-115" rx="12" ry="15" fill="white"/><ellipse cx="38" cy="-115" rx="12" ry="15" fill="white"/>
       <circle cx="-35" cy="-115" r="6" fill="#272323"/><circle cx="40" cy="-115" r="6" fill="#272323"/>
       <path d="M-42 -45 Q0 -18 42 -45" fill="none" stroke="#5a4540" stroke-width="6" stroke-linecap="round"/>
       <path d="M-30 -5 L-12 -58 L8 -8 L26 -58 L45 -5" fill="#fff4df" stroke="#fff4df" stroke-width="8" stroke-linejoin="round"/>
       <path d="M-110 -4 Q0 55 110 -4 L100 28 Q0 90 -100 28Z" fill="#ed9a19"/>
       <rect x="-76" y="155" width="48" height="72" rx="20" fill="#858d90"/><rect x="35" y="155" width="48" height="72" rx="20" fill="#858d90"/>
      </g>'''
    props = ""
    if kind in ("neem","lesson"):
        props = '<path d="M250 260 Q350 180 440 265" fill="none" stroke="#8c5b2f" stroke-width="14" stroke-linecap="round"/><g fill="#4c944c"><ellipse cx="280" cy="235" rx="35" ry="12" transform="rotate(25 280 235)"/><ellipse cx="355" cy="210" rx="35" ry="12" transform="rotate(-20 355 210)"/><ellipse cx="410" cy="255" rx="35" ry="12" transform="rotate(25 410 255)"/></g>'
    if kind == "school":
        props = '<rect x="80" y="220" width="250" height="180" rx="12" fill="#e8b66e"/><path d="M55 225 L205 130 L355 225Z" fill="#a75a36"/><rect x="175" y="290" width="65" height="110" fill="#6b4732"/><rect x="105" y="260" width="48" height="42" fill="#d7eff1"/><rect x="255" y="260" width="48" height="42" fill="#d7eff1"/>'
    if kind == "home":
        props = '<rect x="80" y="260" width="270" height="170" rx="10" fill="#e9bd81"/><path d="M55 270 L215 160 L375 270Z" fill="#a95f3d"/><rect x="180" y="335" width="65" height="95" fill="#80502e"/>'
    if kind == "family":
        props = '<circle cx="170" cy="505" r="34" fill="#211b1a"/><circle cx="170" cy="470" r="27" fill="#211b1a"/><circle cx="170" cy="461" r="5" fill="white"/><circle cx="185" cy="461" r="5" fill="white"/>'
    if kind == "ending":
        props = '<path d="M570 160 Q640 95 710 160" fill="none" stroke="#ed9a19" stroke-width="18" stroke-linecap="round"/><circle cx="640" cy="130" r="42" fill="#f3bd50" opacity=".7"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
    <defs><linearGradient id="bg" x2="0" y2="1"><stop stop-color="{sky}"/><stop offset="1" stop-color="#fff1d4"/></linearGradient></defs>
    <rect width="1280" height="720" fill="url(#bg)"/><circle cx="1040" cy="115" r="62" fill="#ffd36d"/>
    {trees}<path d="M0 540 Q300 480 600 545 T1280 520 V720 H0Z" fill="#83a85a"/>
    <path d="M0 620 Q320 560 650 620 T1280 600 V720 H0Z" fill="#c5a16a"/>
    {props}{bear}{elephant}
    <rect x="42" y="35" width="1196" height="92" rx="22" fill="#fff8e9" opacity=".92"/>
    <text x="640" y="92" font-family="{FONT}" font-size="38" text-anchor="middle" fill="#593a26">{title}</text>
    <text x="640" y="675" font-family="{FONT}" font-size="28" text-anchor="middle" fill="#fff8e9" stroke="#4c3929" stroke-width="1">{subtitle}</text>
    </svg>'''

def run(cmd):
    subprocess.run(cmd, check=True)

probe = json.loads(subprocess.check_output([
    "ffprobe","-v","error","-show_entries","format=duration","-of","json","source.m4a"
]))
duration = float(probe["format"]["duration"])
if duration < 60:
    raise SystemExit(f"Unexpectedly short narration: {duration:.2f}s")
# Transcript time anchors, scaled only if the actual recording differs.
anchors = [0,35,116,224,280,346,457,493,598,653]
scale = duration / anchors[-1]
bounds = [a*scale for a in anchors]
bounds.append(duration)
segments = []
for i, (title, kind, subtitle) in enumerate(SCENES):
    start, end = bounds[i], bounds[i+1]
    segdur = end-start
    svg = ASSETS / f"scene-{i+1:02d}.svg"
    png = ASSETS / f"scene-{i+1:02d}.png"
    svg.write_text(svg_scene(title, subtitle, kind, i), encoding="utf-8")
    run(["rsvg-convert","-w",str(W),"-h",str(H),"-o",str(png),str(svg)])
    frames = max(1, round(segdur*24))
    mp4 = OUT / f"segment-{i+1:02d}.mp4"
    run(["ffmpeg","-hide_banner","-loglevel","error","-y","-loop","1","-i",str(png),
         "-vf",f"zoompan=z='min(zoom+0.00035,1.06)':d={frames}:s=1280x720:fps=24,format=yuv420p",
         "-frames:v",str(frames),"-an","-c:v","libx264","-preset","veryfast","-crf","20",str(mp4)])
    segments.append(mp4)
concat = OUT / "segments.txt"
concat.write_text("".join(f"file '{p.resolve()}'\n" for p in segments))
run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i",str(concat),
     "-i","source.m4a","-map","0:v:0","-map","1:a:0","-c:v","libx264","-preset","veryfast",
     "-crf","20","-pix_fmt","yuv420p","-r","24","-fps_mode","cfr","-c:a","aac","-b:a","192k",
     "-ar","48000","-shortest","-movflags","+faststart","output/kala-bhalu-haathi-uncle.mp4"])
(OUT/"timeline.json").write_text(json.dumps({
    "title":"काला भालू और हाथी अंकल","source_duration_seconds":round(duration,3),
    "resolution":"1280x720","fps":24,"scenes":[
      {"scene":i+1,"title":SCENES[i][0],"start_seconds":round(bounds[i],3),
       "end_seconds":round(bounds[i+1],3),"visual":"Original SVG vector scene with subtle camera motion"}
      for i in range(len(SCENES))
    ]},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
