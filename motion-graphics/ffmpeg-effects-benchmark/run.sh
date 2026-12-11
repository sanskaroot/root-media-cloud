#!/usr/bin/env bash
set -Eeuo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
ASSET_DIR="$ROOT_DIR/motion-graphics/ffmpeg-effects-benchmark/assets"
OUT_DIR="$ROOT_DIR/output/ffmpeg-effects-benchmark"
mkdir -p "$OUT_DIR/frames"
cd "$ROOT_DIR"

ffmpeg -version > "$OUT_DIR/ffmpeg-version.txt" 2>&1
dpkg-query -W -f='${Version}\\n' ffmpeg > "$OUT_DIR/ffmpeg-package-version.txt"
ffprobe -version > "$OUT_DIR/ffprobe-version.txt" 2>&1
ffmpeg -buildconf > "$OUT_DIR/ffmpeg-buildconf.txt" 2>&1
ffmpeg -filters > "$OUT_DIR/ffmpeg-filters.txt" 2>&1
ffmpeg -h filter=drawtext > "$OUT_DIR/drawtext-help.txt" 2>&1
ffmpeg -L > "$OUT_DIR/ffmpeg-license.txt" 2>&1

for filter_name in zoompan xfade drawtext overlay; do
  if ! grep -q "$filter_name" "$OUT_DIR/ffmpeg-filters.txt"; then
    echo "Required FFmpeg filter missing: $filter_name" | tee -a "$OUT_DIR/blockers.txt"
    exit 2
  fi
done

command -v fc-match >/dev/null 2>&1 || {
  echo "fontconfig/fc-match unavailable" | tee "$OUT_DIR/blockers.txt"
  exit 3
}
FONT_DEV="$(fc-match -f '%{file}' 'Noto Sans Devanagari')"
FONT_LATIN="$(fc-match -f '%{file}' 'DejaVu Sans')"
test -f "$FONT_DEV"
test -f "$FONT_LATIN"

if grep -q 'text_shaping' "$OUT_DIR/drawtext-help.txt"; then
  SHAPING_FLAG=':text_shaping=1'
  SHAPING_STATUS='option_available'
else
  SHAPING_FLAG=''
  SHAPING_STATUS='option_not_exposed_by_this_build'
fi

printf 'Noto Sans Devanagari|%s\nDejaVu Sans|%s\ndrawtext text_shaping: %s\n' "$FONT_DEV" "$FONT_LATIN" "$SHAPING_STATUS" > "$OUT_DIR/font-report.txt"

OUTPUT="$OUT_DIR/ffmpeg-effects-benchmark.mp4"
HINDI_TEXT="$ASSET_DIR/hindi-sample.txt"
START_EPOCH="$(date +%s)"

FILTER_COMPLEX="[0:v]zoompan=z='min(zoom+0.0015,1.12)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1280x720:fps=24,format=yuv420p,drawtext=fontfile='${FONT_DEV}':textfile='${HINDI_TEXT}':fontsize=52:fontcolor=white:box=1:boxcolor=black@0.45:boxborderw=18:x=(w-text_w)/2:y=76${SHAPING_FLAG},settb=AVTB,setpts=PTS-STARTPTS[v0];[1:v]format=yuv420p,drawtext=fontfile='${FONT_LATIN}':text='SCENE TWO':fontsize=44:fontcolor=white:box=1:boxcolor=black@0.4:boxborderw=14:x=(w-text_w)/2:y=76,settb=AVTB,setpts=PTS-STARTPTS[v1];[2:v]format=yuv420p,drawtext=fontfile='${FONT_LATIN}':text='SCENE THREE':fontsize=44:fontcolor=white:box=1:boxcolor=black@0.4:boxborderw=14:x=(w-text_w)/2:y=76,settb=AVTB,setpts=PTS-STARTPTS[v2];[v0][v1]xfade=transition=fade:duration=0.7:offset=3.3[v01];[v01][v2]xfade=transition=wipeleft:duration=0.7:offset=6.6[vmain];[3:v]format=rgba[ov];[vmain][ov]overlay=x=W-w-36:y=H-h-36:shortest=1,format=yuv420p[outv]"

printf '%s\n' "ffmpeg -filter_complex <zoompan + xfade + drawtext + overlay> -map [outv] -an -c:v libx264 -preset ultrafast -crf 20 -pix_fmt yuv420p -r 24 $OUTPUT" > "$OUT_DIR/render-command.txt"
printf 'FFmpeg filter graph:\n%s\n' "$FILTER_COMPLEX" >> "$OUT_DIR/render-command.txt"

set +e
ffmpeg -hide_banner -y \
  -filter_complex_threads 1 \
  -f lavfi -i "testsrc2=size=1280x720:rate=24:duration=4" \
  -f lavfi -i "testsrc2=size=1280x720:rate=24:duration=4,hue=h=70" \
  -f lavfi -i "testsrc2=size=1280x720:rate=24:duration=4,hue=h=150" \
  -f lavfi -i "color=c=black@0.0:s=360x96:r=24:d=10.6,format=rgba,drawbox=x=0:y=0:w=iw:h=ih:color=black@0.48:t=fill,drawtext=fontfile='${FONT_LATIN}':text='SANSKAROOT':fontsize=28:fontcolor=white:x=24:y=30" \
  -filter_complex "$FILTER_COMPLEX" \
  -map "[outv]" -an -t 10.6 -c:v libx264 -preset ultrafast -crf 20 \
  -pix_fmt yuv420p -r 24 -movflags +faststart "$OUTPUT" \
  2>&1 | tee "$OUT_DIR/render.log"
RENDER_EXIT=${PIPESTATUS[0]}
set -e
if [ "$RENDER_EXIT" -ne 0 ]; then
  echo "FFmpeg render failed with exit code $RENDER_EXIT" | tee "$OUT_DIR/blockers.txt"
  exit "$RENDER_EXIT"
fi

END_EPOCH="$(date +%s)"
RENDER_SECONDS="$((END_EPOCH - START_EPOCH))"
printf '%s\n' "$RENDER_SECONDS" > "$OUT_DIR/render-seconds.txt"

ffprobe -v error -show_format -show_streams -of json "$OUTPUT" > "$OUT_DIR/ffprobe.json"
ffmpeg -hide_banner -i "$OUTPUT" -vf "blackdetect=d=0.08:pix_th=0.10" -an -f null - 2> "$OUT_DIR/blackdetect.log"

for sample in 1 5 9; do
  ffmpeg -hide_banner -loglevel error -ss "$sample" -i "$OUTPUT" -frames:v 1 -update 1 "$OUT_DIR/frames/frame-${sample}s.png"
done

sha256sum "$OUTPUT" > "$OUT_DIR/mp4-sha256.txt"
sha256sum "$OUT_DIR/frames/"*.png > "$OUT_DIR/frame-sha256.txt"
stat -c '%s' "$OUTPUT" > "$OUT_DIR/output-bytes.txt"

python3 - "$OUT_DIR" "$FONT_DEV" "$FONT_LATIN" "$SHAPING_STATUS" "$RENDER_SECONDS" <<'PY'
import hashlib
import json
import pathlib
import sys

out = pathlib.Path(sys.argv[1])
font_dev, font_latin, shaping_status = sys.argv[2:5]
render_seconds = int(sys.argv[5])
probe = json.loads((out / "ffprobe.json").read_text())
video = next((s for s in probe.get("streams", []) if s.get("codec_type") == "video"), {})
duration = float(probe.get("format", {}).get("duration", 0))
fps = video.get("avg_frame_rate", "0/1")
try:
    num, den = fps.split("/")
    fps_value = float(num) / float(den)
except Exception:
    fps_value = 0.0

frame_files = sorted((out / "frames").glob("*.png"))
frame_hashes = [hashlib.sha256(p.read_bytes()).hexdigest() for p in frame_files]
black_log = (out / "blackdetect.log").read_text(errors="replace")
black_events = black_log.count("black_start:")
output = out / "ffmpeg-effects-benchmark.mp4"
checks = {
    "h264": video.get("codec_name") == "h264",
    "1280x720": video.get("width") == 1280 and video.get("height") == 720,
    "24fps": abs(fps_value - 24.0) < 0.01,
    "duration_10_3_to_10_9": 10.3 <= duration <= 10.9,
    "yuv420p": video.get("pix_fmt") == "yuv420p",
    "no_black_frames_detected": black_events == 0,
    "three_distinct_sample_frames": len(frame_hashes) == 3 and len(set(frame_hashes)) == 3,
    "output_nonempty": output.is_file() and output.stat().st_size > 10000,
    "font_files_exist": pathlib.Path(font_dev).is_file() and pathlib.Path(font_latin).is_file(),
}
report = {
    "benchmark": "FFmpeg built-in effects",
    "result": "PASS" if all(checks.values()) else "FAIL",
    "checks": checks,
    "media": {
        "duration_seconds": duration,
        "width": video.get("width"),
        "height": video.get("height"),
        "fps": fps,
        "codec": video.get("codec_name"),
        "pixel_format": video.get("pix_fmt"),
        "bytes": output.stat().st_size if output.exists() else 0,
    },
    "effects_exercised": ["zoompan", "xfade", "drawtext", "overlay"],
    "hindi_diagnostic": {
        "text": "नमस्ते भारत — गति, दृश्य और कहानी",
        "font_file": font_dev,
        "drawtext_text_shaping_option": shaping_status,
        "human_visual_review_required": True,
        "note": "Render success does not prove correct Devanagari shaping; inspect retained frames and MP4.",
    },
    "latin_font_file": font_latin,
    "black_frame_events": black_events,
    "sample_frame_sha256": frame_hashes,
    "render_wall_seconds": render_seconds,
    "ffmpeg_version_first_line": (out / "ffmpeg-version.txt").read_text(errors="replace").splitlines()[0],
    "ffprobe_version_first_line": (out / "ffprobe-version.txt").read_text(errors="replace").splitlines()[0],
    "build_configuration_file": "ffmpeg-buildconf.txt",
    "license_information_file": "ffmpeg-license.txt",
    "checks_passed": sum(bool(v) for v in checks.values()),
    "checks_total": len(checks),
}
(out / "qc-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(report, ensure_ascii=False, indent=2))
if report["result"] != "PASS":
    raise SystemExit(1)
PY
