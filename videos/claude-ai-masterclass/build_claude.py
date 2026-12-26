#!/usr/bin/env python3
"""Claude AI Masterclass Builder — 4-Layer Visual DNA, Hindi Devanagari, PiP, Code & Split-Screen Mockups, Hinglish TTS."""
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
    return f"tag-{accent}" if accent in ("gold", "green", "rose", "violet") else ""


def render_layout_html(scene: dict) -> str:
    layout = scene["layout"]
    if layout == "cards-5":
        cards = [
            f"""<div class="glass-card accent-{it['accent']} item-card" id="item-{i}" style="padding:18px 12px;text-align:center;">
              <span class="tag {tag_cls(it['accent'])}">{it['tag']}</span>
              <div class="card-title" style="margin-top:12px;font-size:19.5px;">{it['title']}</div>
              <div class="card-body" style="font-size:14.5px;margin-top:7px;">{it['body']}</div>
            </div>"""
            for i, it in enumerate(scene["items"])
        ]
        return f"""<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:12px;margin-top:26px;">{''.join(cards)}</div>"""

    if layout == "grid-2":
        cards = [
            f"""<div class="glass-card accent-{it['accent']} item-card" id="item-{i}" style="padding:20px 22px;">
              <span class="tag {tag_cls(it['accent'])}">{it['tag']}</span>
              <div class="card-title" style="margin-top:10px;font-size:21px;">{it['title']}</div>
              <div class="card-body" style="font-size:16px;margin-top:6px;">{it['body']}</div>
            </div>"""
            for i, it in enumerate(scene["items"])
        ]
        return f"""<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:18px;">{''.join(cards)}</div>"""

    if layout == "split-window":
        left_body = scene["leftBody"].replace("\n", "<br>")
        right_body = scene["rightBody"].replace("\n", "<br>")
        return f"""
        <div class="mockup-window" style="margin-left:140px;">
          <div class="mockup-bar"><span class="m-dot r"></span><span class="m-dot y"></span><span class="m-dot g"></span><span style="margin-left:8px;">{scene['windowTitle']}</span></div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:18px;">
            <div class="glass-card left-rose item-card" id="item-0" style="padding:18px 20px;">
              <span class="tag tag-rose">{scene['leftTag']}</span>
              <div class="card-title" style="margin-top:10px;font-size:20px;">{scene['leftTitle']}</div>
              <div class="card-body" style="font-size:15.5px;margin-top:8px;line-height:1.55;">{left_body}</div>
            </div>
            <div class="glass-card left-green item-card" id="item-1" style="padding:18px 20px;">
              <span class="tag tag-green">{scene['rightTag']}</span>
              <div class="card-title" style="margin-top:10px;font-size:20px;">{scene['rightTitle']}</div>
              <div class="card-body" style="font-size:15.5px;margin-top:8px;line-height:1.55;">{right_body}</div>
            </div>
          </div>
        </div>
        """

    if layout == "code-window":
        escaped = html.escape(scene["codeText"])
        return f"""
        <div class="mockup-window" style="margin-left:140px;">
          <div class="mockup-bar"><span class="m-dot r"></span><span class="m-dot y"></span><span class="m-dot g"></span><span style="margin-left:8px;">{scene['windowTitle']}</span></div>
          <div style="padding:18px;">
            <div class="code-block item-card" id="item-0">{escaped}</div>
          </div>
        </div>
        """

    if layout == "voice-wave":
        bars = "".join(
            f'<div class="vw-bar" style="width:12px;height:{28 + (i % 5) * 16}px;border-radius:99px;background:linear-gradient(180deg,#38bdf8,#fbbf24);transform-origin:center;"></div>'
            for i in range(18)
        )
        cards = [
            f"""<div class="glass-card accent-{it['accent']} item-card" id="item-{i}" style="padding:16px 18px;">
              <span class="tag {tag_cls(it['accent'])}">{it['tag']}</span>
              <div class="card-title" style="margin-top:8px;font-size:19px;">{it['title']}</div>
              <div class="card-body" style="font-size:15px;">{it['body']}</div>
            </div>"""
            for i, it in enumerate(scene["items"])
        ]
        return f"""
        <div class="glass-card" style="padding:20px;margin-top:16px;display:flex;align-items:center;justify-content:center;gap:10px;height:130px;">
          {bars}
        </div>
        <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:16px;">{''.join(cards)}</div>
        """
    return ""


def get_item_count(scene: dict) -> int:
    if scene["layout"] == "split-window":
        return 2
    if scene["layout"] == "code-window":
        return 1
    return len(scene.get("items", []))


def build_scene_html(scene: dict, idx: int, total_scenes: int, total_dur: float, cues: list[dict], has_audio: bool) -> str:
    is_pip = scene.get("mode") == "pip"
    edu_cls = "pip" if is_pip else ""
    zone_cls = "full-pip" if is_pip else ""
    audio_tag = f'<audio id="narration" src="./audio/{scene["id"]}.mp3" data-start="0" data-track-index="10" data-volume="1"></audio>' if has_audio else ""
    item_count = get_item_count(scene)
    cues_json = json.dumps(cues, ensure_ascii=False)

    return f"""<!doctype html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1280,height=720,initial-scale=1">
<title>{strip_html(scene['title'])} — Claude AI Masterclass</title>
<link rel="stylesheet" href="./shared/studio-claude.css">
</head>
<body>
<div id="stage" data-composition-id="root" data-width="1280" data-height="720" data-start="0" data-duration="{total_dur:.2f}">
  {audio_tag}
  <div class="studio-grid"></div>
  <div class="studio-vignette"></div>
  <canvas id="three-canvas"></canvas>

  <div class="top-bar">
    <div class="series-pill"><span class="series-dot"></span>SANSKAROOT • CLAUDE AI MASTERCLASS</div>
    <div class="scene-badge">{scene['badge']} • {idx:02d} / {total_scenes:02d}</div>
  </div>

  <div class="camera-rig" id="camera-rig">
    <div class="content-zone {zone_cls}">
      <div class="eyebrow" style="{'margin-left:140px;' if is_pip else ''}">{scene['eyebrow']}</div>
      <div class="{'title-xl' if scene['layout']=='cards-5' else 'title-lg'}" style="{'margin-left:140px;' if is_pip else ''}">{scene['title']}</div>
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
<script src="./shared/studio-engine-claude.js"></script>
<script>
const CUES = {cues_json};
const TOTAL_DUR = {total_dur:.3f};
const ITEM_COUNT = {item_count};

ClaudeStudio.mountEducator("#educator");
const studio3D = ClaudeStudio.createClaudeStudio3D("#three-canvas");

const capEl = document.getElementById("live-caption");
const itemEls = [];
const itemTimes = [];
const itemSpan = Math.max(1.2, TOTAL_DUR - 2.0);
for (let i = 0; i < ITEM_COUNT; i++) {{
  const el = document.getElementById("item-" + i);
  if (el) {{
    itemEls.push(el);
    itemTimes.push(0.6 + (i / Math.max(1, ITEM_COUNT)) * itemSpan * 0.68);
  }}
}}
const vwBars = Array.from(document.querySelectorAll(".vw-bar"));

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
    itemEls[i].classList.toggle("dim-sibling", activeItem >= 0 && !isAct && itemEls.length > 1 && t < (TOTAL_DUR - 2.2));
  }}

  if (vwBars.length) {{
    vwBars.forEach((b, i) => {{
      const s = 0.4 + Math.abs(Math.sin(t * 5.2 + i * 0.55)) * 0.95;
      b.style.transform = `scaleY(${{s.toFixed(2)}})`;
    }});
  }}

  const speaking = t >= 0.25 && t <= (TOTAL_DUR - 0.35);
  ClaudeStudio.animateEducator(t, speaking);
  studio3D.renderAt(t);
}}

window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{
  paused: true,
  onUpdate: function() {{ syncCues(tl.time()); }}
}});

tl.to(".clip-progress-fill", {{ width: "100%", duration: TOTAL_DUR, ease: "none" }}, 0);
tl.from("#educator", {{ scale: 0.9, opacity: 0, duration: 0.55, ease: "back.out(1.4)" }}, 0);
tl.to("#camera-rig", {{ scale: 1.032, duration: Math.min(8, TOTAL_DUR * 0.45), ease: "sine.inOut" }}, 0.8);
tl.to("#camera-rig", {{ scale: 1.0, duration: Math.min(4, TOTAL_DUR * 0.25), ease: "sine.inOut" }}, Math.max(1.5, TOTAL_DUR - 4.2));

const reps = Math.max(1, Math.floor(TOTAL_DUR / 2.2));
tl.to("#edu-body", {{ y: -3, duration: 1.8, yoyo: true, repeat: reps, ease: "sine.inOut" }}, 0);
tl.to("#edu-head", {{ rotation: 2.0, duration: 2.1, yoyo: true, repeat: reps, ease: "sine.inOut" }}, 0.3);
tl.to("#edu-arm", {{ rotation: -6.5, duration: 1.5, yoyo: true, repeat: reps, ease: "power1.inOut" }}, 0.5);

for (let i = 0; i < itemEls.length; i++) {{
  tl.from(itemEls[i], {{ y: 20, opacity: 0, scale: 0.96, duration: 0.5, ease: "back.out(1.3)" }}, itemTimes[i]);
}}

syncCues(0);
window.__timelines.root = tl;
</script>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate-tts", action="store_true", help="Generate Hindi TTS MP3s via edge-tts")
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
            dur = round(max(10.0, words / 2.25 + 1.2), 2)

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
