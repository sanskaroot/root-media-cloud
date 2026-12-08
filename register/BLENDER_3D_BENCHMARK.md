# Blender 3D Benchmark — Register First

**Status:** REGISTERED ONLY — implementation pending review and merge  
**Repository:** `sanskaroot/root-media-cloud`  
**Feature branch:** `feat/blender-3d-benchmark-register`  
**Date:** 2026-12-07

## Objective
Add Blender as an additional 3D animation lane in ROOT Media Cloud and test whether a short, original 3D lion-and-rabbit benchmark can render reliably on a standard GitHub-hosted Ubuntu runner.

## Pipeline coexistence — preserve all existing lanes
- **Blender:** 3D character/environment modeling, rigging or procedural character motion, lighting, camera animation, and 3D scene rendering.
- **HyperFrames:** retain the accepted motion-graphics lane for 2D/SVG animation, kinetic Hindi typography, overlays, transitions, and compositing experiments.
- **FFmpeg:** retain final encoding, muxing, probing, and media QC.
- Existing story workflows, accepted videos, HyperFrames v1/v2 work, and the separate human-voice/normal-video pilot remain untouched.
- Blender does not replace HyperFrames or the existing FFmpeg-based renderer. Any future integration into private ROOT Media Engine requires a separate register entry and explicit approval.

## Pilot scope
- Create a separate manual-only GitHub Actions workflow on a feature branch.
- Use an official, pinned Blender release (initial target: Blender 5.2.5 LTS, subject to availability verification at implementation time).
- Run headless on GitHub-hosted Ubuntu; do not install Blender on the user's laptop.
- CPU-only rendering; do not assume GPU availability.
- Original procedural/stylized 3D lion and rabbit, forest/well environment, character motion, camera movement, lighting, and a short scene transition.
- Target output: 10 seconds, 1280×720, 24 fps, H.264/yuv420p MP4.
- One render worker/concurrency; conservative samples, denoising only if supported in the selected CPU configuration, and bounded scene complexity.
- Save the editable `.blend` source, render logs, ffprobe report, resource report, sampled frame evidence, and SHA-256 in a short-retention Actions artifact. Do not put rendered MP4s or large binary assets in Git history.
- Keep the first benchmark synthetic/original only. Do not include the user's voice recording or private scripts in this public repository. Human voice integration is a separate, private-asset workflow and remains available for later work.

## Runtime feasibility and fallback
- Measure actual Blender download/install, scene setup, render wall time, peak RAM, output size, and runner disk usage.
- First verify a short low-complexity render before attempting the full 10-second target.
- If CPU render time or memory is excessive, optimize geometry, samples, resolution or frame count and record the measured trade-off. Do not silently switch to GPU or an external paid renderer.
- A successful workflow run proves technical rendering only; inspect representative frames and the MP4, then obtain the user's review before acceptance.

## Acceptance gates
1. This register-only PR is reviewed and merged before implementation begins.
2. Implementation PR is separate and uses manual `workflow_dispatch`, least-privilege permissions, pinned Blender version, one worker, and no secrets.
3. Blender headless command successfully opens the committed scene and renders the intended animation.
4. ffprobe verifies duration, 1280×720, 24 fps, H.264/yuv420p, and valid MP4 structure.
5. Evidence shows actual 3D scene/character/camera movement across frames; inspect frames to rule out static output, broken materials, missing fonts, or clipping.
6. Resource report records elapsed render time, peak RAM, runner CPU/disk data where available, output size, Blender version, and MP4 SHA-256.
7. User reviews the artifact before the benchmark is called accepted.

## Safety, cost, and change control
- Free-first: standard public-repository hosted runner only; no paid runner, paid API, external rendering service, new credential, or billing.
- Manual dispatch only; no scheduled/automatic render, deployment, or auto-publishing.
- No local laptop installation or heavy local rendering.
- No access to or changes in private ROOT Media Engine, BullRoot, broker systems, credentials, or private assets.
- No destructive actions; do not modify/delete existing videos or existing workflows.
- Keep the accepted HyperFrames v1 benchmark and the open HyperFrames v2 PR independent. Do not merge PR #11 or the human-voice PR #5 as part of this Blender task.
- No merge to `main` without the user's explicit approval.

## Implementation status
NOT STARTED. This commit is registration only. Blender installation, scene creation, workflow implementation, render, QC, and artifact review are all pending.
