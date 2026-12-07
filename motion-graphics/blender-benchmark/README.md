# Blender 3D Lion & Rabbit Benchmark

A synthetic 10-second 3D scene rendered headlessly on GitHub-hosted Ubuntu.

## Pipeline roles
- Blender 5.2.5 LTS: procedural low-poly 3D characters, environment, lighting, camera and animation.
- HyperFrames: separate 2D motion graphics / kinetic typography lane; not replaced.
- FFmpeg: MP4 encoding and final media probing/QC.

## Run
The workflow is manual-only: **Actions → Blender 3D Lion and Rabbit Benchmark → Run workflow**.

The runner downloads Blender 5.2.5 LTS, generates the editable `.blend` scene, renders 240 frames at 1280×720/24fps using Cycles CPU (8 samples, 4 threads), encodes a silent H.264/yuv420p MP4, and uploads source, logs, QC and MP4 for 3 days.

No local install, private voice/script, paid API, secrets, deployment, or publishing is used. This is a visual/renderer benchmark, not a production story. Runtime performance and visual quality remain unverified until a manual run and artifact review.
