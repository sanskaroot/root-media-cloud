# FFmpeg Built-in Effects Benchmark

Synthetic-only test using FFmpeg installed from Ubuntu's package repository inside the disposable GitHub-hosted runner. It does not install FFmpeg on the user's laptop or replace HyperFrames as the default scene-authoring lane.

## Effects covered

- `zoompan`: slow camera push on the first synthetic shot.
- `xfade`: fade and wipe-left transitions between three synthetic shots.
- `drawtext`: Latin titles and a Devanagari diagnostic using Noto Sans Devanagari.
- `overlay`: a separate transparent brand-label layer.

## Run

A push to the dedicated feature branch triggers one Ubuntu 24.04 job. The hosted image did not contain FFmpeg during the first run, so the workflow installs Ubuntu's `ffmpeg` package on the disposable runner only (no laptop or persistent environment change). It retains the MP4, preview frames, ffprobe JSON, black-frame log, FFmpeg/FFprobe versions, build configuration, drawtext help, license output, render command, hashes and QC report for three days.

## Expected output

10.6-second MP4, 1280×720, 24 fps, H.264/yuv420p, no audio; preview frames at 1s, 5s and 9s.

The Devanagari sample is diagnostic only. The shaping-option and font selection are recorded, but correct glyph shaping still requires human inspection. A technical PASS is not production adoption approval.

## Boundaries

No private assets, voice recordings, secrets, paid APIs, publishing, external storage, laptop rendering, RME/BullRoot changes, or modification of accepted benchmarks. FFmpeg is installed only inside the temporary GitHub-hosted job.


## Runner correction — 2026-12-11

The first hosted run confirmed that the selected Ubuntu 24.04 image did not have `ffmpeg` on PATH (exit 127). The workflow now installs the distro `ffmpeg` package in the disposable job and records its package version. This does not install anything on the user's laptop or add a persistent application dependency.


## Verified result

Historical baseline run #48689195287 completed successfully. QC passed 9/9 checks. Artifact ID 16476096201 contains the MP4, three sampled frames, probe/build/license/font reports, logs and hashes. The Hindi sample appears correctly shaped in the inspected 1-second frame; production adoption remains pending.
