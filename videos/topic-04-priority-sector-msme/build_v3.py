#!/usr/bin/env python3
"""Topic 4 v3 Builder — Master Explainer System (PiP, Zoom-in, Yellow Highlight Box, Hinglish TTS)."""
import argparse
import asyncio
import html
import json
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
    communicate = edge_tts.Communicate(text, voice, rate="-3%")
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


def tag_cls(accent: str) -> str:
    return f"tag-{accent}" if accent in ("amber", "sky", "indigo", "rose") else ""


def render_layout_html(scene: dict) -> str:
    layout = scene["layout"]
    if layout == "cards-5":
        cards = [
            f"""<div class="glass-card accent-{it['accent']} item-card" id="item-{i}" style="padding:18px 12px;text-align:center;">
              <span class="tag {tag_cls(it['accent'])}">{it['tag']}</span>
              <div class="card-title" style="margin-top:12px;font-size:20px;">{it['title']}</div>
              <div class="card-body" style="font-size:15px;margin-top:7px;">{it['body']}</div>
            </div>"""
            for i, it in enumerate(scene["items"])
        ]
        return f"""<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:26px;">{''.join(cards)}</div>"""

    if layout == "grid-2":
        cards = [
            f"""<div class="glass-card accent-{it['accent']} item-card" id="item-{i}" style="padding:20px 22px;">
              <span class="tag {tag_cls(it['accent'])}">{it['tag']}</span>
              <div class="card-title" style="margin-top:10px;font-size:22px;">{it['title']}</div>
              <div class="card-body" style="font-size:16.5px;margin-top:6px;">{it['body']}</div>
            </div>"""
            for i, it in enumerate(scene["items"])
        ]
        return f"""<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:18px;">{''.join(cards)}</div>"""

    if layout == "grid-5-list":
        cards = [
            f"""<div class="glass-card left-{it['accent']} item-card" id="item-{i}" style="padding:12px 18px;display:flex;align-items:center;gap:14px;">
              <span class="tag {tag_cls(it['accent'])}" style="flex-shrink:0;">{it['tag']}</span>
              <div>
                <div class="card-title" style="font-size:19.5px;">{it['title']}</div>
                <div class="card-body" style="font-size:15px;margin-top:2px;">{it['body']}</div>
              </div>
            </div>"""
            for i, it in enumerate(scene["items"])
        ]
        return f"""<div style="display:flex;flex-direction:column;gap:10px;margin-top:14px;">{''.join(cards)}</div>"""

    if layout == "quiz-3":
        cards = [
            f"""<div class="glass-card left-{it['accent']} item-card" id="item-{i}" style="padding:16px 20px;">
              <span class="tag {tag_cls(it['accent'])}">{it['tag']}</span>
              <div class="card-title" style="font-size:20px;margin-top:7px;">{it['title']}</div>
              <div class="card-body" style="font-size:15.5px;margin-top:4px;">{it['body']}</div>
            </div>"""
            for i, it in enumerate(scene["items"])
        ]
        return f"""<div style="display:flex;flex-direction:column;gap:12px;margin-top:14px;">{''.join(cards)}</div>"""

    if layout == "table-window":
        n_cols = len(scene["headers"])
        col_tpl = "1.45fr " + " ".join(["1fr"] * (n_cols - 1))
        head_cells = "".join(f"<div>{h}</div>" for h in scene["headers"])
        rows_html = []
        for i, row in enumerate(scene["rows"]):
            bg = "rgba(16,185,129,0.06)" if i % 2 == 0 else "rgba(255,255,255,0.5)"
            cells = "".join(
                f"<div style='font-weight:{'900' if ci==0 else '700'};color:{'#0f2922' if ci==0 else '#1e3a4c'};'>{val}</div>"
                for ci, val in enumerate(row)
            )
            rows_html.append(
                f"""<div class="item-card" id="item-{i}" style="display:grid;grid-template-columns:{col_tpl};gap:10px;padding:12px 14px;background:{bg};border-radius:10px;font-size:{'13.5px' if n_cols>5 else '15px'};align-items:center;border:1px solid rgba(15,118,110,0.08);">{cells}</div>"""
            )
        return f"""
        <div class="mockup-window" style="margin-left:140px;">
          <div class="mockup-bar"><span class="m-dot r"></span><span class="m-dot y"></span><span class="m-dot g"></span><span style="margin-left:8px;">{scene['windowTitle']}</span></div>
          <div style="padding:14px 16px;">
            <div style="display:grid;grid-template-columns:{col_tpl};gap:10px;padding:8px 14px;border-bottom:2px solid rgba(5,150,105,0.3);font-size:{'12.5px' if n_cols>5 else '13.5px'};font-weight:900;color:#065f46;text-transform:uppercase;">
              {head_cells}
            </div>
            <div style="display:flex;flex-direction:column;gap:8px;margin-top:8px;">
              {''.join(rows_html)}
            </div>
          </div>
        </div>
        """

    if layout == "gdp-chart":
        cols = []
        for yr, gva, gr, sh in scene["chart"]:
            cols.append(
                f"""<div style="display:flex;flex-direction:column;align-items:center;height:100%;justify-content:flex-end;">
                  <div style="font-size:11px;font-weight:900;color:#0f2922;margin-bottom:3px;">{sh}%</div>
                  <div style="display:flex;gap:4px;align-items:flex-end;height:165px;">
                    <div class="g-bar" style="width:16px;height:{gva*0.92:.1f}px;background:#059669;border-radius:5px 5px 0 0;transform-origin:bottom;"></div>
                    <div class="g-bar" style="width:16px;height:{sh*2.1:.1f}px;background:#0284c7;border-radius:5px 5px 0 0;transform-origin:bottom;"></div>
                  </div>
                  <div style="font-size:12px;font-weight:900;color:#0f2922;margin-top:5px;">{yr}</div>
                </div>"""
            )
        ins_html = "".join(
            f"""<div class="glass-card left-{'emerald' if i==0 else 'amber' if i==1 else 'sky'} item-card" id="item-{i}" style="padding:10px 13px;font-size:13.5px;font-weight:700;color:#0f2922;line-height:1.3;">{txt}</div>"""
            for i, txt in enumerate(scene["insights"])
        )
        return f"""
        <div class="mockup-window" style="margin-left:140px;">
          <div class="mockup-bar"><span class="m-dot r"></span><span class="m-dot y"></span><span class="m-dot g"></span><span style="margin-left:8px;">MSME GVA (Lakh Crore) &amp; Share in Total GVA (%)</span></div>
          <div style="padding:14px 18px;">
            <div style="display:flex;gap:18px;font-size:13.5px;font-weight:900;margin-bottom:6px;">
              <span class="hl-emerald">■ MSME GVA (₹ Lakh Cr)</span>
              <span class="hl-sky">■ Share in Total GVA (%)</span>
            </div>
            <div style="display:grid;grid-template-columns:repeat(8,1fr);gap:8px;height:195px;align-items:end;border-bottom:2px solid rgba(15,41,34,0.18);padding-bottom:2px;">
              {''.join(cols)}
            </div>
          </div>
        </div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:12px;margin-left:140px;">{ins_html}</div>
        """
    return ""


def build_scene_html(scene: dict, idx: int, total_scenes: int, total_dur: float, cues: list[dict], has_audio: bool) -> str:
    is_pip = scene.get("mode") == "pip"
    edu_cls = "pip" if is_pip else ""
    zone_cls = "full-pip" if is_pip else ""
    audio_tag = f'<audio id="narration" src="./audio/{scene["id"]}.mp3" data-start="0" data-track-index="10" data-volume="1"></audio>' if has_audio else ""
    item_count = len(scene.get("items", scene.get("rows", scene.get("insights", []))))
    cues_json = json.dumps(cues, ensure_ascii=False)

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1280,height=720,initial-scale=1">
<title>{strip_html(scene['title'])} — Topic 4 v3</title>
<link rel="stylesheet" href="./shared/studio-v3.css">
</head>
<body>
<div id="stage" data-composition-id="root" data-width="1280" data-height="720" data-start="0" data-duration="{total_dur:.2f}">
  {audio_tag}
  <div class="studio-grid"></div>
  <div class="sun-rays"></div>
  <div class="nature-hills" id="hills"></div>
  <canvas id="three-canvas"></canvas>

  <div class="top-bar">
    <div class="series-pill"><span class="series-dot"></span>SANSKAROOT • MASTER EXPLAINER V3</div>
    <div class="scene-badge">SCENE {idx:02d} / {total_scenes:02d} • {scene['badge']}</div>
  </div>

  <div class="camera-rig" id="camera-rig">
    <div class="content-zone {zone_cls}">
      <div class="eyebrow" id="s-eye" style="{'margin-left:140px;' if is_pip else ''}">{scene['eyebrow']}</div>
      <div class="{'title-xl' if scene['layout']=='cards-5' else 'title-lg'}" id="s-title" style="{'margin-left:140px;' if is_pip else ''}">{scene['title']}</div>
      {render_layout_html(scene)}
    </div>
  </div>

  <div class="educator-wrap {edu_cls}" id="educator"></div>

  <div class="caption-strip">
    <div class="caption-text" id="live-caption">{cues[0]['text']}</div>
  </div>

  <div class="clip-progress"><div class="clip-progress-fill"></div></div>
</div>

<script src="./node_modules/gsap/dist/gsap.min.js"></script>
<script src="./node_modules/three/build/three.min.js"></script>
<script src="./shared/studio-engine-v3.js"></script>
<script>
const CUES = {cues_json};
const TOTAL_DUR = {total_dur:.3f};
const ITEM_COUNT = {item_count};

StudioV2.mountNatureHills("#hills");
StudioV2.mountEducatorV2("#educator");
const nature3D = StudioV2.createNatureStudio3D("#three-canvas");

const capEl = document.getElementById("live-caption");
const itemEls = [];
const itemTimes = [];
const itemSpan = Math.max(1.2, TOTAL_DUR - 2.0);
for (let i = 0; i < ITEM_COUNT; i++) {{
  const el = document.getElementById("item-" + i);
  if (el) {{
    itemEls.push(el);
    itemTimes.push(0.65 + (i / Math.max(1, ITEM_COUNT)) * itemSpan * 0.72);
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
    const isAct = (i === activeItem);
    itemEls[i].classList.toggle("active-cue", isAct);
    itemEls[i].classList.toggle("dim-sibling", activeItem >= 0 && !isAct && t < (TOTAL_DUR - 2.0));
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
tl.from("#educator", {{ scale: 0.9, opacity: 0, duration: 0.55, ease: "back.out(1.4)" }}, 0);
tl.from("#s-eye", {{ y: 12, opacity: 0, duration: 0.4, ease: "power3.out" }}, 0.1);
tl.from("#s-title", {{ x: -24, opacity: 0, duration: 0.5, ease: "power3.out" }}, 0.2);

// Smooth v3 digital punch-in zoom across the teaching span
tl.to("#camera-rig", {{ scale: 1.032, duration: Math.min(8, TOTAL_DUR * 0.45), ease: "sine.inOut" }}, 0.8);
tl.to("#camera-rig", {{ scale: 1.0, duration: Math.min(4, TOTAL_DUR * 0.25), ease: "sine.inOut" }}, Math.max(1.5, TOTAL_DUR - 4.2));

// Natural breathing & gesturing
const reps = Math.max(1, Math.floor(TOTAL_DUR / 2.2));
tl.to("#edu-body", {{ y: -3, duration: 1.8, yoyo: true, repeat: reps, ease: "sine.inOut" }}, 0);
tl.to("#edu-head", {{ rotation: 2.0, duration: 2.1, yoyo: true, repeat: reps, ease: "sine.inOut" }}, 0.3);
tl.to("#edu-arm", {{ rotation: -6.5, duration: 1.5, yoyo: true, repeat: reps, ease: "power1.inOut" }}, 0.5);

for (let i = 0; i < itemEls.length; i++) {{
  tl.from(itemEls[i], {{ y: 20, opacity: 0, scale: 0.96, duration: 0.5, ease: "back.out(1.3)" }}, itemTimes[i]);
}}

if (document.querySelectorAll(".g-bar").length) {{
  tl.from(".g-bar", {{ scaleY: 0, duration: 0.85, stagger: 0.08, ease: "power3.out" }}, 0.7);
}}

syncCues(0);
window.__timelines.root = tl;
</script>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate-tts", action="store_true", help="Generate Hinglish TTS MP3s via edge-tts")
    parser.add_argument("--voice", default=None, help="Override TTS voice")
    args = parser.parse_args()

    data = json.loads((ROOT / "scenes.json").read_text(encoding="utf-8"))
    voice = args.voice or data.get("voice", "hi-IN-SwaraNeural")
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
        print(f"[BUILD] {scene['id']} ({scene.get('mode','full')}): duration={dur:.2f}s, audio={has_audio}")

    manifest["total_duration"] = round(total_runtime, 2)
    (BUILD_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"\nDone! Built {len(manifest['scenes'])} scenes. Total runtime: {total_runtime:.1f}s ({total_runtime/60:.1f} min).")


if __name__ == "__main__":
    main()
