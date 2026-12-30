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
        "id": "s01_hook_forget",
        "theme": "tech",
        "plate": "assets/plates/ai_library.jpg",
        "scene": "ai_prompt_library",
        "highlights": ["ChatGPT", "दुनिया", "भूल"],
        "text": "क्या हो अगर आप ChatGPT से कहें कि दुनिया में आज तक जो कुछ भी लिखा गया है, सब भूल जाओ!",
    },
    {
        "id": "s02_strip_religion",
        "theme": "tech",
        "plate": "assets/plates/ai_library.jpg",
        "scene": "filter_beliefs",
        "highlights": ["धर्म", "शास्त्र", "मान्यता"],
        "text": "किसी धर्म, किसी शास्त्र या किसी इंसान की मान्यता का सहारा मत लो।",
    },
    {
        "id": "s03_pure_logic",
        "theme": "tech",
        "plate": "assets/plates/ai_library.jpg",
        "scene": "logic_query_terminal",
        "highlights": ["बुद्धि", "तर्क", "भगवान"],
        "text": "बस अपनी बुद्धि और तर्क से सोचकर बताओ कि भगवान हैं या नहीं? तो आखिर ChatGPT क्या जवाब देगा?",
    },
    {
        "id": "s04_deep_question",
        "theme": "tech",
        "plate": "assets/plates/ai_library.jpg",
        "scene": "chatgpt_reply_card",
        "highlights": ["गहरा", "प्रमाण", "लॉजिक"],
        "text": "ChatGPT ने कहा — यह सवाल बहुत गहरा है। न आप शास्त्र का प्रमाण मांग रहे हैं, न रिसर्च का। तो आइए सिर्फ़ लॉजिक से सोचते हैं!",
    },
    {
        "id": "s05_pillar1_why",
        "theme": "spiritual",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "pillar1_existence",
        "highlights": ["चार", "दुनिया", "क्यों"],
        "text": "इस पर चार बातें सामने आती हैं। पहली बात — यह दुनिया आखिर है ही क्यों? अगर कुछ भी नहीं होता, तो क्या होता?",
    },
    {
        "id": "s06_big_bang_rules",
        "theme": "spiritual",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "big_bang_origin",
        "highlights": ["भौतिक", "बिग", "नियम"],
        "text": "भौतिक विज्ञान काम करने का तरीका बताता है। पर बिग बैंग के बाद भी सवाल है — वह व्यवस्था और नियम कहाँ से आए?",
    },
    {
        "id": "s07_kitchen_analogy",
        "theme": "philosophy",
        "plate": "assets/plates/kitchen_cosmos.jpg",
        "scene": "kitchen_analogy",
        "highlights": ["खाना", "रसोई", "कैसे"],
        "text": "एक उदाहरण समझिए। आप पूछें खाना कहाँ से आया, मैं कहूँ रसोई से। पर सवाल यह है कि वह रसोई आखिर बनी कैसे?",
    },
    {
        "id": "s08_root_source",
        "theme": "spiritual",
        "plate": "assets/plates/kitchen_cosmos.jpg",
        "scene": "divine_mandala_question",
        "highlights": ["मूल", "कारण", "स्रोत"],
        "text": "इसी तरह ब्रह्मांड की शुरुआत के बाद भी, इस पूरी व्यवस्था के पीछे किसी मूल कारण या मूल स्रोत का सवाल बाकी रहता है।",
    },
    {
        "id": "s09_laws_precision",
        "theme": "physics",
        "plate": "assets/plates/ai_library.jpg",
        "scene": "atom_gravity_laws",
        "highlights": ["गुरुत्वाकर्षण", "बिजली", "सटीक"],
        "text": "दूसरी बात — प्रकृति के नियम इतने सटीक क्यों हैं? गुरुत्वाकर्षण, बिजली, चुंबकत्व और परमाणु एक निश्चित तरीके से काम करते हैं।",
    },
    {
        "id": "s10_fine_tuning",
        "theme": "physics",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "fine_tuning_dials",
        "highlights": ["बदलाव", "जीवन", "संभव"],
        "text": "इनके मूल गुणों में थोड़ा भी बदलाव होता, तो शायद आज जैसा ब्रह्मांड और जीवन संभव ही नहीं होता!",
    },
    {
        "id": "s11_forest_watch",
        "theme": "nature",
        "plate": "assets/plates/forest_watch.jpg",
        "scene": "forest_watch_find",
        "highlights": ["जंगल", "घड़ी", "समय"],
        "text": "मान लीजिए आप जंगल में जा रहे हैं और वहाँ आपको एक घड़ी मिलती है, जो बिल्कुल सही समय बता रही है।",
    },
    {
        "id": "s12_watchmaker_logic",
        "theme": "philosophy",
        "plate": "assets/plates/forest_watch.jpg",
        "scene": "watchmaker_question",
        "highlights": ["बनाया", "ब्रह्मांड", "रचयिता"],
        "text": "क्या आप कहेंगे वह अपने आप बन गई? नहीं! यह ब्रह्मांड तो उस घड़ी से कहीं ज़्यादा जटिल है — तो क्या इसके पीछे कोई रचयिता है?",
    },
    {
        "id": "s13_consciousness_intro",
        "theme": "consciousness",
        "plate": "assets/plates/consciousness.jpg",
        "scene": "consciousness_spark",
        "highlights": ["चेतना", "रहस्य", "परमाणुओं"],
        "text": "तीसरी बात — चेतना का रहस्य। हमारा पूरा शरीर परमाणुओं से बना है।",
    },
    {
        "id": "s14_atom_no_feeling",
        "theme": "consciousness",
        "plate": "assets/plates/consciousness.jpg",
        "scene": "atoms_love_dreams",
        "highlights": ["परमाणु", "प्यार", "दुख"],
        "text": "एक परमाणु को न खुशी होती है, न दुख, न प्यार। पर यही मिलकर इंसान बनाते हैं, जो प्यार करता है और पूछता है भगवान हैं या नहीं!",
    },
    {
        "id": "s15_science_limits",
        "theme": "consciousness",
        "plate": "assets/plates/consciousness.jpg",
        "scene": "who_am_i_mirror",
        "highlights": ["निर्जीव", "चेतना", "गहरी"],
        "text": "निर्जीव परमाणुओं से चेतना कैसे जन्मी? विज्ञान लगातार शोध कर रहा है, पर क्या चेतना की प्रकृति हमारी समझ से ज़्यादा गहरी है?",
    },
    {
        "id": "s16_dna_3_billion",
        "theme": "nature",
        "plate": "assets/plates/nature_dna.jpg",
        "scene": "dna_information_code",
        "highlights": ["DNA", "तीन", "अरब"],
        "text": "चौथी बात — प्रकृति के अद्भुत पैटर्न। हमारे DNA में लगभग तीन अरब बेस पेयर और जीवन की विशाल जानकारी मौजूद है।",
    },
    {
        "id": "s17_honeycomb_hex",
        "theme": "nature",
        "plate": "assets/plates/nature_dna.jpg",
        "scene": "honeycomb_sacred_grid",
        "highlights": ["मधुमक्खी", "छह", "पैटर्न"],
        "text": "अब मधुमक्खी के छत्ते को देखिए — छह कोनों वाले खाने कितने व्यवस्थित हैं! इनके मूल नियमों पर जिज्ञासा आज भी बनी है।",
    },
    {
        "id": "s18_four_pillars",
        "theme": "spiritual",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "four_pillars_synthesis",
        "highlights": ["ब्रह्मांड", "नियम", "चेतना"],
        "text": "अब इन चारों को एक साथ रखिए — ब्रह्मांड का अस्तित्व, सटीक नियम, चेतना का रहस्य और जीवन की जटिलता।",
    },
    {
        "id": "s19_supreme_mind",
        "theme": "spiritual",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "supreme_intelligence_halo",
        "highlights": ["मूल", "बुद्धि", "परम"],
        "text": "क्या इन सबके पीछे कोई मूल बुद्धि, कोई परम चेतना हो सकती है, जिसे हम अभी पूरी तरह समझ नहीं पाए हैं?",
    },
    {
        "id": "s20_not_scientific_proof",
        "theme": "philosophy",
        "plate": "assets/plates/ai_library.jpg",
        "scene": "science_vs_belief_scale",
        "highlights": ["वैज्ञानिक", "साबित", "गहरी"],
        "text": "ChatGPT के इस तर्क का मतलब यह नहीं कि भगवान वैज्ञानिक रूप से साबित हो गए। पर ये सवाल गहरी सोच की तरफ़ जरूर ले जाते हैं।",
    },
    {
        "id": "s21_biggest_question",
        "theme": "spiritual",
        "plate": "assets/plates/divine_cosmos.jpg",
        "scene": "cosmic_eye_question",
        "highlights": ["सदियों", "वास्तविकता", "अंतिम"],
        "text": "क्या वही भगवान हैं जिनके बारे में हम सदियों से पूछते आए हैं? इसका अंतिम जवाब हमारे पास नहीं है।",
    },
    {
        "id": "s22_small_understanding",
        "theme": "consciousness",
        "plate": "assets/plates/consciousness.jpg",
        "scene": "small_understanding",
        "highlights": ["ब्रह्मांड", "बड़ा", "छोटी"],
        "text": "लेकिन एक बात ज़रूर है — ब्रह्मांड जितना बड़ा है, उसके बारे में हमारी समझ अभी उतनी ही छोटी है।",
    },
    {
        "id": "s23_cta_cosmos",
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
