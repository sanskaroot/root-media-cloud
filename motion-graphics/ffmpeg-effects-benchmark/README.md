# FFmpeg Built-in Effects Benchmark

Synthetic-only test of the FFmpeg executable already present on a GitHub-hosted runner. It does not install or upgrade FFmpeg and does not replace HyperFrames as the default scene-authoring lane.

## Effects covered

- `zoompan`: slow camera push on the first synthetic shot.
- `xfade`: fade and wipe-left transitions between three synthetic shots.
- `drawtext`: Latin titles and a Devanagari diagnostic using Noto Sans Devanagari.
- `overlay`: a separate transparent brand-label layer.

## Run

Open **Actions → FFmpeg Built-in Effects Benchmark → Run workflow** on this feature branch. The workflow is manual-only, uses one Ubuntu 24.04 job and retains the MP4, preview frames, ffprobe JSON, black-frame log, FFmpeg/FFprobe versions, build configuration, drawtext help, license output, render command, hashes and QC report for three days.

## Expected output

10.6-second MP4, 1280×720, 24 fps, H.264/yuv420p, no audio; preview frames at 1s, 5s and 9s.

The Devanagari sample is diagnostic only. The shaping-option and font selection are recorded, but correct glyph shaping still requires human inspection. A technical PASS is not production adoption approval.

## Boundaries

No private assets, voice recordings, secrets, paid APIs, publishing, external storage, laptop rendering, RME/BullRoot changes, or modification of accepted benchmarks.
