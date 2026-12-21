#!/usr/bin/env python3
"""Build a sentence-safe 30-60s Shaurya Bhawan 2D motion short from the immutable Hindi narration."""
from __future__ import annotations
import argparse, hashlib, json, re, subprocess
from pathlib import Path

W, H, FPS = 1280, 720, 24
EXPECTED_SHA = "384ffb1ff5a24b1ae629c9abd18da1c7e188ecb8028b51fdfd806ac4dd4d5469"
KEYWORDS = ("शौर्य", "भवन", "सेना", "मुख्यालय", "दिल्ली", "कैंटोनमेंट")

def run(args):
    subprocess.run(args, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

def probe(path):
    return json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "format=duration,size:stream=codec_type,codec_name,width,height,avg_frame_rate,sample_rate,channels",
        "-of", "json", str(path)
    ], text=True))

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def choose_excerpt(segments):
    usable = [s for s in segments if s.get("text", "").strip() and float(s["end"]) > float(s["start"])]
    candidates = []
    for i, first in enumerate(usable):
        if i and not re.search(r"[।.!?][\"'”’)]*$", usable[i-1]["text"].strip()):
            continue
        for j in range(i, len(usable)):
            last = usable[j]
            duration = float(last["end"]) - float(first["start"])
            if duration > 60:
                break
            if duration < 30 or not re.search(r"[।.!?][\"'”’)]*$", last["text"].strip()):
                continue
            text = " ".join(x["text"].strip() for x in usable[i:j+1])
            hits = sum(1 for k in KEYWORDS if k in text)
            if hits == 0:
                continue
            score = abs(duration - 45.0) - hits * 2.0
            candidates.append((score, i, j, text, duration))
    if not candidates:
        raise RuntimeError("No complete-sentence Hindi narration excerpt between 30 and 60 seconds. No audio was altered.")
    _, i, j, text, duration = min(candidates, key=lambda x: x[0])
    return usable[i], usable[j], text, duration

def fmt_srt(t):
    ms = max(0, round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def make_srt(segments, start, end, out):
    entries = []
    for seg in segments:
        words = seg.get("words") or []
        if words:
            group = []
            for word in words:
                txt = (word.get("word") or "").strip()
                if not txt:
                    continue
                ws = float(word.get("start", seg["start"])) - start
                we = float(word.get("end", seg["end"])) - start
                if we <= 0 or ws >= end-start:
                    continue
                group.append((txt, max(0, ws), min(end-start, we)))
                if len(group) >= 6 or re.search(r"[।.!?]$", txt):
                    entries.append(group); group = []
            if group:
                entries.append(group)
        else:
            a, b = float(seg["start"])-start, float(seg["end"])-start
            if b > 0 and a < end-start:
                entries.append([(seg["text"].strip(), max(0,a), min(end-start,b))])
    lines = []
    for idx, group in enumerate(entries, 1):
        text = " ".join(x[0] for x in group).strip()
        a, b = group[0][1], group[-1][2]
        if text and b > a:
            lines += [str(idx), f"{fmt_srt(a)} --> {fmt_srt(b)}", text, ""]
    out.write_text("\n".join(lines), encoding="utf-8")

def font(path, size):
    return ImageFont.truetype(str(path), size=size, layout_engine=ImageFont.Layout.RAQM)

def centered(draw, text, y, f, fill, anchor="mm"):
    draw.text((W//2, y), text, font=f, fill=fill, anchor=anchor, language="hi")

def draw_scene(index, out, font_path, duration):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (W,H), (5,15,20))
    px = im.load()
    for y in range(H):
        t = y / H
        col = (int(7+10*t), int(23+14*t), int(26+10*t))
        for x in range(W):
            px[x,y] = col
    d = ImageDraw.Draw(im, "RGBA")
    gold=(220,178,91,255); green=(91,139,103,255); ivory=(246,239,218,255)
    muted=(170,190,177,255)
    d.rectangle((58,55,1222,665), outline=(194,157,82,100), width=2)
    d.text((92,82), "SANSKAROOT  /  SHAURYA BHAWAN", font=font(font_path,19), fill=gold, language="en")
    d.text((1188,82), f"{index+1:02d}/06", font=font(font_path,18), fill=muted, anchor="ra")
    if index == 0:
        for r in (185,145,105,65):
            d.ellipse((640-r,330-r,640+r,330+r), outline=gold if r%2 else green, width=4)
        for a in range(0,360,15):
            import math
            x1=640+math.cos(math.radians(a))*72; y1=330+math.sin(math.radians(a))*72
            x2=640+math.cos(math.radians(a))*180; y2=330+math.sin(math.radians(a))*180
            d.line((x1,y1,x2,y2), fill=(118,153,120,150), width=2)
        centered(d,"शौर्य भवन",560,font(font_path,66),ivory)
        centered(d,"भारतीय सेना के नए मुख्यालय की कहानी",620,font(font_path,27),muted)
    elif index == 1:
        d.ellipse((490,190,790,490), outline=gold, width=8)
        centered(d,"01",340,font(font_path,82),ivory)
        centered(d,"दिसंबर 2026",540,font(font_path,52),gold)
        centered(d,"सेना को समर्पित",610,font(font_path,30),muted)
    elif index == 2:
        d.rounded_rectangle((180,205,570,505), radius=28, outline=gold, width=5)
        d.rounded_rectangle((710,205,1100,505), radius=28, outline=green, width=5)
        centered(d,"40",300,font(font_path,100),ivory)
        centered(d,"एकड़ परिसर",420,font(font_path,34),gold)
        centered(d,"8",300,font(font_path,100),ivory)
        centered(d,"मंज़िला परिसर",420,font(font_path,34),green)
        centered(d,"दिल्ली कैंटोनमेंट",590,font(font_path,38),ivory)
    elif index == 3:
        d.polygon([(220,300),(520,190),(620,260),(320,390)], fill=(34,73,54,255), outline=gold)
        d.polygon([(660,260),(760,190),(1060,300),(960,390)], fill=(28,58,47,255), outline=gold)
        d.ellipse((520,265,760,505), outline=gold, width=8)
        for r in (90,60,30):
            d.ellipse((640-r,385-r,640+r,385+r), outline=green, width=3)
        centered(d,"पूर्व और पश्चिम विंग",570,font(font_path,42),ivory)
        centered(d,"अशोक चक्र से प्रेरित केंद्रीय वृत्त",625,font(font_path,25),muted)
    elif index == 4:
        for x,y,label in [(330,270,"ऊर्जा दक्षता"),(640,270,"नवीकरणीय ऊर्जा"),(950,270,"वर्षाजल")]:
            d.ellipse((x-88,y-88,x+88,y+88), outline=green, width=7)
            centered(d,"✓",y,font(font_path,64),gold)
            centered(d,label,y+145,font(font_path,26),ivory)
        centered(d,"स्मार्ट और हरित भवन",590,font(font_path,44),gold)
    else:
        for x,y in [(340,260),(500,210),(780,210),(940,260),(500,420),(780,420)]:
            d.ellipse((x-20,y-20,x+20,y+20), fill=gold)
            d.line((640,340,x,y), fill=(103,145,110,180), width=3)
        d.ellipse((540,240,740,440), outline=gold, width=7)
        centered(d,"लगभग 5,500",335,font(font_path,52),ivory)
        centered(d,"कर्मियों के लिए कार्यालय स्थान",520,font(font_path,32),gold)
        centered(d,"कई निदेशालय एक छत के नीचे",600,font(font_path,27),muted)
    im.save(out, quality=95)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--audio", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--font", default="/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf")
    ap.add_argument("--model", default="base")
    args=ap.parse_args()
    audio=Path(args.audio); out=Path(args.out); out.mkdir(parents=True,exist_ok=True)
    if audio.stat().st_size != 6494385 or sha(audio) != EXPECTED_SHA:
        raise RuntimeError("Immutable Shaurya source size/SHA mismatch; refusing to process.")
    if not Path(args.font).is_file():
        raise RuntimeError("Noto Sans Devanagari font missing.")
    from faster_whisper import WhisperModel
    model=WhisperModel(args.model, device="cpu", compute_type="int8")
    seg_iter, info=model.transcribe(str(audio), language="hi", beam_size=5, word_timestamps=True, vad_filter=True)
    segments=[]
    for s in seg_iter:
        segments.append({"start":float(s.start),"end":float(s.end),"text":s.text.strip(),
                         "words":[{"start":float(w.start),"end":float(w.end),"word":w.word}
                                  for w in (s.words or [])]})
    if not segments:
        raise RuntimeError("Hindi transcription returned no speech.")
    (out/"transcript.json").write_text(json.dumps({"language":info.language,"probability":info.language_probability,"segments":segments},ensure_ascii=False,indent=2),encoding="utf-8")
    first,last,selected,duration=choose_excerpt(segments)
    start=float(first["start"]); end=float(last["end"])
    run(["ffmpeg","-hide_banner","-y","-ss",f"{start:.3f}","-to",f"{end:.3f}","-i",str(audio),
         "-vn","-ar","48000","-ac","2","-c:a","pcm_s16le",str(out/"narration-excerpt.wav")])
    actual=float(probe(out/"narration-excerpt.wav")["format"]["duration"])
    if not 30 <= actual <= 60:
        raise RuntimeError(f"Selected narration excerpt outside 30-60s: {actual:.3f}s")
    (out/"selected-excerpt.txt").write_text(selected+"\n",encoding="utf-8")
    (out/"excerpt-selection.json").write_text(json.dumps({"start_seconds":start,"end_seconds":end,"duration_seconds":actual,"transcript":selected,"source_sha256":EXPECTED_SHA},ensure_ascii=False,indent=2),encoding="utf-8")
    make_srt(segments,start,end,out/"captions.srt")
    scenes=out/"scenes"; scenes.mkdir(exist_ok=True)
    frames=round(actual*FPS); per=frames//6; remainder=frames%6
    concat=[]
    for i in range(6):
        image=scenes/f"scene-{i+1:02d}.png"
        draw_scene(i,image,Path(args.font),actual/6)
        n=per+(1 if i<remainder else 0)
        clip=scenes/f"scene-{i+1:02d}.mp4"
        run(["ffmpeg","-hide_banner","-loglevel","error","-y","-loop","1","-i",str(image),
             "-vf",f"zoompan=z='min(zoom+0.00055,1.07)':d=1:s={W}x{H}:fps={FPS},format=yuv420p",
             "-frames:v",str(n),"-an","-c:v","libx264","-preset","veryfast","-crf","18",str(clip)])
        concat.append(clip)
    listing=out/"scenes.txt"
    listing.write_text("".join(f"file '{p.resolve()}'\n" for p in concat),encoding="utf-8")
    silent=out/"visual-track.mp4"
    run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","concat","-safe","0","-i",str(listing),
         "-c","copy",str(silent)])
    final=out/"shaurya-bhawan-45s-final.mp4"
    sub_filter=f"subtitles={out/'captions.srt'}:fontsdir=/usr/share/fonts/truetype/noto:force_style='FontName=Noto Sans Devanagari,FontSize=22,Outline=2,Shadow=1,MarginV=34'"
    run(["ffmpeg","-hide_banner","-y","-i",str(silent),"-i",str(out/"narration-excerpt.wav"),
         "-vf",sub_filter,"-map","0:v:0","-map","1:a:0","-c:v","libx264","-preset","veryfast","-crf","18",
         "-pix_fmt","yuv420p","-r",str(FPS),"-c:a","aac","-b:a","192k","-ar","48000",
         "-shortest","-movflags","+faststart",str(final)])
    p=probe(final); v=next(x for x in p["streams"] if x["codec_type"]=="video")
    a=next(x for x in p["streams"] if x["codec_type"]=="audio")
    from PIL import Image, ImageChops, ImageStat
    frame_dir=out/"qc-frames"; frame_dir.mkdir(exist_ok=True)
    samples=[]
    for label,at in (("start",0.5),("middle",float(p["format"]["duration"])/2),("end",max(0.5,float(p["format"]["duration"])-0.5))):
        fp=frame_dir/f"{label}.png"
        run(["ffmpeg","-hide_banner","-loglevel","error","-y","-ss",f"{at:.3f}","-i",str(final),"-frames:v","1",str(fp)])
        samples.append(Image.open(fp).convert("RGB"))
    variances=[sum(ImageStat.Stat(im).var)/3 for im in samples]
    differences=[sum(ImageStat.Stat(ImageChops.difference(samples[0],im)).mean)/3 for im in samples[1:]]
    audio_duration=float(probe(out/"narration-excerpt.wav")["format"]["duration"])
    video_duration=float(p["format"]["duration"])
    checks={
        "duration_30_to_60":30 <= video_duration <= 60,
        "resolution_1280x720":(v.get("width"),v.get("height"))==(W,H),
        "fps_24":v.get("avg_frame_rate")==f"{FPS}/1",
        "h264":v.get("codec_name")=="h264",
        "aac":a.get("codec_name")=="aac",
        "audio_present":True,
        "av_sync_duration_delta_under_250ms":abs(audio_duration-video_duration)<=0.25,
        "source_sha_verified":sha(audio)==EXPECTED_SHA,
        "excerpt_sentence_boundary":bool(re.search(r"[।.!?]$",selected.strip())),
        "review_frames_nonblank":all(x>8 for x in variances),
        "visible_motion_between_review_frames":all(x>0.25 for x in differences)
    }
    if not all(checks.values()):
        raise RuntimeError(f"Final QC failed: {checks}")
    report={"status":"PASS","job_id":"sya-shaurya-bhawan-45s-01","duration_seconds":float(p["format"]["duration"]),
            "video":v,"audio":a,"source_audio_sha256":EXPECTED_SHA,"output_sha256":sha(final),
            "excerpt_start_seconds":start,"excerpt_end_seconds":end,"excerpt_transcript":selected,"checks":checks,"frame_variance":variances,"frame_difference_mean":differences,"av_duration_delta_seconds":abs(audio_duration-video_duration)}
    (out/"final-qc.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False))

if __name__=="__main__":
    main()
