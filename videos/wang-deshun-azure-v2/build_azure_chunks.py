#!/usr/bin/env python3
"""Wang Deshun Biography Short — Per-Sentence Chunked Azure v2 Builder.

Architecture (requested by user):
- Best male Hindi voice: Azure `hi-IN-MadhurNeural` (pitch -3%, rate +10%), auto-fallback to edge-tts.
- Louder Claude/King matched studio EQ (-13.0 LUFS, zero echo, zero beep).
- 1 sentence = 1 standalone 720x1280 30fps video clip (crisp real footage + subtle zoom + ASS Devanagari subtitles),
  then stitched together seamlessly for razor-sharp quality and 100% zero audio/video drift.
- Channel branding: Suraj Singh.
"""
import asyncio
import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
WORK = ROOT / "work"
CLIPS = WORK / "clips"
AUDIO = WORK / "audio"

VOICE = "hi-IN-MadhurNeural"
RATE = "+10%"
PITCH = "-3%"

# Full 21-scene script with matching visual source (raw cut or pexels stock) and short headline
SCENES = [
    ("s01", "raw:0",   "क्या अब बहुत देर हो चुकी है?", "क्या आपको भी लगता है कि अब बहुत देर हो चुकी है?"),
    ("s02", "raw:1",   "वांग देशुन • उम्र नहीं, जज़्बा", "तो मिलिए वांग देशुन से — एक ऐसे इंसान, जिन्होंने उम्र को कभी अपनी सीमा नहीं बनने दिया।"),
    ("s03", "raw:2",   "1936 • शेनयांग, चीन", "उनका जन्म 1936 में चीन के शेनयांग शहर में हुआ।"),
    ("s04", "raw:3",   "कठिन शुरुआत", "कम उम्र में उन्हें टिकट बेचने और मेहनत-मजदूरी जैसे काम करने पड़े।"),
    ("s05", "stock:study", "उम्र 44 • नई भाषा", "लेकिन 44 साल की उम्र में उन्होंने अंग्रेज़ी सीखना शुरू किया।"),
    ("s06", "stock:gym", "उम्र 50 • फिटनेस का जुनून", "50 की उम्र में जिम जाना शुरू किया और अपनी फिटनेस पर काम किया।"),
    ("s07", "stock:horse", "उम्र 65 • घुड़सवारी", "65 साल की उम्र में घुड़सवारी सीखी।"),
    ("s08", "stock:motorcycle", "उम्र 78 • मोटरसाइकिल", "78 साल की उम्र में मोटरसाइकिल चलाना सीखा।"),
    ("s09", "stock:runway", "उम्र 79 • फैशन रनवे", "और 79 साल की उम्र में पहली बार फैशन रनवे पर कदम रखा।"),
    ("s10", "raw:9",   "दुनिया हैरान रह गई!", "उनकी इस एंट्री ने पूरी दुनिया का ध्यान खींच लिया।"),
    ("s11", "raw:10",  "सपना अभी बाकी था", "लेकिन उनका सपना यहीं नहीं रुका — उन्हें आसमान में उड़ना था।"),
    ("s12", "stock:plane_takeoff", "उम्र 85 • फ्लाइंग ट्रेनिंग", "85 साल की उम्र में उन्होंने फ्लाइंग ट्रेनिंग पूरी करने की चुनौती ली।"),
    ("s13", "raw:12",  "2021 • पायलट लाइसेंस", "2021 में, 85 साल की उम्र में, उन्होंने पायलट लाइसेंस हासिल किया।"),
    ("s14", "stock:plane_takeoff", "आसमान में पहली उड़ान", "और उन्होंने हल्का विमान उड़ाकर अपना बचपन का सपना पूरा किया।"),
    ("s15", "raw:14",  "30 में हार?", "सोचिए, जहाँ कुछ लोग 30 की उम्र में ही हार मान लेते हैं..."),
    ("s16", "raw:15",  "उम्र सिर्फ़ एक बहाना", "वहीं उनकी कहानी बताती है कि उम्र अक्सर सिर्फ़ एक बहाना बन जाती है।"),
    ("s17", "stock:study", "44 में भाषा • 50 में शरीर", "आप 44 में नई भाषा सीख सकते हैं, 50 में शरीर मजबूत बना सकते हैं..."),
    ("s18", "stock:motorcycle", "65 • 78 • 79 — नया करियर", "65 में घुड़सवारी, 78 में बाइक और 79 में नया करियर शुरू कर सकते हैं।"),
    ("s19", "stock:plane_takeoff", "85 में भी उड़ान", "और 85 की उम्र में भी आसमान छूने का सपना पूरा कर सकते हैं।"),
    ("s20", "raw:19",  "मौका अभी बाकी है", "क्योंकि जब तक आप ज़िंदा हैं, तब तक शुरुआत करने का मौका बाकी है।"),
    ("s21", "raw:20",  "SUBSCRIBE • Suraj Singh", "इस कहानी को उस इंसान के साथ शेयर कीजिए, जिसे लगता है कि उसकी उम्र निकल चुकी है। ऐसे ही दमदार वीडियो के लिए सूरज सिंह चैनल को सब्सक्राइब करें।"),
]

# Claude + King matched EQ, louder (-13.0 LUFS), zero-echo, zero-beep
VOICE_EQ = (
    "silenceremove=start_periods=1:start_duration=0.04:start_threshold=-45dB,"
    "highpass=f=90,"
    "equalizer=f=220:t=q:w=1.2:g=-1.0,"
    "equalizer=f=380:t=q:w=1.1:g=-4.5,"
    "equalizer=f=2800:t=q:w=1.2:g=4.0,"
    "treble=g=2.0:f=6800:width_type=q:width=0.7,"
    "acompressor=threshold=-14dB:ratio=2.2:attack=8:release=100,"
    "loudnorm=I=-13.0:LRA=4.0:TP=-1.0,"
    "afade=t=in:d=0.012,areverse,afade=t=in:d=0.018,areverse"
)


def run(cmd):
    subprocess.run(cmd, check=True)


def get_dur(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        text=True,
    ).strip()
    return float(out)


def synth_azure(text: str, out_mp3: Path) -> bool:
    key = os.environ.get("AZURE_SPEECH_KEY", "").strip()
    region = os.environ.get("AZURE_SPEECH_REGION", "centralindia").strip() or "centralindia"
    if not key:
        return False
    ssml = (
        f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" '
        f'xml:lang="hi-IN"><voice name="{VOICE}">'
        f'<prosody rate="{RATE}" pitch="{PITCH}">{escape(text)}</prosody>'
        f'</voice></speak>'
    ).encode("utf-8")
    url = f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1"
    req = urllib.request.Request(
        url, data=ssml, method="POST",
        headers={
            "Ocp-Apim-Subscription-Key": key,
            "Content-Type": "application/ssml+xml",
            "X-Microsoft-OutputFormat": "audio-24khz-96kbitrate-mono-mp3",
            "User-Agent": "root-media-cloud-azure-v2",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            out_mp3.write_bytes(resp.read())
            return out_mp3.stat().st_size > 1000
    except Exception as exc:
        print(f"[AZURE-WARN] Falling back to edge-tts: {exc}")
        return False


async def synth_edge(text: str, out_mp3: Path):
    import edge_tts
    comm = edge_tts.Communicate(text, voice=VOICE, rate=RATE, pitch="-3Hz")
    await comm.save(str(out_mp3))


def make_voice(text: str, raw_mp3: Path, wav_out: Path):
    ok = synth_azure(text, raw_mp3)
    if not ok:
        asyncio.run(synth_edge(text, raw_mp3))
    run([
        "ffmpeg", "-y", "-v", "error", "-i", str(raw_mp3),
        "-af", VOICE_EQ, "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", str(wav_out)
    ])


def ass_time(t: float) -> str:
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def write_ass(path: Path, headline: str, text: str, dur: float):
    # Clean wrap text for 720px portrait readability
    words = text.split()
    lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= 26:
            cur = f"{cur} {w}".strip()
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    sub_body = r"\N".join(lines)
    content = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Brand,Noto Sans,22,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,2,0,1,2,2,8,40,40,48,1
Style: Headline,Noto Sans Devanagari,46,&H0044C8FF,&H0044C8FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,4,3,8,38,38,140,1
Style: Sub,Noto Sans Devanagari,38,&H00FFFFFF,&H00FFFFFF,&H00000000,&HA0000000,-1,0,0,0,100,100,0,0,1,4,3,2,42,42,160,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
Dialogue: 0,0:00:00.00,{ass_time(dur)},Brand,,0,0,0,,SURAJ SINGH
Dialogue: 1,0:00:00.00,{ass_time(dur)},Headline,,0,0,0,,{{\\fad(120,120)}}{headline}
Dialogue: 2,0:00:00.00,{ass_time(dur)},Sub,,0,0,0,,{{\\fad(100,100)}}{sub_body}
"""
    path.write_text(content, encoding="utf-8")


def resolve_source(spec: str, raw_cuts: list[Path], stock_dir: Path) -> Path:
    kind, val = spec.split(":", 1)
    if kind == "stock":
        p = stock_dir / f"{val}.mp4"
        if p.exists():
            return p
    idx = int(val) if val.isdigit() else 0
    if raw_cuts:
        return raw_cuts[idx % len(raw_cuts)]
    return next(stock_dir.glob("*.mp4"))


def main():
    CLIPS.mkdir(parents=True, exist_ok=True)
    AUDIO.mkdir(parents=True, exist_ok=True)
    stock_dir = ROOT / "assets" / "stock"
    raw_dir = ROOT / "assets" / "raw"
    raw_cuts = sorted((raw_dir / "cuts").glob("*.mp4")) if (raw_dir / "cuts").exists() else []
    print(f"[BUILD] Found {len(raw_cuts)} raw cuts and {len(list(stock_dir.glob('*.mp4')))} stock clips")

    seg_files = []
    for i, (sid, src_spec, headline, text) in enumerate(SCENES):
        raw_mp3 = AUDIO / f"{i:02d}_{sid}.mp3"
        wav_out = AUDIO / f"{i:02d}_{sid}.wav"
        ass_out = WORK / f"{i:02d}_{sid}.ass"
        seg_mp4 = CLIPS / f"{i:02d}_{sid}.mp4"

        print(f"[SCENE {i+1:02d}/{len(SCENES)}] {sid}: synthesizing voice...")
        make_voice(text, raw_mp3, wav_out)
        dur = get_dur(wav_out) + 0.10  # clean 100ms breathing room at end of each clip
        write_ass(ass_out, headline, text, dur)
        src_video = resolve_source(src_spec, raw_cuts, stock_dir)

        vf = (
            f"scale=720:1280:force_original_aspect_ratio=increase,"
            f"crop=720:1280,"
            f"eq=contrast=1.10:brightness=-0.04:saturation=1.15,"
            f"drawbox=x=0:y=0:w=720:h=290:color=black@0.42:t=fill,"
            f"drawbox=x=0:y=890:w=720:h=390:color=black@0.58:t=fill,"
            f"ass={ass_out.as_posix()}"
        )
        run([
            "ffmpeg", "-y", "-v", "error",
            "-stream_loop", "-1", "-i", str(src_video),
            "-i", str(wav_out),
            "-t", f"{dur:.3f}",
            "-vf", vf,
            "-af", f"apad=pad_dur=0.10",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
            "-pix_fmt", "yuv420p", "-r", "30",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1",
            "-shortest", str(seg_mp4),
        ])
        seg_files.append(seg_mp4)
        print(f"  -> {seg_mp4.name} ({dur:.2f}s) from {src_video.name}")

    concat_list = WORK / "concat_clips.txt"
    concat_list.write_text("\n".join(f"file '{p.resolve()}'" for p in seg_files) + "\n", encoding="utf-8")

    out_dir = ROOT / "renders"
    out_dir.mkdir(parents=True, exist_ok=True)
    final_mp4 = out_dir / "wang-deshun-azure-v2.mp4"
    run([
        "ffmpeg", "-y", "-v", "error",
        "-f", "concat", "-safe", "0", "-i", str(concat_list),
        "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-pix_fmt", "yuv420p", "-r", "30",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart",
        str(final_mp4),
    ])
    total = get_dur(final_mp4)
    print(f"[DONE] Final stitched video: {final_mp4} ({total:.2f}s, {final_mp4.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
