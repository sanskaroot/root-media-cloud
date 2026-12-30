#!/usr/bin/env python3
"""Builder for Meta Muse AI v7.4 Sentence-to-Scene Zero-Repeat Reel (720x1280, 30 FPS).

Follows Benchmark v7.4 (1 Sentence = 1 Unique Bespoke Scene) + Benchmark Voice v1.0
(User's Modal Cloned Voice sanskaroot-voice-v1) + faster-whisper word captions.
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

# 18 sentences — each maps 1:1 to a completely distinct bespoke visual scene
SEGMENTS = [
    {
        "id": "s01_wake_up",
        "mood": "dawn",
        "scene": "dawn_inbox",
        "highlights": ["सुबह", "ईमेल", "व्यवस्थित"],
        "text": "कल्पना कीजिए, आप सुबह उठते हैं और आपका ईमेल पहले से व्यवस्थित है!",
    },
    {
        "id": "s02_schedule_travel",
        "mood": "frost",
        "scene": "split_calendar_flight",
        "highlights": ["शेड्यूल", "यात्रा", "टिकट"],
        "text": "आज की मीटिंग का शेड्यूल तैयार है, और आपकी यात्रा के टिकट तक खोजे जा चुके हैं!",
    },
    {
        "id": "s03_not_you",
        "mood": "frost",
        "scene": "kinetic_not_you",
        "highlights": ["आपने", "AI", "खुद"],
        "text": "लेकिन सबसे हैरान करने वाली बात? ये काम आपने खुद नहीं किए, आपके AI ने किए!",
    },
    {
        "id": "s04_meet_muse",
        "mood": "indigo",
        "scene": "brand_meta_muse",
        "highlights": ["Meta", "Muse", "हकीकत"],
        "text": "मेटा अब इसी भविष्य को हकीकत बना रहा है, और इसका नाम है Meta Muse!",
    },
    {
        "id": "s05_chat_vs_agent",
        "mood": "frost",
        "scene": "duel_chat_vs_agent",
        "highlights": ["ChatGPT", "जवाब", "Muse"],
        "text": "अब तक ChatGPT सिर्फ़ जवाब देता था और काम हमें खुद करना पड़ता था। लेकिन Muse खुद काम करता है!",
    },
    {
        "id": "s06_delhi_plan",
        "mood": "sky",
        "scene": "travel_map_budget",
        "highlights": ["दिल्ली", "होटल", "बजट"],
        "text": "मान लीजिए आप कहते हैं — मुझे अगले महीने दिल्ली जाना है, अच्छे होटल और पूरा बजट तैयार करो!",
    },
    {
        "id": "s07_multi_site",
        "mood": "frost",
        "scene": "browser_tabs_cascade",
        "highlights": ["वेबसाइटों", "तुलना", "प्लान"],
        "text": "तो Muse अलग-अलग वेबसाइटों पर जाकर तुलना करता है और पूरा प्लान बना देता है!",
    },
    {
        "id": "s08_connectors",
        "mood": "mint",
        "scene": "bento_4_apps",
        "highlights": ["ईमेल", "कैलेंडर", "शॉपिंग"],
        "text": "आप इसे ईमेल, कैलेंडर, ऑनलाइन शॉपिंग और डॉक्यूमेंट्स जैसे काम भी दे सकते हैं!",
    },
    {
        "id": "s09_background",
        "mood": "midnight",
        "scene": "sleeping_phone_cloud",
        "highlights": ["बंद", "जारी", "काम"],
        "text": "और सबसे दिलचस्प बात — आपका फोन बंद होने पर भी इसका काम जारी रहता है!",
    },
    {
        "id": "s10_secure_vm",
        "mood": "midnight",
        "scene": "secure_vm_shield",
        "highlights": ["वर्चुअल", "Secure", "VM"],
        "text": "क्योंकि Meta ने इसके लिए एक वर्चुअल कंप्यूटर बनाया है — Muse Secure VM!",
    },
    {
        "id": "s11_virtual_browser",
        "mood": "sky",
        "scene": "os_browser_steps",
        "highlights": ["डिजिटल", "ब्राउज़र", "चरणों"],
        "text": "यानी आपके AI के पास खुद का डिजिटल कंप्यूटर और ब्राउज़र है, जहाँ वह कई चरणों वाले काम करता है!",
    },
    {
        "id": "s12_muse_spark",
        "mood": "indigo",
        "scene": "muse_spark_core",
        "highlights": ["मॉडल", "Muse", "Spark"],
        "text": "इसके पीछे काम करता है Meta का नया AI मॉडल — Muse Spark!",
    },
    {
        "id": "s13_privacy_pause",
        "mood": "amber",
        "scene": "privacy_warning_radar",
        "highlights": ["रुकिए", "निजी", "डेटा"],
        "text": "लेकिन रुकिए! अगर AI को आपके ईमेल, कैलेंडर और निजी डेटा तक पहुंच मिल जाए...",
    },
    {
        "id": "s14_privacy_question",
        "mood": "crimson",
        "scene": "giant_privacy_lock",
        "highlights": ["प्राइवेसी", "क्या"],
        "text": "तो आपकी प्राइवेसी का क्या होगा?",
    },
    {
        "id": "s15_permission_gates",
        "mood": "mint",
        "scene": "permission_toggles",
        "highlights": ["यूज़र", "परमिशन", "पहुंच"],
        "text": "Meta का कहना है कि यूज़र खुद तय कर सकता है कि किस ऐप की कितनी पहुंच मिलेगी!",
    },
    {
        "id": "s16_risk_balance",
        "mood": "amber",
        "scene": "power_vs_control_scale",
        "highlights": ["ताक़तवर", "सुरक्षा", "ज़रूरी"],
        "text": "क्योंकि AI जितना ताक़तवर होगा, उसकी सुरक्षा और परमिशन समझना उतना ही ज़रूरी होगा!",
    },
    {
        "id": "s17_big_question",
        "mood": "indigo",
        "scene": "human_vs_ai_faceoff",
        "highlights": ["इंसान", "AI", "सवाल"],
        "text": "असली सवाल यह है — आने वाले समय में इंसान काम करेगा, या AI इंसान के लिए?",
    },
    {
        "id": "s18_cta",
        "mood": "frost",
        "scene": "end_card_subscribe",
        "highlights": ["Suraj", "सब्सक्राइब", "iOS"],
        "text": "भारत में Muse अभी iOS पर उपलब्ध है। ऐसी ही टेक कहानियों के लिए Suraj Singh को सब्सक्राइब कीजिए!",
    },
]


def ffprobe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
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
                "afftdn=nf=-28,afade=t=in:d=0.008,atempo=1.08",
                "-ar", "24000", "-ac", "1", str(clean_wav),
            ],
            check=True,
        )
        dur = ffprobe_duration(clean_wav)
        results.append({**seg, "wav_path": str(clean_wav), "duration": dur})
    return results


def build_master_voice(seg_results: list[dict], audio_dir: Path) -> tuple[Path, list[dict]]:
    audio_dir.mkdir(parents=True, exist_ok=True)
    pause_wav = audio_dir / "pause_150ms.wav"
    intro_wav = audio_dir / "intro_220ms.wav"
    outro_wav = audio_dir / "outro_550ms.wav"
    for p, t_sec in [(pause_wav, "0.15"), (intro_wav, "0.22"), (outro_wav, "0.55")]:
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", t_sec, str(p)],
            check=True,
        )

    lines = [f"file '{intro_wav}'"]
    cursor = 0.22
    timeline_segs = []
    for i, seg in enumerate(seg_results):
        start = cursor
        end = start + seg["duration"]
        timeline_segs.append({
            "id": seg["id"],
            "mood": seg["mood"],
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
            cursor += 0.15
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
        if len(words_out) >= 30:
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
    import random
    sr = 48000
    n_samples = int((total_dur + 0.5) * sr)
    bgm_wav = audio_dir / "bgm_pad.wav"
    freqs = [146.83, 220.00]
    buf = bytearray(n_samples * 2)
    for i in range(n_samples):
        t = i / sr
        pulse = 0.70 + 0.30 * math.sin(2.0 * math.pi * 1.4 * t)
        val = sum(math.sin(2.0 * math.pi * f * t + idx * 0.5) * (0.30 / (idx + 1)) for idx, f in enumerate(freqs))
        env = min(1.0, t / 1.0) * min(1.0, max(0.0, (total_dur - t) / 1.0))
        sample = max(-1.0, min(1.0, val * pulse * env * 0.18))
        struct.pack_into("<h", buf, i * 2, int(sample * 32767))
    with wave.open(str(bgm_wav), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr); wf.writeframes(buf)

    sfx_wav = audio_dir / "sfx_track.wav"
    sfx_buf = [0.0] * n_samples
    rng = random.Random(42)
    prev_mood = None
    for seg in timeline_segs:
        if seg["mood"] == prev_mood:
            continue
        prev_mood = seg["mood"]
        if seg["start"] < 0.5:
            continue
        idx0 = int(max(0, (seg["start"] - 0.12)) * sr)
        dur_s = int(0.18 * sr)
        lp = 0.0
        for k in range(dur_s):
            pos = idx0 + k
            if 0 <= pos < n_samples:
                tk = k / dur_s
                lp = lp * 0.88 + rng.uniform(-1.0, 1.0) * 0.12
                sfx_buf[pos] += lp * math.sin(math.pi * tk) * 0.14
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
            "[1:a]aresample=48000,lowpass=f=500,volume=0.22[bgm];"
            "[bgm][v_sc]sidechaincompress=threshold=0.015:ratio=8:attack=10:release=180[bgm_duck];"
            "[2:a]aresample=48000,lowpass=f=1200,volume=0.28[sfx];"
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
  <title>Meta Muse AI — v7.4 Sentence-to-Scene Reel</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@500;700;800&family=Poppins:wght@600;700;800&display=swap" rel="stylesheet" />
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html, body {{
      width: 720px;
      height: 1280px;
      overflow: hidden;
      font-family: "Noto Sans Devanagari", "Poppins", system-ui, sans-serif;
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
      perspective: 1200px;
    }}
    #bg-canvas {{
      position: absolute;
      inset: 0;
      width: 1080px;
      height: 1920px;
      z-index: 1;
    }}
    .progress-track {{
      position: absolute;
      top: 0; left: 0; width: 1080px; height: 9px;
      background: rgba(15, 23, 42, 0.12);
      z-index: 30;
    }}
    #progress-fill {{ height: 100%; width: 0%; background: #2563EB; }}
    .top-bar {{
      position: absolute;
      top: 52px; left: 60px; right: 60px;
      display: flex; justify-content: space-between; align-items: center;
      z-index: 25;
    }}
    .brand-handle {{
      font-family: "Poppins", sans-serif;
      font-size: 28px; font-weight: 700;
      color: rgba(15, 23, 42, 0.62);
    }}
    .scene-pill {{
      background: rgba(255, 255, 255, 0.88);
      border: 1px solid rgba(37, 99, 235, 0.22);
      padding: 10px 22px; border-radius: 999px;
      font-family: "Poppins", sans-serif;
      font-size: 21px; font-weight: 700; color: #2563EB;
    }}
    #scene-root {{
      position: absolute;
      top: 155px; left: 60px; right: 60px; height: 1210px;
      z-index: 12;
      display: flex; flex-direction: column; align-items: center; justify-content: center;
      transform-style: preserve-3d;
    }}
    #caption-zone {{
      position: absolute;
      bottom: 150px; left: 68px; right: 68px; min-height: 220px;
      display: flex; flex-wrap: wrap; align-items: center; justify-content: center;
      align-content: center; gap: 12px 16px;
      z-index: 28; text-align: center;
    }}
    .cap-word {{
      font-size: 50px; font-weight: 800; line-height: 1.24;
      color: #0F172A; opacity: 0; filter: blur(6px);
      transform: translateY(10px) scale(0.95);
    }}
    .cap-word.hi {{ color: #2563EB; }}
    .cap-word.spoken {{ opacity: 1; filter: blur(0px); transform: translateY(0) scale(1); }}
  </style>
</head>
<body>
  <div id="stage" class="clip" data-composition-id="meta-muse-v7-4" data-width="720" data-height="1280" data-duration="{total_duration:.3f}">
    <div class="scaler">
      <div class="progress-track"><div id="progress-fill"></div></div>
      <canvas id="bg-canvas" width="1080" height="1920"></canvas>
      <div class="top-bar">
        <div class="brand-handle" id="brand-handle">@sanskaroot</div>
        <div class="scene-pill" id="scene-pill">SCENE 01 / 18</div>
      </div>
      <div id="scene-root"></div>
      <div id="caption-zone"></div>
    </div>
  </div>
  <script src="node_modules/gsap/dist/gsap.min.js"></script>
  <script src="muse_engine.js"></script>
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
        cursor = 0.22
        timeline_segs = []
        for seg in SEGMENTS:
            dur = round(max(2.6, len(seg["text"]) / 14.0), 3)
            timeline_segs.append({**seg, "start": round(cursor, 3), "end": round(cursor + dur, 3), "duration": dur})
            cursor += dur + 0.15
        total_dur = round(cursor + 0.55, 3)
        words = extract_word_timings(ROOT / "none.wav", timeline_segs)
        reel_data = {"total_duration": total_dur, "segments": timeline_segs, "words": words}
        (ROOT / "reel_data.json").write_text(json.dumps(reel_data, ensure_ascii=False, indent=2), encoding="utf-8")
    elif args.generate_tts or not (ROOT / "reel_data.json").exists():
        seg_results = synthesize_segments(seg_dir, use_modal=not args.no_modal)
        mastered_voice, timeline_segs = build_master_voice(seg_results, audio_dir)
        words = extract_word_timings(mastered_voice, timeline_segs)
        total_dur = ffprobe_duration(mastered_voice)
        bgm_wav, sfx_wav = synthesize_bgm_and_sfx(total_dur, timeline_segs, audio_dir)
        mix_final_audio(mastered_voice, bgm_wav, sfx_wav, audio_dir / "meta-muse-mixed.m4a")
        reel_data = {"total_duration": round(total_dur, 3), "segments": timeline_segs, "words": words}
        (ROOT / "reel_data.json").write_text(json.dumps(reel_data, ensure_ascii=False, indent=2), encoding="utf-8")
    else:
        reel_data = json.loads((ROOT / "reel_data.json").read_text(encoding="utf-8"))

    write_html(reel_data["total_duration"])
    print(f"[BUILD] Ready: duration={reel_data['total_duration']}s, scenes={len(reel_data['segments'])}, words={len(reel_data['words'])}")


if __name__ == "__main__":
    main()
