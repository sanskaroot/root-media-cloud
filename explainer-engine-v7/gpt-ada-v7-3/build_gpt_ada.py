#!/usr/bin/env python3
"""Builder for GPT-Ada v7.3 Frost-Glass Minimal Reel (1080x1920, 30 FPS).

Uses User's Modal Cloned Voice (sanskaroot-voice-v1) via clone_client.py,
extracts word-level timestamps via faster-whisper (with proportional fallback),
synthesizes clean ducked electronic BGM + tactile SFX, and emits reel_data.json
+ index.html for HyperFrames 0.10.72.
"""
import argparse
import asyncio
import json
import math
import os
import random
import re
import struct
import subprocess
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parents[1]
VOICE_CLIENT_DIR = REPO_ROOT / "explainer-engine-v6" / "voice-clone-modal"
sys.path.insert(0, str(VOICE_CLIENT_DIR))

from clone_client import call_modal_clone, master_broadcast_voice  # noqa: E402

# 14 punchy Hindi/Hinglish segments (each <= 200 chars for clean Chatterbox prosody)
SEGMENTS = [
    {
        "id": "s01_hook",
        "act": 1,
        "visual": "hook_strikethrough",
        "headline": "सिर्फ़ चैटबॉट को भूल जाओ!",
        "sub": "अब AI खुद अपना दिमाग बना रहा है",
        "highlights": ["चैटबॉट", "AI", "दिमाग"],
        "text": "कल्पना कीजिए, एक ऐसी मशीन की, जिसे इंसान ने बनाया। लेकिन अब वही मशीन अपने से भी ज़्यादा ताक़तवर मशीनें डिज़ाइन कर रही है!",
    },
    {
        "id": "s02_hook_leap",
        "act": 1,
        "visual": "typing_card",
        "headline": "GPT-Ada",
        "sub": "Not Sci-Fi. Real Tech Leap.",
        "highlights": ["साइंस", "फिक्शन", "छलांग"],
        "text": "और यह कोई साइंस फिक्शन फिल्म नहीं है। यह भविष्य की एक असली तकनीकी छलांग है!",
    },
    {
        "id": "s03_gpt_ada",
        "act": 2,
        "visual": "voyager_flip",
        "headline": "OpenAI Voyager",
        "sub": "Limited Access Engineering AI",
        "highlights": ["OpenAI", "GPT-Ada", "Voyager"],
        "text": "OpenAI ने पेश किया है एक बेहद ख़ास AI मॉडल, जीपीटी एडा। यह उनके गुप्त वॉयेजर प्रोग्राम का हिस्सा है।",
    },
    {
        "id": "s04_capabilities",
        "act": 2,
        "visual": "abc_stepper",
        "headline": "3 Core Powers",
        "sub": "Chip Design • Kernel Code • Engineering",
        "highlights": ["चिप", "डिज़ाइन", "इंजीनियरिंग"],
        "text": "इसकी ख़ासियत सिर्फ़ सवालों के जवाब देना नहीं है। यह कंप्यूटर चिप का डिज़ाइन और मुश्किल इंजीनियरिंग कोड भी बना सकता है।",
    },
    {
        "id": "s05_cost_drop",
        "act": 3,
        "visual": "split_flap_cost",
        "headline": "$100M → $28M",
        "sub": "Benchmark Scenario • -72% Cost",
        "highlights": ["100", "28", "72"],
        "text": "अब ज़रा इस आंकड़े पर ध्यान दीजिए। OpenAI के एक बेंचमार्क में, AI चलाने का हार्डवेयर खर्च 100 मिलियन डॉलर से घटकर 28 मिलियन रह गया!",
    },
    {
        "id": "s06_how_saved",
        "act": 3,
        "visual": "code_vs_gpu",
        "headline": "No New GPUs Needed",
        "sub": "100% Code Optimization",
        "highlights": ["72", "GPU", "कोड"],
        "text": "यानी पूरे 72 मिलियन डॉलर की बचत! और वह भी बिना एक भी नया जीपीयू खरीदे — सिर्फ़ कोड को बेहतर बनाकर!",
    },
    {
        "id": "s07_kitchen_idle",
        "act": 4,
        "visual": "chefs_grid_idle",
        "headline": "100 Chefs • 50% Idle",
        "sub": "Waiting for Data = Wasted GPU",
        "highlights": ["100", "आधे", "खाली"],
        "text": "इसे ऐसे समझिए: आपके पास 100 रसोइयों की एक बड़ी रसोई है। लेकिन आधे रसोइये खाली बैठे हैं, क्योंकि सामान समय पर नहीं मिल रहा।",
    },
    {
        "id": "s08_kitchen_opt",
        "act": 4,
        "visual": "chefs_grid_active",
        "headline": "Multi-Agent GPU Sync",
        "sub": "100% Core Utilization",
        "highlights": ["जीपीयू", "एजेंट्स", "बँटवारा"],
        "text": "जीपीयू के साथ भी यही होता है। जीपीटी एडा ने कई AI एजेंट्स की मदद से जीपीयू का कोड और काम का बँटवारा पूरी तरह सुधार दिया।",
    },
    {
        "id": "s09_riscv_design",
        "act": 5,
        "visual": "riscv_3d_explode",
        "headline": "64-Bit RISC-V CPU",
        "sub": "Designed Autonomously by AI",
        "highlights": ["64-बिट", "प्रोसेसर", "सर्किट"],
        "text": "लेकिन सबसे चौंकाने वाली बात अभी बाकी है। इंजीनियरों ने इसे 64-बिट रिस्क-फाइव प्रोसेसर बनाने की जानकारी दी, और AI ने खुद पूरा सर्किट कोड लिख दिया!",
    },
    {
        "id": "s10_linux_boot",
        "act": 5,
        "visual": "macbook_linux_boot",
        "headline": "Linux Booted ✔ • 5× Speed",
        "sub": "Simulation Benchmark Result",
        "highlights": ["Linux", "पाँच", "सिमुलेशन"],
        "text": "और जब यह डिज़ाइन सिमुलेशन में चलाया गया, तो इसने लिनक्स तक बूट कर लिया! सिमुलेशन में इसकी रफ़्तार लगभग पाँच गुना ज़्यादा थी।",
    },
    {
        "id": "s11_honest_note",
        "act": 5,
        "visual": "sim_badge_pill",
        "headline": "Honest Fact Check",
        "sub": "Simulation ≠ Physical Silicon Yet",
        "highlights": ["सिमुलेशन", "असली", "चिप"],
        "text": "ध्यान रहे, यह अभी कंप्यूटर सिमुलेशन का नतीजा है — बाज़ार में बनी किसी असली भौतिक चिप का परीक्षण नहीं।",
    },
    {
        "id": "s12_recursive_loop",
        "act": 6,
        "visual": "recursive_orbit",
        "headline": "The Recursive Loop",
        "sub": "Human → Silicon → AI → Next-Gen Silicon",
        "highlights": ["इंसान", "प्रोसेसर", "मदद"],
        "text": "अब एक कदम पीछे हटकर सोचिए: दशकों तक इंसान ने बेहतर प्रोसेसर बनाए। उन पर AI बनी। और अब वही AI अगली पीढ़ी के प्रोसेसर बना रही है!",
    },
    {
        "id": "s13_future_orbs",
        "act": 7,
        "visual": "isometric_orb_zoom",
        "headline": "Intelligence Building Intelligence",
        "sub": "Exponential Tech Acceleration",
        "highlights": ["बुद्धिमत्ता", "रफ़्तार", "युग"],
        "text": "सोचिए, जब बुद्धिमत्ता खुद नई बुद्धिमत्ता बनाने का औज़ार बन जाए, तो तकनीक की रफ़्तार कितनी तेज़ हो जाएगी?",
    },
    {
        "id": "s14_cta_end",
        "act": 7,
        "visual": "end_card_cta",
        "headline": "Root Media Cloud",
        "sub": "भविष्य बनते हुए देख रहे हैं • Subscribe",
        "highlights": ["भविष्य", "Root", "सब्सक्राइब"],
        "text": "भविष्य सिर्फ़ आ नहीं रहा, हम उसे बनते हुए देख रहे हैं। ऐसी ही अद्भुत कहानियों के लिए रूट मीडिया क्लाउड को सब्सक्राइब कीजिए!",
    },
]


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


async def edge_tts_fallback(text: str, out_mp3: Path):
    import edge_tts

    comm = edge_tts.Communicate(text, voice="hi-IN-MadhurNeural", rate="+10%", pitch="-4Hz")
    await comm.save(str(out_mp3))


def synthesize_segments(seg_dir: Path, use_modal: bool = True) -> list[dict]:
    seg_dir.mkdir(parents=True, exist_ok=True)
    modal_url = os.environ.get("MODAL_VOICE_URL", "").strip()
    modal_key = os.environ.get("MODAL_VOICE_API_KEY", "").strip()
    modal_ready = use_modal and bool(modal_url and modal_key)

    results = []
    for idx, seg in enumerate(SEGMENTS):
        raw_wav = seg_dir / f"{idx:02d}_{seg['id']}_raw.wav"
        clean_wav = seg_dir / f"{idx:02d}_{seg['id']}.wav"

        import time as _time
        for attempt in range(1, 4):
            try:
                if modal_ready:
                    print(f"[TTS-MODAL] ({idx+1}/{len(SEGMENTS)}) {seg['id']} (attempt {attempt})...")
                    wav_bytes = call_modal_clone(
                        url=modal_url,
                        api_key=modal_key,
                        text=seg["text"],
                        voice_name="default",
                        language_id="hi",
                        exaggeration=0.58,
                        cfg_weight=0.45,
                    )
                    raw_wav.write_bytes(wav_bytes)
                else:
                    print(f"[TTS-EDGE] ({idx+1}/{len(SEGMENTS)}) {seg['id']} (attempt {attempt})...")
                    tmp_mp3 = seg_dir / f"{idx:02d}_{seg['id']}.mp3"
                    asyncio.run(edge_tts_fallback(seg["text"], tmp_mp3))
                    subprocess.run(
                        ["ffmpeg", "-y", "-v", "error", "-i", str(tmp_mp3), "-ar", "24000", "-ac", "1", str(raw_wav)],
                        check=True,
                    )
                break
            except Exception as exc:
                if attempt == 3:
                    raise
                print(f"[TTS-RETRY] {seg['id']} failed ({exc}); retrying in 2s...")
                _time.sleep(2)

        # Trim edge silences and normalize to 24kHz mono WAV
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-v",
                "error",
                "-i",
                str(raw_wav),
                "-af",
                "silenceremove=start_periods=1:start_duration=0.04:start_threshold=-46dB,"
                "areverse,silenceremove=start_periods=1:start_duration=0.05:start_threshold=-46dB,areverse,"
                "atempo=1.05",
                "-ar",
                "24000",
                "-ac",
                "1",
                str(clean_wav),
            ],
            check=True,
        )
        dur = ffprobe_duration(clean_wav)
        results.append({**seg, "wav_path": str(clean_wav), "duration": dur})
    return results


def build_master_voice(seg_results: list[dict], audio_dir: Path) -> tuple[Path, list[dict]]:
    audio_dir.mkdir(parents=True, exist_ok=True)
    pause_wav = audio_dir / "pause_160ms.wav"
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            "anullsrc=r=24000:cl=mono",
            "-t",
            "0.16",
            str(pause_wav),
        ],
        check=True,
    )

    concat_list = audio_dir / "concat.txt"
    lines = []
    cursor = 0.25  # 250ms clean intro breath
    intro_wav = audio_dir / "intro_250ms.wav"
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            "anullsrc=r=24000:cl=mono",
            "-t",
            "0.25",
            str(intro_wav),
        ],
        check=True,
    )
    lines.append(f"file '{intro_wav}'")

    timeline_segs = []
    for i, seg in enumerate(seg_results):
        start = cursor
        end = start + seg["duration"]
        timeline_segs.append(
            {
                "id": seg["id"],
                "act": seg["act"],
                "visual": seg["visual"],
                "headline": seg["headline"],
                "sub": seg["sub"],
                "highlights": seg["highlights"],
                "text": seg["text"],
                "start": round(start, 3),
                "end": round(end, 3),
                "duration": round(seg["duration"], 3),
            }
        )
        lines.append(f"file '{seg['wav_path']}'")
        cursor = end
        if i < len(seg_results) - 1:
            lines.append(f"file '{pause_wav}'")
            cursor += 0.16

    outro_wav = audio_dir / "outro_600ms.wav"
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            "anullsrc=r=24000:cl=mono",
            "-t",
            "0.60",
            str(outro_wav),
        ],
        check=True,
    )
    lines.append(f"file '{outro_wav}'")

    concat_list.write_text("\n".join(lines) + "\n", encoding="utf-8")
    raw_joined = audio_dir / "voice_raw_joined.wav"
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_list),
            "-c",
            "copy",
            str(raw_joined),
        ],
        check=True,
    )

    mastered_voice = audio_dir / "voice_mastered.wav"
    master_broadcast_voice(raw_joined, mastered_voice, speed=1.0)
    return mastered_voice, timeline_segs


def extract_word_timings(mastered_voice: Path, timeline_segs: list[dict]) -> list[dict]:
    """Extract word timestamps via faster-whisper if installed, else clean proportional."""
    words_out = []
    try:
        from faster_whisper import WhisperModel

        print("[WHISPER] Extracting Hindi word timestamps with faster-whisper (small)...")
        model = WhisperModel("small", device="cpu", compute_type="int8")
        segments, _ = model.transcribe(
            str(mastered_voice),
            language="hi",
            word_timestamps=True,
            vad_filter=True,
        )
        all_highlights = {
            h.strip("।,.!?—-").lower()
            for s in timeline_segs
            for h in s["highlights"]
        }
        for s in segments:
            if not s.words:
                continue
            for w in s.words:
                clean = w.word.strip()
                if not clean:
                    continue
                is_hi = any(k in clean.lower() for k in all_highlights)
                words_out.append(
                    {
                        "word": clean,
                        "start": round(float(w.start), 3),
                        "end": round(float(w.end), 3),
                        "highlight": is_hi,
                    }
                )
        if len(words_out) >= 25:
            print(f"[WHISPER] Extracted {len(words_out)} word timestamps.")
            return words_out
    except Exception as exc:
        print(f"[WHISPER] Fallback to proportional word timing ({exc})")

    # Deterministic proportional timing aligned to exact segment audio boundaries
    words_out = []
    for seg in timeline_segs:
        tokens = [t for t in seg["text"].split() if t.strip()]
        if not tokens:
            continue
        weights = [max(2, len(re.sub(r"[।,.!?—-]", "", t))) for t in tokens]
        total_w = sum(weights)
        t_cur = seg["start"]
        span = max(0.2, seg["end"] - seg["start"])
        hi_set = {h.lower() for h in seg["highlights"]}
        for tok, w in zip(tokens, weights):
            w_dur = span * (w / total_w)
            is_hi = any(h in tok.lower() for h in hi_set)
            words_out.append(
                {
                    "word": tok,
                    "start": round(t_cur, 3),
                    "end": round(t_cur + w_dur, 3),
                    "highlight": is_hi,
                }
            )
            t_cur += w_dur
    return words_out


def synthesize_bgm_and_sfx(total_dur: float, timeline_segs: list[dict], audio_dir: Path) -> Path:
    """Synthesize clean subtle sci-fi ambient pulse BGM + tactile SFX."""
    sr = 48000
    n_samples = int((total_dur + 0.5) * sr)
    bgm_wav = audio_dir / "bgm_pad.wav"

    # Subtle pulsing ambient chord (C2-G2-D3-E3)
    freqs = [130.81, 196.00, 293.66, 329.63]
    buf = bytearray(n_samples * 2)
    for i in range(n_samples):
        t = i / sr
        pulse = 0.65 + 0.35 * math.sin(2.0 * math.pi * 1.9 * t)
        val = 0.0
        for idx, f in enumerate(freqs):
            val += math.sin(2.0 * math.pi * f * t + idx * 0.4) * (0.28 / (idx + 1))
        # Gentle fade-in and fade-out
        env = min(1.0, t / 1.2) * min(1.0, max(0.0, (total_dur - t) / 1.2))
        sample = max(-1.0, min(1.0, val * pulse * env * 0.22))
        struct.pack_into("<h", buf, i * 2, int(sample * 32767))

    with wave.open(str(bgm_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(buf)

    # Tactile click/pop/whoosh SFX track at every segment transition
    sfx_wav = audio_dir / "sfx_track.wav"
    sfx_buf = [0.0] * n_samples
    for seg in timeline_segs:
        t0 = seg["start"]
        idx0 = int(t0 * sr)
        # Soft tactile pop (40ms)
        for k in range(int(0.045 * sr)):
            pos = idx0 + k
            if 0 <= pos < n_samples:
                tk = k / sr
                env = math.exp(-tk * 85.0)
                freq = 720.0 - 420.0 * (tk / 0.045)
                sfx_buf[pos] += math.sin(2.0 * math.pi * freq * tk) * env * 0.28

    sfx_bytes = bytearray(n_samples * 2)
    for i, s in enumerate(sfx_buf):
        clamped = max(-1.0, min(1.0, s))
        struct.pack_into("<h", sfx_bytes, i * 2, int(clamped * 32767))
    with wave.open(str(sfx_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(sfx_bytes)

    return bgm_wav, sfx_wav


def mix_final_audio(voice_wav: Path, bgm_wav: Path, sfx_wav: Path, out_m4a: Path):
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-i",
            str(voice_wav),
            "-i",
            str(bgm_wav),
            "-i",
            str(sfx_wav),
            "-filter_complex",
            "[0:a]aresample=48000,asplit=2[v_main][v_sc];"
            "[1:a]aresample=48000,volume=0.35[bgm];"
            "[bgm][v_sc]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=260[bgm_duck];"
            "[2:a]aresample=48000,volume=0.45[sfx];"
            "[v_main][bgm_duck][sfx]amix=inputs=3:duration=longest:normalize=0,"
            "loudnorm=I=-14.0:LRA=7.0:TP=-1.5[out]",
            "-map",
            "[out]",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            str(out_m4a),
        ],
        check=True,
    )


def write_html(total_duration: float):
    html = f"""<!doctype html>
<html lang="hi">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=1080, initial-scale=1" />
  <title>GPT-Ada v7.3 Frost-Glass Reel</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@500;700;800&family=Poppins:wght@600;700;800&display=swap" rel="stylesheet" />
  <style>
    :root {{
      --bg-top: #EDF4FB;
      --bg-bot: #DCEAFB;
      --ink: #0F172A;
      --slate: #475569;
      --blue: #2563EB;
      --red: #EF4444;
      --green: #10B981;
      --gold: #F59E0B;
      --card-bg: rgba(255, 255, 255, 0.94);
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      width: 720px;
      height: 1280px;
      overflow: hidden;
      background: linear-gradient(165deg, var(--bg-top) 0%, var(--bg-bot) 100%);
      font-family: "Noto Sans Devanagari", "Poppins", system-ui, sans-serif;
      color: var(--ink);
    }}
    #stage {{
      position: relative;
      width: 720px;
      height: 1280px;
      overflow: hidden;
    }}
    .scaler {{
      position: relative;
      width: 1080px;
      height: 1920px;
      transform: scale(0.6666667);
      transform-origin: top left;
      perspective: 1100px;
    }}
    #bg-bubbles {{
      position: absolute;
      inset: 0;
      width: 1080px;
      height: 1920px;
      z-index: 1;
      pointer-events: none;
    }}
    .top-bar {{
      position: absolute;
      top: 54px;
      left: 64px;
      right: 64px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      z-index: 20;
    }}
    .brand-handle {{
      font-family: "Poppins", sans-serif;
      font-size: 28px;
      font-weight: 700;
      color: rgba(15, 23, 42, 0.58);
      letter-spacing: -0.02em;
    }}
    .act-pill {{
      background: rgba(255, 255, 255, 0.85);
      border: 1px solid rgba(37, 99, 235, 0.18);
      padding: 10px 22px;
      border-radius: 999px;
      font-family: "Poppins", sans-serif;
      font-size: 22px;
      font-weight: 700;
      color: var(--blue);
      box-shadow: 0 8px 20px rgba(15, 23, 42, 0.06);
    }}
    .progress-track {{
      position: absolute;
      top: 0;
      left: 0;
      width: 1080px;
      height: 8px;
      background: rgba(15, 23, 42, 0.08);
      z-index: 30;
    }}
    #progress-fill {{
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, var(--blue), #60A5FA);
    }}
    #hero-zone {{
      position: absolute;
      top: 170px;
      left: 90px;
      right: 90px;
      height: 1120px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      z-index: 10;
      transform-style: preserve-3d;
    }}
    .morph-card {{
      width: 840px;
      min-height: 840px;
      background: var(--card-bg);
      border-radius: 44px;
      border: 2px solid rgba(255, 255, 255, 0.9);
      box-shadow: 0 36px 80px rgba(15, 23, 42, 0.12), 0 8px 24px rgba(37, 99, 235, 0.08);
      padding: 58px 52px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
      text-align: center;
      transform-style: preserve-3d;
      position: relative;
      overflow: hidden;
    }}
    .card-kicker {{
      font-family: "Poppins", "Noto Sans Devanagari", sans-serif;
      font-size: 26px;
      font-weight: 700;
      color: var(--blue);
      letter-spacing: 0.06em;
      text-transform: uppercase;
      background: rgba(37, 99, 235, 0.09);
      padding: 10px 26px;
      border-radius: 999px;
    }}
    .card-title {{
      font-size: 62px;
      font-weight: 800;
      line-height: 1.18;
      color: var(--ink);
      margin-top: 18px;
    }}
    .card-sub {{
      font-size: 32px;
      font-weight: 600;
      color: var(--slate);
      margin-top: 10px;
    }}
    #visual-stage {{
      width: 100%;
      height: 440px;
      display: flex;
      align-items: center;
      justify-content: center;
      position: relative;
      margin-top: 18px;
    }}
    .pill-row {{
      display: flex;
      gap: 14px;
      flex-wrap: wrap;
      justify-content: center;
    }}
    .tag-pill {{
      background: #F1F5F9;
      border: 1px solid #CBD5E1;
      color: #334155;
      font-family: "Poppins", sans-serif;
      font-size: 22px;
      font-weight: 700;
      padding: 10px 20px;
      border-radius: 999px;
    }}
    .tag-pill.active {{
      background: #EFF6FF;
      border-color: #93C5FD;
      color: var(--blue);
    }}
    /* Dieter-Rams Split-Flap Counter */
    .split-flap {{
      display: flex;
      align-items: center;
      gap: 18px;
      background: #0F172A;
      color: #F8FAFC;
      padding: 36px 46px;
      border-radius: 28px;
      box-shadow: inset 0 4px 12px rgba(0, 0, 0, 0.45), 0 18px 36px rgba(15, 23, 42, 0.22);
      font-family: "Poppins", monospace;
      font-size: 82px;
      font-weight: 800;
    }}
    .savings-badge {{
      background: var(--red);
      color: #fff;
      font-family: "Poppins", sans-serif;
      font-size: 32px;
      font-weight: 800;
      padding: 10px 24px;
      border-radius: 16px;
      box-shadow: 0 10px 24px rgba(239, 68, 68, 0.35);
    }}
    /* 10x10 Chef / GPU Grid */
    .orb-grid {{
      display: grid;
      grid-template-columns: repeat(10, 1fr);
      gap: 9px;
      padding: 14px;
      background: #F8FAFC;
      border-radius: 24px;
      border: 2px solid #E2E8F0;
    }}
    .orb {{
      width: 28px;
      height: 28px;
      border-radius: 50%;
      background: radial-gradient(circle at 32% 32%, #CBD5E1, #94A3B8);
    }}
    .orb.lit {{
      background: radial-gradient(circle at 32% 32%, #60A5FA, #2563EB);
      box-shadow: 0 0 14px rgba(37, 99, 235, 0.55);
    }}
    .orb.gold {{
      background: radial-gradient(circle at 32% 32%, #FDE047, #F59E0B);
      box-shadow: 0 0 18px rgba(245, 158, 11, 0.65);
    }}
    /* 3D Exploded Chip Layers */
    .chip-stack {{
      position: relative;
      width: 440px;
      height: 340px;
      transform-style: preserve-3d;
      transform: rotateX(52deg) rotateZ(-26deg);
    }}
    .chip-layer {{
      position: absolute;
      inset: 0;
      border-radius: 28px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: "Poppins", sans-serif;
      font-size: 28px;
      font-weight: 800;
      color: #fff;
      box-shadow: 0 18px 34px rgba(15, 23, 42, 0.2);
    }}
    /* MacBook Terminal Preview */
    .mac-frame {{
      width: 680px;
      background: #0F172A;
      border-radius: 26px;
      border: 4px solid #334155;
      padding: 28px 32px;
      text-align: left;
      color: #E2E8F0;
      font-family: monospace;
      font-size: 24px;
      line-height: 1.55;
      box-shadow: 0 24px 48px rgba(15, 23, 42, 0.28);
    }}
    .mac-ok {{ color: #34D399; font-weight: 700; }}
    .mac-blue {{ color: #60A5FA; font-weight: 700; }}
    /* Subtitles (v7.3: zero dark box, blur-to-sharp Royal Blue highlight) */
    #caption-zone {{
      position: absolute;
      bottom: 185px;
      left: 72px;
      right: 72px;
      min-height: 220px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: center;
      align-content: center;
      gap: 12px 16px;
      z-index: 25;
      text-align: center;
    }}
    .cap-word {{
      font-size: 52px;
      font-weight: 800;
      line-height: 1.25;
      color: var(--ink);
      opacity: 0;
      filter: blur(6px);
      transform: translateY(10px) scale(0.95);
    }}
    .cap-word.hi {{
      color: var(--blue);
    }}
    .cap-word.spoken {{
      opacity: 1;
      filter: blur(0px);
      transform: translateY(0) scale(1);
    }}
    .strike-wrap {{
      position: relative;
      display: inline-block;
      color: #64748B;
    }}
    .strike-svg {{
      position: absolute;
      left: -8px;
      top: 56%;
      width: calc(100% + 16px);
      height: 18px;
      overflow: visible;
    }}
  </style>
</head>
<body>
  <div id="stage" class="clip" data-composition-id="gpt-ada-v7-3" data-width="720" data-height="1280" data-duration="{total_duration:.3f}">
    <div class="scaler">
      <div class="progress-track"><div id="progress-fill"></div></div>
      <canvas id="bg-bubbles" width="1080" height="1920"></canvas>
      <div class="top-bar">
        <div class="brand-handle">@sanskaroot</div>
        <div class="act-pill" id="act-badge">ACT 01 • HOOK</div>
      </div>
      <div id="hero-zone">
        <div class="morph-card" id="main-card">
          <div class="card-kicker" id="card-kicker">OPENAI VOYAGER</div>
          <div>
            <div class="card-title" id="card-title">GPT-Ada</div>
            <div class="card-sub" id="card-sub">AI Designing AI Hardware</div>
          </div>
          <div id="visual-stage"></div>
          <div class="pill-row" id="card-pills"></div>
        </div>
      </div>
      <div id="caption-zone"></div>
    </div>
  </div>
  <script src="node_modules/gsap/dist/gsap.min.js"></script>
  <script src="reel_engine.js"></script>
</body>
</html>
"""
    (ROOT / "index.html").write_text(html, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate-tts", action="store_true", help="Synthesize audio via Modal/Edge + mix")
    parser.add_argument("--no-modal", action="store_true", help="Force edge-tts fallback")
    parser.add_argument("--mock-timing", action="store_true", help="Generate offline mock timing for local lint/snapshot")
    args = parser.parse_args()

    audio_dir = ROOT / "assets" / "audio"
    seg_dir = audio_dir / "segments"

    if args.mock_timing:
        cursor = 0.25
        timeline_segs = []
        for seg in SEGMENTS:
            dur = round(max(3.2, len(seg["text"]) / 13.5), 3)
            timeline_segs.append({**seg, "start": round(cursor, 3), "end": round(cursor + dur, 3), "duration": dur})
            cursor += dur + 0.16
        total_dur = round(cursor + 0.60, 3)
        words = extract_word_timings(ROOT / "none.wav", timeline_segs)
        reel_data = {"total_duration": total_dur, "segments": timeline_segs, "words": words}
        (ROOT / "reel_data.json").write_text(json.dumps(reel_data, ensure_ascii=False, indent=2), encoding="utf-8")
    elif args.generate_tts or not (ROOT / "reel_data.json").exists():
        seg_results = synthesize_segments(seg_dir, use_modal=not args.no_modal)
        mastered_voice, timeline_segs = build_master_voice(seg_results, audio_dir)
        words = extract_word_timings(mastered_voice, timeline_segs)
        total_dur = ffprobe_duration(mastered_voice)
        bgm_wav, sfx_wav = synthesize_bgm_and_sfx(total_dur, timeline_segs, audio_dir)
        mixed_m4a = audio_dir / "gpt-ada-mixed.m4a"
        mix_final_audio(mastered_voice, bgm_wav, sfx_wav, mixed_m4a)

        reel_data = {
            "total_duration": round(total_dur, 3),
            "segments": timeline_segs,
            "words": words,
        }
        (ROOT / "reel_data.json").write_text(json.dumps(reel_data, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        reel_data = json.loads((ROOT / "reel_data.json").read_text(encoding="utf-8"))

    write_html(reel_data["total_duration"])
    print(f"[BUILD] Ready: duration={reel_data['total_duration']}s, segments={len(reel_data['segments'])}, words={len(reel_data['words'])}")


if __name__ == "__main__":
    main()
