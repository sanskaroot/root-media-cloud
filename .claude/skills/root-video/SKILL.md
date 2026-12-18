---
name: root-video
description: Create deterministic Hindi or English motion-video manifests and GitHub Actions render jobs for Root Media Cloud. Rendering must happen on GitHub Actions with FFmpeg; never render video locally.
---

# Root Media Cloud video production skill

## Mandatory project rules
1. Read `Agent.md`, `REGISTER.md`, the relevant production blueprint, and the existing workflow/scene before editing.
2. Follow Register first → Implement second → Verify third → Commit fourth → Report fifth.
3. Keep all source, manifests, scenes, workflow files, and evidence in this repository.
4. Never render video on the user's laptop. GitHub Actions is the render machine.
5. Free-first only. No paid APIs, new credentials, secrets, public publishing, or deployment unless separately approved.
6. Reuse the established HyperFrames + FFmpeg pipeline and pinned dependencies where possible. Do not introduce Remotion or a new renderer.
7. Default landscape profile: 1280x720, 24 fps, H.264, yuv420p, AAC 48 kHz. Follow an existing registered project profile if it is stricter.

## Workflow
1. Research the topic using reliable sources if it contains factual claims; record sources and avoid unsupported claims.
2. Write a concise script. For a short test, target the exact requested duration.
3. Create `film.json` as the single source of truth. Each scene must include: `text`, `duration`, `scene_type`, `visual`, and `motion`. Include narration/audio metadata only when an actual audio asset exists; never invent an audio file.
4. Scene types allowed: `kinetic_text`, `svg_diagram`, `motion_graphic`, `blender`. Use Blender only when HTML/SVG/GSAP cannot express the scene.
5. Every scene must have visible continuous motion; avoid static slides. Keep text inside safe margins and ensure scene visuals match the script.
6. Use the existing repo's HyperFrames/GSAP scene authoring and FFmpeg final encode/QC. Keep output at the requested exact duration.
7. Add or update a manual GitHub Actions workflow. A push-triggered test workflow is allowed only when registered and scoped to the test's source paths. Do not add broad automatic triggers.
8. GitHub Actions must install/use FFmpeg and ffprobe, render, encode, run strict QC, extract preview frames, calculate SHA-256, and upload the MP4 plus evidence as a short-retention artifact.
9. QC must fail closed on wrong duration, dimensions, frame rate, codec/pixel format, missing expected audio, no visible motion, black frames, empty output, or missing checksum.
10. Read workflow logs and fix failures before reporting success.

## Test-first rule
For a full production, render a 20–30 second representative preview first and obtain user approval before the full render. For an explicitly requested short test (for example 10 seconds), render that exact test directly.

## Reporting
Report only verified facts with labels: IMPLEMENTED, INTEGRATED, TEST EVIDENCE, SECURITY & EXECUTION-BOUNDARY EVIDENCE, SHA, BLOCKERS. Never say a video is complete until the GitHub Actions artifact exists and its QC passes.
