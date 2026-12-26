#!/usr/bin/env python3
"""Builds audio-synced Chapter 3 v2 HyperFrames HTML scenes from scenes.json."""
import argparse
import asyncio
import html
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BUILD_DIR = ROOT / "build"
AUDIO_DIR = ROOT / "audio"


def strip_html(text: str) -> str:
    return re.sub(r"<[^>]+>", "", html.unescape(text))


def get_audio_duration(mp3_path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(mp3_path),
        ],
        text=True,
    ).strip()
    return float(out)


async def generate_tts_mp3(text: str, voice: str, out_path: Path) -> None:
    import edge_tts
    communicate = edge_tts.Communicate(text, voice, rate="-4%")
    await communicate.save(str(out_path))


def compute_cue_timings(cues: list[str], total_dur: float, start_offset: float = 0.25, tail_pad: float = 0.45):
    speak_dur = max(1.0, total_dur - start_offset - tail_pad)
    weights = [max(4, len(strip_html(c).split())) for c in cues]
    total_w = sum(weights)
    timings = []
    cur = start_offset
    for c, w in zip(cues, weights):
        dur = speak_dur * (w / total_w)
        timings.append({"text": strip_html(c), "start": round(cur, 3), "end": round(cur + dur, 3)})
        cur += dur
    return timings


def render_layout_html(scene: dict) -> str:
    layout = scene["layout"]
    if layout == "cards-5":
        cards = []
        for idx, it in enumerate(scene["items"]):
            cards.append(
                f"""<div class="glass-card accent-{it['accent']} beat" id="item-{idx}" style="padding:18px 14px;text-align:center;">
                  <span class="tag tag-{it['accent'] if it['accent'] in ('amber','sky','indigo','rose') else ''}">{it['tag']}</span>
                  <div class="card-title" style="margin-top:12px;font-size:21px;">{it['title']}</div>
                  <div class="card-body" style="font-size:15.5px;margin-top:8px;">{it['body']}</div>
                </div>"""
            )
        return f"""<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:13px;margin-top:26px;">{''.join(cards)}</div>"""

    if layout == "grid-2":
        cards = []
        for idx, it in enumerate(scene["items"]):
            meta = f"<div class='card-meta'>{it['meta']}</div>" if it.get("meta") else ""
            cards.append(
                f"""<div class="glass-card accent-{it['accent']} beat" id="item-{idx}" style="padding:20px 22px;">
                  <span class="tag tag-{it['accent'] if it['accent'] in ('amber','sky','indigo','rose') else ''}">{it['tag']}</span>
                  <div class="card-title" style="margin-top:10px;">{it['title']}</div>
                  {meta}
                  <div class="card-body">{it['body']}</div>
                </div>"""
            )
        return f"""<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:18px;">{''.join(cards)}</div>"""

    if layout == "grid-3":
        cards = []
        for idx, it in enumerate(scene["items"]):
            meta = f"<div class='card-meta' style='font-size:14px;'>{it['meta']}</div>" if it.get("meta") else ""
            cards.append(
                f"""<div class="glass-card accent-{it['accent']} beat" id="item-{idx}" style="padding:14px 16px;">
                  <span class="tag tag-{it['accent'] if it['accent'] in ('amber','sky','indigo','rose') else ''}" style="font-size:12px;">{it['tag']}</span>
                  <div class="card-title" style="margin-top:8px;font-size:19px;">{it['title']}</div>
                  {meta}
                  <div class="card-body" style="font-size:14.5px;margin-top:4px;">{it['body']}</div>
                </div>"""
            )
        return f"""<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:13px;margin-top:16px;">{''.join(cards)}</div>"""

    if layout == "grid-5-list":
        cards = []
        for idx, it in enumerate(scene["items"]):
            cards.append(
                f"""<div class="glass-card left-{it['accent']} beat" id="item-{idx}" style="padding:12px 18px;display:flex;align-items:center;gap:14px;">
                  <span class="tag tag-{it['accent'] if it['accent'] in ('amber','sky','indigo','rose') else ''}" style="flex-shrink:0;">{it['tag']}</span>
                  <div>
                    <div class="card-title" style="font-size:20px;">{it['title']}</div>
                    <div class="card-body" style="font-size:15.5px;margin-top:2px;">{it['body']}</div>
                  </div>
                </div>"""
            )
        return f"""<div style="display:flex;flex-direction:column;gap:10px;margin-top:14px;">{''.join(cards)}</div>"""

    if layout == "quiz-3":
        cards = []
        for idx, it in enumerate(scene["items"]):
            cards.append(
                f"""<div class="glass-card left-{it['accent']} beat" id="item-{idx}" style="padding:16px 20px;">
                  <span class="tag tag-{it['accent'] if it['accent'] in ('amber','sky','indigo','rose') else ''}">{it['tag']}</span>
                  <div class="card-title" style="font-size:20.5px;margin-top:8px;">{it['title']}</div>
                  <div class="card-body" style="font-size:16px;margin-top:5px;">{it['body']}</div>
                </div>"""
            )
        return f"""<div style="display:flex;flex-direction:column;gap:13px;margin-top:16px;">{''.join(cards)}</div>"""

    if layout == "compare-table":
        rows_html = [
            """<div style="display:grid;grid-template-columns:165px 1fr 1fr;gap:12px;padding:8px 12px;border-bottom:2px solid rgba(5,150,105,0.28);font-size:14px;font-weight:900;letter-spacing:1.2px;text-transform:uppercase;">
              <div style="color:#475569;">ASPECT</div>
              <div class="hl-emerald">ORGANISED SECTOR</div>
              <div class="hl-rose">UNORGANISED SECTOR</div>
            </div>"""
        ]
        for idx, (asp, org, unorg) in enumerate(scene["rows"]):
            bg = "rgba(16,185,129,0.06)" if idx % 2 == 0 else "transparent"
            rows_html.append(
                f"""<div class="beat" id="item-{idx}" style="display:grid;grid-template-columns:165px 1fr 1fr;gap:12px;padding:7px 12px;background:{bg};border-radius:10px;align-items:center;">
                  <div style="font-size:14.5px;font-weight:900;color:#0f2922;">{asp}</div>
                  <div style="font-size:14.5px;font-weight:700;color:#065f46;line-height:1.25;">{org}</div>
                  <div style="font-size:14.5px;font-weight:700;color:#9f1239;line-height:1.25;">{unorg}</div>
                </div>"""
            )
        return f"""<div class="glass-card" style="padding:12px 14px;margin-top:14px;">{''.join(rows_html)}</div>"""

    if layout == "gdp-chart":
        cols = []
        for idx, (yr, a, ind, serv) in enumerate(scene["chart"]):
            cols.append(
                f"""<div style="display:flex;flex-direction:column;align-items:center;height:100%;justify-content:flex-end;">
                  <div style="font-size:10.5px;font-weight:800;color:#0f2922;margin-bottom:3px;">{a}/{serv}</div>
                  <div style="display:flex;gap:3px;align-items:flex-end;height:185px;">
                    <div class="g-bar" style="width:14px;height:{a*2.9:.1f}px;background:#059669;border-radius:4px 4px 0 0;transform-origin:bottom;"></div>
                    <div class="g-bar" style="width:14px;height:{ind*2.9:.1f}px;background:#d97706;border-radius:4px 4px 0 0;transform-origin:bottom;"></div>
                    <div class="g-bar" style="width:14px;height:{serv*2.9:.1f}px;background:#0284c7;border-radius:4px 4px 0 0;transform-origin:bottom;"></div>
                  </div>
                  <div style="font-size:12px;font-weight:900;color:#0f2922;margin-top:5px;">{yr}</div>
                </div>"""
            )
        ins_html = "".join(
            f"""<div class="glass-card left-{'emerald' if i==0 else 'amber' if i==1 else 'sky'} beat" id="item-{i}" style="padding:10px 12px;font-size:13.5px;font-weight:700;color:#0f2922;line-height:1.3;">{txt}</div>"""
            for i, txt in enumerate(scene["insights"])
        )
        return f"""
        <div class="glass-card" style="padding:14px 18px;margin-top:14px;">
          <div style="display:flex;gap:18px;font-size:13.5px;font-weight:900;margin-bottom:6px;">
            <span class="hl-emerald">■ Agriculture &amp; Allied</span>
            <span class="hl-amber">■ Industry</span>
            <span class="hl-sky">■ Services</span>
          </div>
          <div style="display:grid;grid-template-columns:repeat(10,1fr);gap:6px;height:220px;align-items:end;border-bottom:2px solid rgba(15,41,34,0.18);padding-bottom:2px;">
            {''.join(cols)}
          </div>
        </div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px;">{ins_html}</div>
        """
    return ""


def build_scene_html(scene: dict, scene_idx: int, total_scenes: int, total_dur: float, cues: list[dict], has_audio: bool) -> str:
    wide_cls = "wide" if scene["layout"] in ("compare-table", "gdp-chart") else ""
    edu_cls = "compact" if scene["layout"] in ("compare-table", "gdp-chart") else ""
    audio_tag = f'<audio id="narration" src="./audio/{scene["id"]}.mp3" data-start="0" data-track-index="10" data-volume="1"></audio>' if has_audio else ""
    item_count = len(scene.get("items", scene.get("rows", scene.get("insights", []))))
    cues_json = json.dumps(cues, ensure_ascii=False)

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1280,height=720,initial-scale=1">
<title>{strip_html(scene['title'])} — Chapter 3 v2</title>
<link rel="stylesheet" href="./shared/studio-v2.css">
</head>
<body>
<div id="stage" data-composition-id="root" data-width="1280" data-height="720" data-start="0" data-duration="{total_dur:.2f}">
  {audio_tag}
  <div class="sun-rays"></div>
  <div class="nature-hills" id="hills"></div>
  <canvas id="three-canvas"></canvas>

  <div class="top-bar">
    <div class="series-pill"><span class="series-dot"></span>SANSKAROOT • INDIAN ECONOMY V2</div>
    <div class="scene-badge">SCENE {scene_idx:02d} / {total_scenes:02d} • {scene['badge']}</div>
  </div>

  <div class="educator-wrap {edu_cls}" id="educator"></div>

  <div class="content-zone {wide_cls}">
    <div class="eyebrow beat" id="s-eye">{scene['eyebrow']}</div>
    <div class="{'title-xl' if scene['layout']=='cards-5' else 'title-lg'} beat" id="s-title">{scene['title']}</div>
    {render_layout_html(scene)}
  </div>

  <div class="caption-strip">
    <div class="caption-text" id="live-caption">{cues[0]['text']}</div>
  </div>

  <div class="clip-progress"><div class="clip-progress-fill"></div></div>
</div>

<script src="./node_modules/gsap/dist/gsap.min.js"></script>
<script src="./node_modules/three/build/three.min.js"></script>
<script src="./shared/studio-engine-v2.js"></script>
<script>
const CUES = {cues_json};
const TOTAL_DUR = {total_dur:.3f};
const ITEM_COUNT = {item_count};

StudioV2.mountNatureHills("#hills");
StudioV2.mountEducatorV2("#educator");
const nature3D = StudioV2.createNatureStudio3D("#three-canvas");

const capEl = document.getElementById("live-caption");
const itemTimes = [];
const itemEls = [];
const itemSpan = Math.max(1.2, TOTAL_DUR - 2.0);
for (let i = 0; i < ITEM_COUNT; i++) {{
  const el = document.getElementById("item-" + i);
  if (el) {{
    itemEls.push(el);
    itemTimes.push(0.55 + (i / Math.max(1, ITEM_COUNT)) * itemSpan * 0.72);
  }}
}}

function syncCues(t) {{
  let activeIdx = 0;
  for (let i = 0; i < CUES.length; i++) {{
    if (t >= CUES[i].start) activeIdx = i;
  }}
  capEl.textContent = CUES[activeIdx].text;
  let activeItem = -1;
  for (let i = 0; i < itemTimes.length; i++) {{
    if (t >= itemTimes[i]) activeItem = i;
  }}
  for (let i = 0; i < itemEls.length; i++) {{
    itemEls[i].classList.toggle("active-cue", i === activeItem);
  }}
  const speaking = t >= 0.25 && t <= (TOTAL_DUR - 0.35);
  StudioV2.animateEducatorDeterministically(t, speaking);
  nature3D.renderAt(t);
}}

window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{
  paused: true,
  onUpdate: function() {{ syncCues(tl.time()); }}
}});

tl.to(".clip-progress-fill", {{ width: "100%", duration: TOTAL_DUR, ease: "none" }}, 0);
tl.from("#educator", {{ x: -45, opacity: 0, duration: 0.6, ease: "power3.out" }}, 0);
tl.from("#s-eye", {{ y: 14, opacity: 0, duration: 0.45, ease: "power3.out" }}, 0.1);
tl.from("#s-title", {{ x: -30, opacity: 0, duration: 0.55, ease: "power3.out" }}, 0.2);

// Subtle breathing & natural teaching gesture throughout audio runtime
const reps = Math.max(1, Math.floor(TOTAL_DUR / 2.2));
tl.to("#edu-body", {{ y: -4, duration: 1.8, yoyo: true, repeat: reps, ease: "sine.inOut" }}, 0);
tl.to("#edu-head", {{ rotation: 2.2, duration: 2.1, yoyo: true, repeat: reps, ease: "sine.inOut" }}, 0.3);
tl.to("#edu-arm", {{ rotation: -7, duration: 1.5, yoyo: true, repeat: reps, ease: "power1.inOut" }}, 0.5);

// Spread item entrances cleanly across the spoken duration
for (let i = 0; i < itemEls.length; i++) {{
  tl.from(itemEls[i], {{ y: 24, opacity: 0, scale: 0.96, duration: 0.55, ease: "back.out(1.3)" }}, itemTimes[i]);
}}

// Animate GDP bars if present
if (document.querySelectorAll(".g-bar").length) {{
  tl.from(".g-bar", {{ scaleY: 0, duration: 0.9, stagger: 0.09, ease: "power3.out" }}, 0.8);
}}

syncCues(0);
window.__timelines.root = tl;
</script>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate-tts", action="store_true", help="Generate Indian TTS MP3s via edge-tts")
    parser.add_argument("--voice", default=None, help="Override TTS voice (default from scenes.json)")
    args = parser.parse_args()

    data = json.loads((ROOT / "scenes.json").read_text(encoding="utf-8"))
    voice = args.voice or data.get("voice", "en-IN-NeerjaNeural")
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    AUDIO_DIR.mkdir(parents=True, exist_ok=True)

    manifest = {"title": data["title"], "voice": voice, "scenes": []}
    total_runtime = 0.0

    for idx, scene in enumerate(data["scenes"], start=1):
        full_narration = " ".join(strip_html(c) for c in scene["cues"])
        mp3_path = AUDIO_DIR / f"{scene['id']}.mp3"

        has_audio = False
        if args.generate_tts:
            print(f"[TTS] Generating {scene['id']} ({voice})...")
            asyncio.run(generate_tts_mp3(full_narration, voice, mp3_path))
            dur = round(get_audio_duration(mp3_path) + 0.65, 2)
            has_audio = True
        else:
            words = len(full_narration.split())
            dur = round(max(8.0, words / 2.3 + 1.0), 2)

        cues = compute_cue_timings(scene["cues"], dur)
        out_html = BUILD_DIR / f"{scene['id']}.html"
        out_html.write_text(
            build_scene_html(scene, idx, len(data["scenes"]), dur, cues, has_audio),
            encoding="utf-8",
        )
        manifest["scenes"].append({
            "id": scene["id"],
            "html": f"build/{scene['id']}.html",
            "audio": f"audio/{scene['id']}.mp3" if has_audio else None,
            "duration": dur,
        })
        total_runtime += dur
        print(f"[BUILD] {scene['id']}: duration={dur:.2f}s, audio={has_audio}")

    manifest["total_duration"] = round(total_runtime, 2)
    (BUILD_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\nDone! Built {len(manifest['scenes'])} scenes. Total runtime: {total_runtime:.1f}s ({total_runtime/60:.1f} min).")


if __name__ == "__main__":
    main()
