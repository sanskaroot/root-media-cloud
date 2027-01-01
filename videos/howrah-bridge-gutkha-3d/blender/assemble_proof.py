import json
import os
import pathlib
import subprocess
import time

OUT = pathlib.Path(os.environ.get("PROOF_OUT", "proof-output"))
PNG_DIR = OUT / "png"
OV_DIR = OUT / "overlays"
OV_DIR.mkdir(parents=True, exist_ok=True)

W, H, FPS = 540, 960, 24
CLIP_SECONDS = 3.0


def make_hindi_overlay(name, title, subtitle=""):
    svg_path = OV_DIR / f"{name}.svg"
    png_path = OV_DIR / f"{name}.png"
    sub_block = ""
    if subtitle:
        sub_block = (
            f'<text x="270" y="838" text-anchor="middle" '
            f'font-family="Noto Sans Devanagari, Noto Sans, sans-serif" '
            f'font-size="24" font-weight="500" fill="#E5EEF5">{subtitle}</text>'
        )
    rect_h = 132 if subtitle else 92
    rect_y = 738 if subtitle else 770
    title_y = 790 if subtitle else 828
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <rect x="28" y="{rect_y}" width="484" height="{rect_h}" rx="18" fill="#071320" fill-opacity="0.78" stroke="#F59E0B" stroke-opacity="0.55" stroke-width="2"/>
  <text x="270" y="{title_y}" text-anchor="middle" font-family="Noto Sans Devanagari, Noto Sans, sans-serif" font-size="34" font-weight="700" fill="#FDE68A">{title}</text>
  {sub_block}
</svg>
"""
    svg_path.write_text(svg, encoding="utf-8")
    subprocess.run(
        ["rsvg-convert", "-w", str(W), "-h", str(H), str(svg_path), "-o", str(png_path)],
        check=True,
    )
    return png_path


def make_typography_card(name, title, subtitle):
    svg_path = OV_DIR / f"{name}.svg"
    png_path = OV_DIR / f"{name}.png"
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <rect x="34" y="340" width="472" height="250" rx="24" fill="#071320" fill-opacity="0.82" stroke="#F59E0B" stroke-opacity="0.75" stroke-width="3"/>
  <text x="270" y="445" text-anchor="middle" font-family="Noto Sans Devanagari, Noto Sans, sans-serif" font-size="50" font-weight="700" fill="#FBBF24">{title}</text>
  <line x1="115" y1="478" x2="425" y2="478" stroke="#F59E0B" stroke-opacity="0.6" stroke-width="2"/>
  <text x="270" y="532" text-anchor="middle" font-family="Noto Sans Devanagari, Noto Sans, sans-serif" font-size="28" font-weight="500" fill="#F1F5F9">{subtitle}</text>
</svg>
"""
    svg_path.write_text(svg, encoding="utf-8")
    subprocess.run(
        ["rsvg-convert", "-w", str(W), "-h", str(H), str(svg_path), "-o", str(png_path)],
        check=True,
    )
    return png_path


def render_multi_angle_clip(out_name, image_files, overlay_png, per_clip_frames=28):
    # Each angle gets a smooth zoompan, then cross-fades into the next angle.
    n = len(image_files)
    total_frames = int(CLIP_SECONDS * FPS)
    if n == 1:
        dur = CLIP_SECONDS
        cmd = [
            "ffmpeg", "-y", "-v", "error",
            "-loop", "1", "-t", f"{dur:.3f}", "-i", str(image_files[0]),
            "-loop", "1", "-t", f"{dur:.3f}", "-i", str(overlay_png),
            "-filter_complex",
            f"[0:v]scale={W*2}:{H*2},zoompan=z='min(zoom+0.0022,1.18)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={total_frames}:s={W}x{H}:fps={FPS},format=yuv420p[bg];"
            f"[1:v]format=rgba,fade=t=in:st=0.0:d=0.4:alpha=1[ov];"
            f"[bg][ov]overlay=0:y='if(lt(t,0.5),30*(1-t/0.5),0)':format=auto,format=yuv420p[v]",
            "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-t", f"{CLIP_SECONDS:.3f}",
            str(OUT / out_name),
        ]
        subprocess.run(cmd, check=True)
        return

    fade = 0.35
    seg_dur = (CLIP_SECONDS + fade * (n - 1)) / n
    seg_frames = int(round(seg_dur * FPS))
    inputs = []
    filters = []
    for i, img in enumerate(image_files):
        inputs.extend(["-loop", "1", "-t", f"{seg_dur + 0.1:.3f}", "-i", str(img)])
        if i % 2 == 0:
            zexpr = "min(zoom+0.0022,1.14)"
        else:
            zexpr = "max(1.12-0.0022*on,1.0)"
        filters.append(
            f"[{i}:v]scale={W*2}:{H*2},"
            f"zoompan=z='{zexpr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"d={seg_frames}:s={W}x{H}:fps={FPS},trim=duration={seg_dur:.3f},setpts=PTS-STARTPTS[v{i}]"
        )
    inputs.extend(["-loop", "1", "-t", f"{CLIP_SECONDS:.3f}", "-i", str(overlay_png)])
    ov_idx = n

    prev = "v0"
    offset = seg_dur - fade
    for i in range(1, n):
        cur = f"x{i}"
        filters.append(f"[{prev}][v{i}]xfade=transition=fade:duration={fade:.3f}:offset={offset:.3f}[{cur}]")
        prev = cur
        offset += seg_dur - fade

    filters.append(f"[{ov_idx}:v]format=rgba,fade=t=in:st=0.0:d=0.35:alpha=1[ov]")
    filters.append(f"[{prev}][ov]overlay=0:0:format=auto,format=yuv420p[out]")

    cmd = [
        "ffmpeg", "-y", "-v", "error", *inputs,
        "-filter_complex", ";".join(filters),
        "-map", "[out]", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-t", f"{CLIP_SECONDS:.3f}",
        str(OUT / out_name),
    ]
    subprocess.run(cmd, check=True)


def main():
    t0 = time.monotonic()
    jobs = [
        (
            "proof_01_bridge.mp4",
            [PNG_DIR / "bridge_01_wide.png", PNG_DIR / "bridge_02_deck.png", PNG_DIR / "bridge_03_hanger.png"],
            make_hindi_overlay("bridge", "हावड़ा ब्रिज • 1943", "3D मल्टी-एंगल प्रूफ"),
        ),
        (
            "proof_02_engineering.mp4",
            [PNG_DIR / "engineering_01_assembly.png", PNG_DIR / "engineering_02_hood_macro.png", PNG_DIR / "engineering_03_compare_side.png"],
            make_hindi_overlay("engineering", "नुकसान: protective hood", "मुख्य स्टील सुरक्षित"),
        ),
        (
            "proof_03_medical.mp4",
            [PNG_DIR / "medical_01_layers.png", PNG_DIR / "medical_02_closeup.png"],
            make_hindi_overlay("medical", "ऊतक में सख्ती", "शैक्षिक 3D दृश्य"),
        ),
        (
            "proof_04_hindi_typography.mp4",
            [PNG_DIR / "typography_bg_01_stage.png"],
            make_typography_card("typography", "गुटखा छोड़िए", "सार्वजनिक जगह पर मत थूकिए"),
        ),
    ]

    assembled = []
    for out_name, imgs, ov in jobs:
        for p in imgs:
            if not p.is_file():
                raise SystemExit(f"Missing rendered PNG: {p}")
        ts = time.monotonic()
        render_multi_angle_clip(out_name, imgs, ov)
        dt = round(time.monotonic() - ts, 3)
        assembled.append({
            "file": out_name,
            "angles": len(imgs),
            "ffmpeg_seconds": dt,
            "bytes": (OUT / out_name).stat().st_size,
        })
        print(f"ASSEMBLED {out_name} from {len(imgs)} PNG angles in {dt}s", flush=True)

    total_s = round(time.monotonic() - t0, 3)
    report = {
        "total_ffmpeg_seconds": total_s,
        "text_shaping": "rsvg-convert (Pango + HarfBuzz)",
        "clips": assembled,
    }
    (OUT / "proof_assembly.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print("HOWRAH_PROOF_ASSEMBLY_COMPLETE " + json.dumps(report, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
