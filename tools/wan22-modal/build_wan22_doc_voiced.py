#!/usr/bin/env python3
"""Generate Maya2 cloned Hindi voiceover + subtle ambient bed for the 1-min Wan 2.2 documentary,
upscale raw 352x640 -> 1080x1920 @ 30fps, and mux into a final broadcast-ready MP4.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parents[1]
VOICE_CLIENT_DIR = REPO_ROOT / "explainer-engine-v6" / "voice-clone-modal"
sys.path.insert(0, str(VOICE_CLIENT_DIR))

from clone_client import call_modal_clone, master_broadcast_voice  # noqa: E402

SCENES_NARRATION = [
    "प्रकृति का हर एक पत्ता, करोड़ों वर्षों के विज्ञान का एक जीवित चमत्कार है।",
    "एक अकेली पानी की बूंद में भी, जीवन को चलाने वाली पूरी ऊर्जा छिपी होती है।",
    "मिट्टी के अंधेरे से बाहर निकलता यह नन्हा अंकुर, उम्मीद की पहली किरण है।",
    "आज वैज्ञानिक इसी रहस्य को समझने के लिए, हर दिन नए प्रयोग कर रहे हैं।",
    "सूक्ष्म विज्ञान की एक-एक सटीक जांच, प्रकृति के गहरे नियम उजागर करती है।",
    "जब तापमान और ऊर्जा का संतुलन मिलता है, तभी जीवन की गति आगे बढ़ती है।",
    "हवा में तैरता यह सुनहरा पराग, नई फसलों और आने वाले कल की शुरुआत है।",
    "साफ़ पानी में फैलती ये नाज़ुक जड़ें, भविष्य की खेती का नया रास्ता दिखाती हैं।",
    "माइक्रोस्कोप के लेंस से देखने पर, एक अनदेखी दुनिया हमारे सामने खुल जाती है।",
    "घने जंगलों के ऊपर से आती धूप की किरणें, पूरी धरती को सांस लेने की ताकत देती हैं।",
    "प्रयोगशाला में तैयार हर नई खोज, इंसान और प्रकृति के रिश्ते को और मज़बूत करती है।",
    "क्योंकि अगर हम आज प्रकृति को समझें और बचाएं, तभी हमारा कल हरा-भरा रहेगा।",
]

SCENE_DURATION = 5.0  # 12 x 5.0s = 60.0s (raw video is ~60.7s)


def probe_duration(path: Path) -> float:
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(path),
    ]).decode().strip()
    return float(out)


def main() -> None:
    url = os.environ.get("MODAL_VOICE_URL", "").strip()
    api_key = os.environ.get("MODAL_VOICE_API_KEY", "").strip()
    if not url or not api_key:
        raise SystemExit("MODAL_VOICE_URL and MODAL_VOICE_API_KEY must be set.")

    raw_video = ROOT / "outputs" / "doc_1min_360p_to_1080p" / "wan22_doc_raw_352x640.mp4"
    if not raw_video.exists():
        raise SystemExit(f"Raw video missing: {raw_video}")

    video_dur = probe_duration(raw_video)
    out_dir = REPO_ROOT / "renders"
    out_dir.mkdir(parents=True, exist_ok=True)
    final_mp4 = out_dir / "wan22-doc-1min-voiced-1080x1920.mp4"

    with tempfile.TemporaryDirectory() as td:
        work = Path(td)
        timed_segs: list[Path] = []

        for idx, text in enumerate(SCENES_NARRATION):
            print(f"[tts] Scene {idx+1}/12: {text}", flush=True)
            wav_bytes = call_modal_clone(
                url=url,
                api_key=api_key,
                text=text,
                voice_name="default",
                language_id="hi",
                exaggeration=0.50,
                cfg_weight=0.50,
                temperature=0.65,
                seed=42,
            )
            raw_wav = work / f"raw_{idx+1:02d}.wav"
            raw_wav.write_bytes(wav_bytes)
            mastered = work / f"voice_{idx+1:02d}.wav"
            master_broadcast_voice(raw_wav, mastered, speed=1.08)

            dur = probe_duration(mastered)
            print(f"      duration={dur:.2f}s (slot={SCENE_DURATION:.2f}s)", flush=True)

            # Fit cleanly inside each 5.0s scene slot (slight speedup only if > 4.75s, else pad silence)
            slot_wav = work / f"slot_{idx+1:02d}.wav"
            max_speech = SCENE_DURATION - 0.25
            if dur > max_speech:
                ratio = min(dur / max_speech, 1.35)
                subprocess.run([
                    "ffmpeg", "-y", "-i", str(mastered),
                    "-af", f"atempo={ratio:.3f},apad=whole_dur={SCENE_DURATION}",
                    "-t", f"{SCENE_DURATION}",
                    "-ar", "48000", "-ac", "1", str(slot_wav),
                ], check=True)
            else:
                subprocess.run([
                    "ffmpeg", "-y", "-i", str(mastered),
                    "-af", f"apad=whole_dur={SCENE_DURATION}",
                    "-t", f"{SCENE_DURATION}",
                    "-ar", "48000", "-ac", "1", str(slot_wav),
                ], check=True)
            timed_segs.append(slot_wav)

        # Concatenate all 12 timed voice slots
        concat_txt = work / "audio_concat.txt"
        concat_txt.write_text("\n".join(f"file '{p}'" for p in timed_segs) + "\n")
        voice_track = work / "voice_full.wav"
        subprocess.run([
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-c:a", "pcm_s16le", str(voice_track),
        ], check=True)

        # Synthesize subtle warm cinematic ambient drone pad (no external copyrighted music needed)
        ambient_bed = work / "ambient.wav"
        subprocess.run([
            "ffmpeg", "-y",
            "-f", "lavfi",
            "-i", f"aevalsrc='0.14*sin(2*PI*110*t)+0.10*sin(2*PI*165*t)+0.06*sin(2*PI*220*t)*(0.7+0.3*sin(2*PI*0.18*t))':s=48000:d={video_dur:.2f}",
            "-af", f"lowpass=f=480,afade=t=in:d=1.5,afade=t=out:st={max(video_dur-2.0, 1.0):.2f}:d=2.0,volume=0.35",
            str(ambient_bed),
        ], check=True)

        # Mix voiceover + ducked ambient bed and normalize to -14 LUFS
        mixed_m4a = work / "mixed_audio.m4a"
        subprocess.run([
            "ffmpeg", "-y",
            "-i", str(voice_track),
            "-i", str(ambient_bed),
            "-filter_complex",
            "[0:a]volume=1.0,apad[v];[1:a]volume=0.45[bg];[v][bg]amix=inputs=2:duration=longest:dropout_transition=2,loudnorm=I=-14.0:LRA=4.5:TP=-1.2[aout]",
            "-map", "[aout]",
            "-t", f"{video_dur:.2f}",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            str(mixed_m4a),
        ], check=True)

        # Upscale raw 352x640 -> 1080x1920 @ 30fps and mux with mixed Hindi narration + ambient sound
        print("[render] Upscaling 352x640 -> 1080x1920 @ 30fps and muxing audio ...", flush=True)
        subprocess.run([
            "ffmpeg", "-y",
            "-i", str(raw_video),
            "-i", str(mixed_m4a),
            "-vf", "fps=30,scale=1080:1920:flags=lanczos,unsharp=3:3:0.35:3:3:0.0",
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-preset", "slow", "-crf", "18",
            "-pix_fmt", "yuv420p",
            "-c:a", "copy",
            "-shortest",
            "-movflags", "+faststart",
            str(final_mp4),
        ], check=True)

    probe = subprocess.check_output([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration,size",
        "-show_entries", "stream=codec_name,codec_type,width,height,r_frame_rate,sample_rate",
        "-of", "json", str(final_mp4),
    ]).decode()
    (out_dir / "wan22-doc-1min-voiced-ffprobe.json").write_text(probe)
    print(f"[DONE] {final_mp4} ({final_mp4.stat().st_size / (1024*1024):.2f} MB)", flush=True)
    print(probe, flush=True)


if __name__ == "__main__":
    main()
