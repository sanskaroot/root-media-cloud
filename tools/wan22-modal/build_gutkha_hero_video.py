"""Assemble all 36 Wan 2.2 hero-word clips (Howrah Bridge + Gutkha) into a final
1080x1920 @ 30fps voiced documentary preview synced to the canonical Maya2 voiceover.

Zero TTS regeneration: reuses `voice_mastered.mp3` (SHA-256 verified) and `voice_manifest.json`
from GitHub Release `howrah-bridge-3d-voice-v1`.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

BASE = Path(__file__).parent / "outputs" / "gutkha_hero_words_36_webp"
SUMMARY_PATH = BASE / "summary.json"
MANIFEST_PATH = BASE / "voice" / "voice_manifest.json"
VOICE_MP3 = BASE / "voice" / "voice_mastered.mp3"
WORK_DIR = BASE / "build_tmp"
OUT_MP4 = BASE / "howrah_bridge_hero_words_voiced_1080x1920.mp4"

FPS_OUT = 30
WIDTH_OUT = 1080
HEIGHT_OUT = 1920


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def render_slot(src_mp4: Path, target_dur: float, dst_mp4: Path) -> None:
    src_dur = probe_duration(src_mp4)
    ratio = target_dur / max(src_dur, 0.1)

    # Upscale cleanly per WAN22_MODAL_PRODUCTION_REGISTER.md
    scale_vf = f"scale={WIDTH_OUT}:{HEIGHT_OUT}:flags=lanczos,unsharp=3:3:0.35:3:3:0.0,fps={FPS_OUT},format=yuv420p"

    if ratio <= 1.0:
        # Trim smoothly to target duration
        cmd = [
            "ffmpeg", "-y", "-i", str(src_mp4),
            "-t", f"{target_dur:.4f}",
            "-vf", scale_vf,
            "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            str(dst_mp4),
        ]
    elif ratio <= 1.75:
        # Gentle slow-motion so motion stays silky smooth with zero jump
        cmd = [
            "ffmpeg", "-y", "-i", str(src_mp4),
            "-vf", f"setpts={ratio:.4f}*PTS,{scale_vf}",
            "-t", f"{target_dur:.4f}",
            "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            str(dst_mp4),
        ]
    else:
        # Seamless forward+reverse boomerang loop for longer slots (e.g. S07 / S10)
        # Slow down slightly (~1.15x) so it feels cinematic and calm, then ping-pong loop
        fc = (
            f"[0:v]setpts=1.15*PTS,split[fwd][rev_in];"
            f"[rev_in]reverse[rev];"
            f"[fwd][rev]concat=n=2:v=1:a=0,loop=loop=-1:size=32767:start=0,"
            f"{scale_vf}[outv]"
        )
        cmd = [
            "ffmpeg", "-y", "-i", str(src_mp4),
            "-filter_complex", fc,
            "-map", "[outv]",
            "-t", f"{target_dur:.4f}",
            "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            str(dst_mp4),
        ]

    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main() -> None:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    summary = json.loads(SUMMARY_PATH.read_text())
    manifest = json.loads(MANIFEST_PATH.read_text())

    voice_dur = probe_duration(VOICE_MP3)
    print(f"Canonical voice duration: {voice_dur:.3f}s")

    # Group clips by scene code (S01..S11)
    by_scene: dict[str, list[dict]] = {}
    for item in summary["items"]:
        by_scene.setdefault(item["scene"], []).append(item)

    # Scale segment durations slightly if sum differs by a fraction of a second from actual MP3 duration
    raw_total = sum(s["duration_seconds"] for s in manifest["segments"])
    dur_scale = voice_dur / raw_total

    slot_files: list[Path] = []
    idx = 0
    for seg in manifest["segments"]:
        sc_num = seg["scene"]
        sc_code = f"S{sc_num:02d}"
        sc_dur = seg["duration_seconds"] * dur_scale
        clips = by_scene.get(sc_code, [])
        if not clips:
            raise RuntimeError(f"No clips found for {sc_code}")

        per_clip = sc_dur / len(clips)
        print(f"{sc_code}: {len(clips)} clips x {per_clip:.2f}s = {sc_dur:.2f}s")
        for c in clips:
            idx += 1
            src = BASE / c["mp4_file"]
            dst = WORK_DIR / f"slot_{idx:02d}_{sc_code}_{c['slug']}.mp4"
            render_slot(src, per_clip, dst)
            slot_files.append(dst)

    # Concatenate all 36 aligned video slots
    concat_txt = WORK_DIR / "concat.txt"
    concat_txt.write_text("\n".join(f"file '{p.resolve()}'" for p in slot_files) + "\n")

    raw_video = WORK_DIR / "video_all_slots.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt),
            "-c:v", "copy", str(raw_video),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    # Final mux: keep canonical voice intact, encode H.264 high quality + AAC 192k + faststart
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-i", str(raw_video),
            "-i", str(VOICE_MP3),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
            "-shortest", "-movflags", "+faststart",
            str(OUT_MP4),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    final_dur = probe_duration(OUT_MP4)
    final_mb = OUT_MP4.stat().st_size / (1024 * 1024)
    print(f"DONE: {OUT_MP4}")
    print(f"Final duration: {final_dur:.2f}s | Size: {final_mb:.2f} MiB | Slots: {len(slot_files)}")


if __name__ == "__main__":
    main()
