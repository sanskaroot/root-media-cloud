# Shaurya Bhawan Blender Block 01 — Run #4 failure and remediation

**Date:** 2026-12-13  
**Branch:** `feat/shaurya-blender-block01-20261213`  
**Run:** [GitHub Actions #49091792064](https://github.com/sanskaroot/root-media-cloud/actions/runs/49091792064)  
**Job:** `render-block-01` / `151009748414`  
**Implementation under test:** `2ceb7a26c7e256212261764a9bed7ce61b459ce2`  
**Status:** BLOCKED — Blender process aborted during preflight startup, before video settings or frame rendering.

## Verified failure evidence
- Checkout: PASS.
- Blender and FFmpeg installation: PASS; Ubuntu package installed Blender `5.0.1+dfsg-1ubuntu1`.
- Preflight step launched Blender with `--background --factory-startup`.
- Blender emitted: `Couldn't open libEGL.so.1: libEGL.so.1: cannot open shared object file: No such file or directory`.
- Shell reported Blender `Aborted (core dumped)`; process exit code `134`.
- Preflight MP4 verification, full 300-frame render, technical QC and artifact upload were skipped.
- No MP4, frames, contact sheet, QC JSON or SHA-256 artifact exists for Run #4.

## Root cause
The hosted Ubuntu runner image did not have the EGL runtime library required by this packaged Blender build during headless startup. The failure is an operating-system graphics-runtime dependency, not the prior FFMPEG enum configuration issue. The previous fix therefore remains unverified.

## Registered remediation — before implementation
1. Add the missing EGL runtime package explicitly to the runner dependency installation (Ubuntu package `libegl1`); install any directly required GL runtime dependency only if package resolution or Blender diagnostics demonstrate it is needed.
2. Add a preflight diagnostic step that verifies the dynamic linker can resolve `libEGL.so.1` (for example, `ldconfig -p | grep libEGL.so.1`) and records Blender version before launching the scene.
3. Keep Blender in background mode and preserve the existing 2-frame smoke MP4 gate.
4. Do not bypass the smoke test. FFprobe must verify the 2-frame MP4 is H.264, 1280×720, 30/1 fps, silent, non-empty and shorter than 0.2 sec before the full render.
5. If EGL is resolved but Blender still aborts, capture complete Blender stderr and inspect the actual missing shared library/runtime requirement before adding more packages. Do not install a speculative large graphics stack.
6. Only after preflight passes, render the production Block 01: silent 1280×720, 30fps, frames 1–300, exactly 10 seconds.
7. Full QC must verify dimensions, exact 30/1 fps, 300 frames, duration, H.264, no audio stream, frame integrity, sample-frame motion/blank-frame checks and SHA-256. Visually inspect the actual contact sheet.
8. Blocks 02–27 remain prohibited until the director reviews and explicitly approves Block 01.

## Execution boundary
- No paid renderer/service, new credentials, secret access, deployment, public publishing, destructive cleanup, narration modification, or work on Blocks 02–27.
- A successful package installation or Blender process launch is not render acceptance.
- **Next action:** commit this failure record first, then add the explicitly evidenced EGL runtime dependency and linker preflight to the workflow.

## Result
- Run #4: FAIL at Blender process startup; missing `libEGL.so.1`, exit 134.
- No smoke MP4, production MP4, QC, visual review or artifact.
- Register update: committed before remediation.
- EGL dependency remediation and next run: PENDING.
