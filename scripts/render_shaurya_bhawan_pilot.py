#!/usr/bin/env python3
"""Render an original eight-scene narrated Shaurya Bhawan pilot."""
import json, subprocess
from pathlib import Path

OUT=Path("output")
SCENES=OUT/"scenes"
OUT.mkdir(exist_ok=True)
SCENES.mkdir(exist_ok=True)
W,H,FPS=1280,720,24
SCENE_TEXT=[
 ("शौर्य भवन","भारतीय सेना की विरासत"),
 ("कर्तव्य की परंपरा","सेवा, साहस और समर्पण"),
 ("एक साझा उद्देश्य","देश की सुरक्षा सर्वोपरि"),
 ("नेतृत्व और अनुशासन","टीमवर्क से मजबूत व्यवस्था"),
 ("आधुनिक कार्यस्थल","योजना, समन्वय और तैयारी"),
 ("तकनीक और दक्षता","बदलती चुनौतियों के लिए तैयारी"),
 ("सेवा का संकल्प","हर जिम्मेदारी में प्रतिबद्धता"),
 ("शौर्य को नमन","जय हिन्द"),
]

def run(args):
    subprocess.run(args,check=True)

def svg(title,subtitle,index):
    # Original symbolic illustration; intentionally avoids unverified factual labels/details.
    sky=["#dbeafe","#e7f0df","#f7e6cb","#dce8ef"][index%4]
    stars="".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#e2b34c"/>' for x,y in [(120,150),(220,220),(1050,170),(1150,260),(930,100)])
    windows="".join(f'<rect x="{x}" y="{y}" width="42" height="34" rx="4" fill="#d7e8ef"/>' for x in [430,510,730,810] for y in [365,425,485])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
    <defs><linearGradient id="bg" x2="0" y2="1"><stop stop-color="{sky}"/><stop offset="1" stop-color="#fff8ec"/></linearGradient></defs>
    <rect width="1280" height="720" fill="url(#bg)"/>{stars}
    <circle cx="1080" cy="135" r="58" fill="#f4c66a" opacity=".85"/>
    <path d="M0 565 Q250 500 500 560 T1000 545 T1280 555 V720 H0Z" fill="#8aa77b"/>
    <path d="M0 620 Q350 565 700 625 T1280 600 V720 H0Z" fill="#b9a17b"/>
    <g transform="translate(0 0)">
      <rect x="355" y="315" width="570" height="260" rx="10" fill="#d6d9d5" stroke="#68747a" stroke-width="7"/>
      <rect x="390" y="275" width="500" height="48" rx="6" fill="#b9c2c3"/>
      <rect x="600" y="220" width="80" height="55" fill="#c4ccca"/>
      <path d="M640 160 V220" stroke="#53616a" stroke-width="5"/>
      <path d="M640 165 L700 180 L640 195Z" fill="#e7a63b"/>
      {windows}
      <rect x="600" y="475" width="80" height="100" fill="#7c6250"/>
      <path d="M340 580 H940" stroke="#52634f" stroke-width="12"/>
    </g>
    <rect x="42" y="36" width="1196" height="96" rx="22" fill="#fffdf7" opacity=".94"/>
    <text x="640" y="98" font-family="Noto Sans Devanagari" font-size="42" text-anchor="middle" fill="#243746">{title}</text>
    <rect x="150" y="630" width="980" height="55" rx="16" fill="#243746" opacity=".86"/>
    <text x="640" y="668" font-family="Noto Sans Devanagari" font-size="27" text-anchor="middle" fill="#fff">{subtitle}</text>
    </svg>'''

probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","json","output/narration-processed.wav"]))
duration=float(probe["format"]["duration"])
if duration < 15: raise SystemExit(f"Unexpected narration duration: {duration:.2f}s")
bounds=[duration*i/len(SCENE_TEXT) for i in range(len(SCENE_TEXT)+1)]
segments=[]
for i,(title,subtitle) in enumerate(SCENE_TEXT):
    svg_path=SCENES/f"scene-{i+1:02d}.svg"
    png_path=SCENES/f"scene-{i+1:02d}.png"
    svg_path.write_text(svg(title,subtitle,i),encoding="utf-8")
    run(["rsvg-convert","-w",str(W),"-h",str(H),"-o",str(png_path),str(svg_path)])
    frames=max(1,round((bounds[i+1]-bounds[i])*FPS))
    mp4=OUT/f"segment-{i+1:02d}.mp4"
    run(["ffmpeg","-hide_banner","-loglevel","error","-y","-loop","1","-framerate",str(FPS),"-i",str(png_path),
         "-vf",f"zoompan=z='min(zoom+0.00025,1.04)':d=1:s={W}x{H}:fps={FPS},format=yuv420p",
         "-frames:v",str(frames),"-an","-c:v","libx264","-preset","veryfast","-crf","20",str(mp4)])
    segments.append(mp4)
concat=OUT/"segments.txt"
concat.write_text("".join(f"file '{p.resolve()}'\n" for p in segments),encoding="utf-8")
run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i",str(concat),
     "-i","output/narration-processed.wav","-map","0:v:0","-map","1:a:0","-c:v","libx264","-preset","veryfast",
     "-crf","20","-pix_fmt","yuv420p","-r",str(FPS),"-fps_mode","cfr","-c:a","aac","-b:a","192k","-ar","48000",
     "-shortest","-movflags","+faststart","output/shaurya-bhawan-pilot.mp4"])
(OUT/"timeline.json").write_text(json.dumps({"title":"शौर्य भवन","source_audio":"GitHub Release Shaurya/shaurya.audio.mp3",
 "duration_seconds":round(duration,3),"resolution":"1280x720","fps":FPS,
 "scenes":[{"scene":i+1,"title":SCENE_TEXT[i][0],"subtitle":SCENE_TEXT[i][1],
 "start_seconds":round(bounds[i],3),"end_seconds":round(bounds[i+1],3),
 "visual":"Original vector illustration; symbolic, non-documentary architectural motif"} for i in range(8)]},
 ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
