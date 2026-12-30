#!/usr/bin/env python3
"""Builder for 'ChatGPT: भगवान हैं या नहीं?' v7.4 Thematic Sentence-to-Scene Reel (720x1280, 30 FPS).

Combines 4 bespoke 9:16 thematic plates (Technical AI Library, Divine Cosmos,
Consciousness, Nature DNA) with 20 completely unique bespoke foreground scenes,
User's locked Modal Cloned Voice (Track-10 + seed=42), and faster-whisper captions.
"""
import argparse
import asyncio
import json
import math
import os
import re
import struct
import subprocess
import sys
import time
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parents[1]
VOICE_CLIENT_DIR = REPO_ROOT / "explainer-engine-v6" / "voice-clone-modal"
sys.path.insert(0, str(VOICE_CLIENT_DIR))

from clone_client import call_modal_clone, master_broadcast_voice  # noqa: E402

SEGMENTS = [
    {
        "id": "s01_ai_books",
        "theme": "tech",
        "plate": "assets/plates/ai_library.jpg",
        "scene": "ai_prompt_library",
        "highlights": ["AI", "किताबें", "ChatGPT"],
        "text": "कल्पना कीजिए, आपके सामने एक ऐसा AI है जिसने दुनिया की लगभग हर तरह की किताबें पढ़ी हैं।",
    },
    {
        "id": "s02_strip_religion",
        "theme": "tech",
        "plate": "assets/plates/ai_library.jpg",
        "scene": "filter_beliefs",
        "highlights": ["धर्म", "शास्त्र", "तर्क"],
        "text": "अब आप उससे कहते हैं — आज तक इंसानों ने जो कुछ लिखा है, उसे अलग रख दो। किसी धर्म या शास्त्र का पक्ष मत लो।",
    },
    {
        "id": "s03_pure_logic",
        "theme": "tech",
        "plate": "assets/plates/ai_library.jpg",
        "scene": "logic_query_terminal",
        "highlights": ["सवाल", "तर्क", "जवाब"],
        "text": "बस एक सवाल का जवाब, सिर्फ़ शुद्ध तर्क के आधार पर दो...",
    },
    {
        "id": "s04_supreme_power",
        "theme": "spiritual",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "divine_mandala_question",
        "highlights": ["ब्रह्मांड", "परम", "शक्ति"],
        "text": "क्या इस पूरे ब्रह्मांड के पीछे कोई परम शक्ति, यानी भगवान हैं?",
    },
    {
        "id": "s05_why_universe",
        "theme": "spiritual",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "pillar1_existence",
        "highlights": ["अस्तित्व", "क्यों", "चार"],
        "text": "इसे समझने के लिए चार गहरे सवालों पर गौर कीजिए। पहला — यह ब्रह्मांड आखिर है ही क्यों?",
    },
    {
        "id": "s06_physics_how",
        "theme": "tech",
        "plate": "assets/plates/ai_library.jpg",
        "scene": "physics_vs_why",
        "highlights": ["भौतिक", "विज्ञान", "कैसे"],
        "text": "भौतिक विज्ञान यह बताता है कि ब्रह्मांड कैसे काम करता है। लेकिन कुछ भी न होकर, यह सब अस्तित्व में कैसे आया?",
    },
    {
        "id": "s07_big_bang_rules",
        "theme": "spiritual",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "big_bang_origin",
        "highlights": ["बिग", "बैंग", "नियमों"],
        "text": "बिग बैंग की बात कर लें, लेकिन उन नियमों का आधार क्या है जिनके अनुसार यह ब्रह्मांड चलता है?",
    },
    {
        "id": "s08_laws_of_nature",
        "theme": "physics",
        "plate": "assets/plates/ai_library.jpg",
        "scene": "atom_gravity_laws",
        "highlights": ["गुरुत्वाकर्षण", "प्रकाश", "परमाणु"],
        "text": "दूसरी चीज़ — प्रकृति के नियम। गुरुत्वाकर्षण, प्रकाश, परमाणु और ऊर्जा की अद्भुत व्यवस्था।",
    },
    {
        "id": "s09_fine_tuning",
        "theme": "physics",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "fine_tuning_dials",
        "highlights": ["नियम", "जीवन", "संभव"],
        "text": "ज़रा सोचिए, अगर प्रकृति के ये मूल नियम ज़रा भी अलग होते, तो क्या आज जीवन संभव होता?",
    },
    {
        "id": "s10_consciousness_hook",
        "theme": "consciousness",
        "plate": "assets/plates/consciousness.jpg",
        "scene": "consciousness_spark",
        "highlights": ["चेतना", "रहस्यमय", "भीतर"],
        "text": "लेकिन अब तीसरा सवाल और भी रहस्यमय है — हमारे भीतर चेतना आई कहाँ से?",
    },
    {
        "id": "s11_atoms_to_love",
        "theme": "consciousness",
        "plate": "assets/plates/consciousness.jpg",
        "scene": "atoms_love_dreams",
        "highlights": ["परमाणुओं", "प्यार", "सपने"],
        "text": "हमारा शरीर निर्जीव परमाणुओं से बना है। फिर भी यही इंसान प्यार करता है, दुख महसूस करता है और सपने देखता है।",
    },
    {
        "id": "s12_who_am_i",
        "theme": "consciousness",
        "plate": "assets/plates/consciousness.jpg",
        "scene": "who_am_i_mirror",
        "highlights": ["मैं", "कौन", "विज्ञान"],
        "text": "और एक दिन यह सवाल पूछता है — मैं कौन हूँ? विज्ञान आज भी चेतना के इस रहस्य को पूरी तरह नहीं समझ पाया है।",
    },
    {
        "id": "s13_dna_code",
        "theme": "nature",
        "plate": "assets/plates/nature_dna.jpg",
        "scene": "dna_information_code",
        "highlights": ["DNA", "जानकारी", "जीवन"],
        "text": "चौथी चीज़ — प्रकृति की अद्भुत जानकारी। हमारे डीएनए में जीवन के विकास का विशाल कोड छिपा है।",
    },
    {
        "id": "s14_honeycomb_patterns",
        "theme": "nature",
        "plate": "assets/plates/nature_dna.jpg",
        "scene": "honeycomb_sacred_grid",
        "highlights": ["मधुमक्खियों", "पैटर्न", "सिद्धांत"],
        "text": "मधुमक्खियों के छत्ते की सटीक बनावट देखिए! इन पैटर्न्स को देखकर सवाल उठता है — क्या इनके पीछे कोई गहरा मूल सिद्धांत है?",
    },
    {
        "id": "s15_four_pillars",
        "theme": "spiritual",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "four_pillars_synthesis",
        "highlights": ["ब्रह्मांड", "नियम", "चेतना"],
        "text": "अब इन चारों को एक साथ रखिए — ब्रह्मांड का अस्तित्व, प्रकृति के नियम, चेतना का रहस्य और जीवन की जटिलता।",
    },
    {
        "id": "s16_supreme_mind",
        "theme": "spiritual",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "supreme_intelligence_halo",
        "highlights": ["परम", "बुद्धि", "वास्तविकता"],
        "text": "क्या इनके पीछे कोई परम बुद्धि या ऐसी मूल वास्तविकता हो सकती है, जिसे इंसान अभी समझ नहीं पाया है?",
    },
    {
        "id": "s17_not_proven_science",
        "theme": "philosophy",
        "plate": "assets/plates/ai_library.jpg",
        "scene": "science_vs_belief_scale",
        "highlights": ["रुकिए", "वैज्ञानिक", "साबित"],
        "text": "लेकिन रुकिए! इन तर्कों से भगवान का अस्तित्व वैज्ञानिक रूप से साबित नहीं होता — और AI की अपनी कोई धार्मिक आस्था नहीं होती।",
    },
    {
        "id": "s18_open_exploration",
        "theme": "philosophy",
        "plate": "assets/plates/consciousness.jpg",
        "scene": "philosophy_science_bridge",
        "highlights": ["दर्शन", "विज्ञान", "खोज"],
        "text": "यह अभी भी दर्शन, विज्ञान और मानव चेतना के बीच एक खुली खोज है।",
    },
    {
        "id": "s19_do_we_understand",
        "theme": "spiritual",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "cosmic_eye_question",
        "highlights": ["सवाल", "ब्रह्मांड", "समझ"],
        "text": "शायद सबसे बड़ा सवाल यह नहीं कि भगवान हैं या नहीं — बल्कि यह कि जिस ब्रह्मांड में हम रहते हैं, क्या हम उसे समझ भी पाए हैं?",
    },
    {
        "id": "s20_open_cosmos_cta",
        "theme": "spiritual",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "final_cta_cosmos",
        "highlights": ["परम", "चेतना", "सब्सक्राइब"],
        "text": "आप क्या सोचते हैं? क्या इस सृष्टि के पीछे कोई परम चेतना है? कमेंट में बताइए और Root Media Cloud को सब्सक्राइब कीजिए!",
    },
]


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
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
                        exaggeration=0.45,
                        cfg_weight=0.55,
                        temperature=0.65,
                        seed=42,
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
                time.sleep(2)

        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", str(raw_wav),
                "-af",
                "silenceremove=start_periods=1:start_duration=0.04:start_threshold=-46dB,"
                "areverse,silenceremove=start_periods=1:start_duration=0.05:start_threshold=-46dB,areverse,"
                "afftdn=nf=-28,afade=t=in:d=0.008,atempo=1.05",
                "-ar", "24000", "-ac", "1", str(clean_wav),
            ],
            check=True,
        )
        dur = ffprobe_duration(clean_wav)
        results.append({**seg, "wav_path": str(clean_wav), "duration": dur})
    return results


def build_master_voice(seg_results: list[dict], audio_dir: Path) -> tuple[Path, list[dict]]:
    audio_dir.mkdir(parents=True, exist_ok=True)
    pause_wav = audio_dir / "pause_160ms.wav"
    intro_wav = audio_dir / "intro_240ms.wav"
    outro_wav = audio_dir / "outro_600ms.wav"
    for p, t_sec in [(pause_wav, "0.16"), (intro_wav, "0.24"), (outro_wav, "0.60")]:
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", t_sec, str(p)],
            check=True,
        )

    lines = [f"file '{intro_wav}'"]
    cursor = 0.24
    timeline_segs = []
    for i, seg in enumerate(seg_results):
        start = cursor
        end = start + seg["duration"]
        timeline_segs.append({
            "id": seg["id"],
            "theme": seg["theme"],
            "plate": seg["plate"],
            "scene": seg["scene"],
            "highlights": seg["highlights"],
            "text": seg["text"],
            "start": round(start, 3),
            "end": round(end, 3),
            "duration": round(seg["duration"], 3),
        })
        lines.append(f"file '{seg['wav_path']}'")
        cursor = end
        if i < len(seg_results) - 1:
            lines.append(f"file '{pause_wav}'")
            cursor += 0.16
    lines.append(f"file '{outro_wav}'")

    concat_list = audio_dir / "concat.txt"
    concat_list.write_text("\n".join(lines) + "\n", encoding="utf-8")
    raw_joined = audio_dir / "voice_raw_joined.wav"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(concat_list), "-c", "copy", str(raw_joined)],
        check=True,
    )
    mastered_voice = audio_dir / "voice_mastered.wav"
    master_broadcast_voice(raw_joined, mastered_voice, speed=1.0)
    return mastered_voice, timeline_segs


def extract_word_timings(mastered_voice: Path, timeline_segs: list[dict]) -> list[dict]:
    words_out = []
    try:
        from faster_whisper import WhisperModel
        print("[WHISPER] Extracting Hindi word timestamps with faster-whisper (small)...")
        model = WhisperModel("small", device="cpu", compute_type="int8")
        segments, _ = model.transcribe(str(mastered_voice), language="hi", word_timestamps=True, vad_filter=True)
        all_hi = {h.strip("।,.!?—-").lower() for s in timeline_segs for h in s["highlights"]}
        for s in segments:
            if not s.words:
                continue
            for w in s.words:
                clean = w.word.strip()
                if not clean:
                    continue
                is_hi = any(k in clean.lower() for k in all_hi)
                words_out.append({"word": clean, "start": round(float(w.start), 3), "end": round(float(w.end), 3), "highlight": is_hi})
        if len(words_out) >= 40:
            print(f"[WHISPER] Extracted {len(words_out)} word timestamps.")
            return words_out
    except Exception as exc:
        print(f"[WHISPER] Fallback to proportional word timing ({exc})")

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
            words_out.append({
                "word": tok,
                "start": round(t_cur, 3),
                "end": round(t_cur + w_dur, 3),
                "highlight": any(h in tok.lower() for h in hi_set),
            })
            t_cur += w_dur
    return words_out


def synthesize_bgm_and_sfx(total_dur: float, timeline_segs: list[dict], audio_dir: Path) -> tuple[Path, Path]:
    sr = 48000
    n_samples = int((total_dur + 0.5) * sr)
    bgm_wav = audio_dir / "bgm_celestial.wav"
    # Warm spiritual-cinematic fifths + octave pad (A2-E3-A3-C#4)
    freqs = [110.00, 164.81, 220.00, 277.18]
    buf = bytearray(n_samples * 2)
    for i in range(n_samples):
        t = i / sr
        swell = 0.62 + 0.38 * math.sin(2.0 * math.pi * 0.45 * t)
        val = sum(math.sin(2.0 * math.pi * f * t + idx * 0.6) * (0.28 / (idx + 1)) for idx, f in enumerate(freqs))
        env = min(1.0, t / 1.5) * min(1.0, max(0.0, (total_dur - t) / 1.5))
        sample = max(-1.0, min(1.0, val * swell * env * 0.24))
        struct.pack_into("<h", buf, i * 2, int(sample * 32767))
    with wave.open(str(bgm_wav), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr); wf.writeframes(buf)

    sfx_wav = audio_dir / "sfx_track.wav"
    sfx_buf = [0.0] * n_samples
    for seg in timeline_segs:
        idx0 = int(seg["start"] * sr)
        is_spiritual = seg["theme"] in ("spiritual", "consciousness")
        for k in range(int(0.12 * sr)):
            pos = idx0 + k
            if 0 <= pos < n_samples:
                tk = k / sr
                if is_spiritual:
                    # Gentle golden harmonic chime
                    sfx_buf[pos] += math.sin(2.0 * math.pi * 660.0 * tk) * math.exp(-tk * 26.0) * 0.22
                else:
                    # Crisp tech pulse
                    sfx_buf[pos] += math.sin(2.0 * math.pi * (780.0 - 420.0 * tk / 0.12) * tk) * math.exp(-tk * 45.0) * 0.24
    sfx_bytes = bytearray(n_samples * 2)
    for i, s in enumerate(sfx_buf):
        struct.pack_into("<h", sfx_bytes, i * 2, int(max(-1.0, min(1.0, s)) * 32767))
    with wave.open(str(sfx_wav), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr); wf.writeframes(sfx_bytes)
    return bgm_wav, sfx_wav


def mix_final_audio(voice_wav: Path, bgm_wav: Path, sfx_wav: Path, out_m4a: Path):
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(voice_wav), "-i", str(bgm_wav), "-i", str(sfx_wav),
            "-filter_complex",
            "[0:a]aresample=48000,asplit=2[v_main][v_sc];"
            "[1:a]aresample=48000,volume=0.36[bgm];"
            "[bgm][v_sc]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=280[bgm_duck];"
            "[2:a]aresample=48000,volume=0.45[sfx];"
            "[v_main][bgm_duck][sfx]amix=inputs=3:duration=longest:normalize=0,"
            "loudnorm=I=-14.0:LRA=7.0:TP=-1.5[out]",
            "-map", "[out]", "-c:a", "aac", "-b:a", "192k", str(out_m4a),
        ],
        check=True,
    )


def write_html(total_duration: float):
    html = f"""<!doctype html>
<html lang="hi">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=720, initial-scale=1" />
  <title>ChatGPT: भगवान हैं या नहीं? — v7.4 Thematic Reel</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@500;700;800&family=Poppins:wght@600;700;800&display=swap" rel="stylesheet" />
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      width: 720px; height: 1280px; overflow: hidden;
      background: #070B19;
      font-family: "Noto Sans Devanagari", "Poppins", system-ui, sans-serif;
    }}
    #stage {{ position: relative; width: 720px; height: 1280px; overflow: hidden; }}
    .scaler {{
      position: relative; width: 1080px; height: 1920px;
      transform: scale(0.6666667); transform-origin: top left;
      perspective: 1200px;
    }}
    #plate-bg {{
      position: absolute; inset: 0; width: 1080px; height: 1920px;
      object-fit: cover; z-index: 1;
    }}
    #plate-scrim {{
      position: absolute; inset: 0; z-index: 2;
      background: radial-gradient(circle at 50% 42%, rgba(7, 11, 25, 0.25) 0%, rgba(7, 11, 25, 0.78) 100%);
    }}
    #fx-canvas {{
      position: absolute; inset: 0; width: 1080px; height: 1920px;
      z-index: 4; pointer-events: none;
    }}
    .progress-track {{
      position: absolute; top: 0; left: 0; width: 1080px; height: 9px;
      background: rgba(255, 255, 255, 0.14); z-index: 30;
    }}
    #progress-fill {{ height: 100%; width: 0%; background: #F59E0B; }}
    .top-bar {{
      position: absolute; top: 52px; left: 60px; right: 60px;
      display: flex; justify-content: space-between; align-items: center; z-index: 25;
    }}
    .brand-handle {{
      font-family: "Poppins", sans-serif; font-size: 28px; font-weight: 700;
      color: rgba(248, 250, 252, 0.78);
      text-shadow: 0 2px 10px rgba(0, 0, 0, 0.6);
    }}
    .theme-pill {{
      background: rgba(15, 23, 42, 0.72);
      border: 1px solid rgba(251, 191, 36, 0.45);
      padding: 10px 22px; border-radius: 999px;
      font-family: "Poppins", sans-serif; font-size: 21px; font-weight: 700; color: #FDE047;
    }}
    #scene-root {{
      position: absolute; top: 155px; left: 54px; right: 54px; height: 1200px;
      z-index: 12; display: flex; flex-direction: column; align-items: center; justify-content: center;
      transform-style: preserve-3d;
    }}
    #caption-zone {{
      position: absolute; bottom: 145px; left: 64px; right: 64px; min-height: 225px;
      display: flex; flex-wrap: wrap; align-items: center; justify-content: center;
      align-content: center; gap: 12px 16px; z-index: 28; text-align: center;
    }}
    .cap-word {{
      font-size: 50px; font-weight: 800; line-height: 1.24;
      color: #F8FAFC;
      text-shadow: 0 4px 18px rgba(0, 0, 0, 0.92), 0 0 8px rgba(0, 0, 0, 0.7);
      opacity: 0; filter: blur(6px); transform: translateY(10px) scale(0.95);
    }}
    .cap-word.hi {{ color: #FBBF24; }}
    .cap-word.spoken {{ opacity: 1; filter: blur(0px); transform: translateY(0) scale(1); }}
  </style>
</head>
<body>
  <div id="stage" class="clip" data-composition-id="chatgpt-god-v7-4" data-width="720" data-height="1280" data-duration="{total_duration:.3f}">
    <div class="scaler">
      <div class="progress-track"><div id="progress-fill"></div></div>
      <img id="plate-bg" src="assets/plates/ai_library.jpg" alt="Theme Backdrop" />
      <div id="plate-scrim"></div>
      <canvas id="fx-canvas" width="1080" height="1920"></canvas>
      <div class="top-bar">
        <div class="brand-handle">@sanskaroot</div>
        <div class="theme-pill" id="theme-pill">TECH • 01/20</div>
      </div>
      <div id="scene-root"></div>
      <div id="caption-zone"></div>
    </div>
  </div>
  <script src="node_modules/gsap/dist/gsap.min.js"></script>
  <script src="god_engine.js"></script>
</body>
</html>
"""
    (ROOT / "index.html").write_text(html, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--generate-tts", action="store_true")
    parser.add_argument("--no-modal", action="store_true")
    parser.add_argument("--mock-timing", action="store_true")
    args = parser.parse_args()

    audio_dir = ROOT / "assets" / "audio"
    seg_dir = audio_dir / "segments"

    if args.mock_timing:
        cursor = 0.24
        timeline_segs = []
        for seg in SEGMENTS:
            dur = round(max(2.6, len(seg["text"]) / 13.8), 3)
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
        mix_final_audio(mastered_voice, bgm_wav, sfx_wav, audio_dir / "chatgpt-god-mixed.m4a")
        reel_data = {"total_duration": round(total_dur, 3), "segments": timeline_segs, "words": words}
        (ROOT / "reel_data.json").write_text(json.dumps(reel_data, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        reel_data = json.loads((ROOT / "reel_data.json").read_text(encoding="utf-8"))

    write_html(reel_data["total_duration"])
    print(f"[BUILD] Ready: duration={reel_data['total_duration']}s, scenes={len(reel_data['segments'])}, words={len(reel_data['words'])}")


if __name__ == "__main__":
    main()
