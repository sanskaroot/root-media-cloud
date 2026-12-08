# Sanskaroot Production Library — Tool Adoption Roadmap

**Status:** REGISTERED — planning only; no new tool installed or workflow changed  
**Date:** 2026-12-08  
**Repository:** `sanskaroot/root-media-cloud`  
**Feature branch:** `register/production-library-tool-roadmap`  
**Base commit:** `416a2d366c14f0fec7f7ef021c8991d19ed83e22`

## Production-house objective

Build a reusable, modular production library for Sanskaroot videos. Keep the standard production backbone as **HyperFrames for scene authoring/motion graphics + FFmpeg for final encoding, audio handling, probing and QC**. Blender remains optional and scene-specific for shots that genuinely need 3D. Build reusable templates, scene components, typography, transitions, sound handling, QC reports and version-pinned workflows over time.

## User's operating rule

**One new tool at a time. Each tool gets its own small, isolated test before adoption.** Register → implement → verify → commit → report. No tool is promoted into the standard production library based only on installation, documentation, or a successful code change.

## Ordered adoption queue

### Gate 0 — Baseline evidence first
- Check the actual HyperFrames Benchmark v2 workflow run and artifact; do not assume it was dispatched or passed.
- Keep accepted HyperFrames v1, Blender v1, completed story videos, and all existing workflows/artifacts untouched.
- Compare v2 render and Blender benchmark as separate lanes; user review remains required.

### 1. FFmpeg built-in effects — first small test
**Purpose:** Reuse the existing FFmpeg executable; no new package installation.
- Test `zoompan` for slow image movement/zoom.
- Test `xfade` for scene transitions.
- Test `drawtext` and overlays for titles/labels.
- Use synthetic/original assets only, a short 8–12 second composition, 1280×720/24fps, one worker.
- Record exact FFmpeg/FFprobe versions, build configuration and license/build flags, command lines, wall time, output size, ffprobe, black-frame scan, frame-difference/motion evidence, and MP4 SHA-256.
- Check Hindi/Devanagari text shaping and font availability separately; do not assume drawtext supports correct shaping.
- This is an effects capability test, not a replacement of HyperFrames as the default authoring lane.

### 2. whisper.cpp — Hindi speech-to-text/caption feasibility
- Separate synthetic or explicitly authorized voice test; no public upload.
- Before implementation, read the official upstream installation/build instructions and current license; record exact release/commit and build method.
- Audit model/weights licensing and attribution separately from the code license.
- Measure Hindi word accuracy with a manually checked reference transcript, timestamps/word alignment where supported, CPU runtime, peak RAM, model size, output size, and render/inference duration.
- CPU-only GitHub-hosted runner test; no laptop installation or heavy local inference.
- Captions are optional downstream assets; no automatic subtitle burn-in or production adoption until Hindi accuracy is acceptable and user approves.

### 3. GSAP — reuse, do not reinstall by default
- GSAP is already pinned in the existing HyperFrames pilot/benchmark workflow. Treat it as an existing dependency to reuse.
- Verify current official license and compatibility only when changing/upgrading it; pin version and keep it inside HyperFrames.
- Test text motion, easing, stagger and scene-timeline behavior within the HyperFrames composition; do not create a parallel renderer.

### 4. Lottie — isolated asset/library test
- First audit the official runtime/library license and each individual animation asset's license, commercial-use rights, attribution and redistribution terms.
- Use only a clearly commercially permitted asset or a newly authored test asset.
- Test a tiny icon animation (e.g. checkmark/arrow/coin) for visual quality, file size, rendering compatibility and CPU cost.
- No asset enters the shared production library without a recorded source, license URL, license text/version, attribution obligations and approval.

### 5. Manim Community — later finance/JAIIB lane
- Defer until a finance/JAIIB storyboard actually needs animated equations, charts, ratios, interest or EMI explanations.
- Before any test, read official documentation and current license, pin release/dependencies, and assess install size/build time/resource cost.
- Start with one short synthetic equation/chart clip; record Hindi labels, output quality, CPU time, peak RAM, dependencies, artifact size and SHA.
- Manim is a specialist shot generator, not a replacement for HyperFrames/FFmpeg.

### 6. Motion Canvas — contingency only
- Similar role to HyperFrames; do not install alongside the default pipeline now.
- Revisit only if measured HyperFrames limitations remain after the v2 benchmark and targeted improvements.
- Before any trial, verify official license, installation, Node/TypeScript requirements, version pinning and runner compatibility from official sources.

### Remotion — excluded pending license/business review
- Do not install or use in this roadmap.
- Before reconsideration, read the current official license and pricing/terms, determine whether the user's organization falls into any paid/commercial category, and obtain explicit approval.

## Mandatory official-source and evidence gate for every new adoption

Before implementation:
1. Read the tool's official documentation for install/build and runner requirements.
2. Read the current official code license; check model, font, plugin, template and media-asset licenses separately where applicable.
3. Record official source URLs, exact version/release/commit, license identifier and commercial-use/redistribution/attribution constraints.
4. Confirm the GitHub-hosted runner can install/run it without paid services, secrets or new credentials.
5. Register the exact isolated test and expected outputs before implementation.

After implementation:
- Record install/build success, pinned version, exact runner OS, execution time, peak RAM/CPU if available, dependency/model/asset sizes, output size, Hindi visual/text correctness, ffprobe/QC, SHA-256, workflow run URL and artifact expiry.
- Preserve source and logs; use manual `workflow_dispatch`, least-privilege permissions, one worker and short artifact retention.
- Report IMPLEMENTED / REUSED / INTEGRATED, TEST EVIDENCE, SECURITY & EXECUTION-BOUNDARY EVIDENCE, SHA, BLOCKERS.
- Mark GREEN only after actual runtime evidence and user review; otherwise PARTIAL or BLOCKED.

## Non-negotiable boundaries
- Public test repository only for synthetic/original test assets. Real user recordings, private scripts and production assets stay out unless separately authorized and stored privately.
- No laptop installation or heavy local rendering.
- No paid plans, paid APIs, paid runners, billing, new credentials/secrets, or external storage without explicit approval.
- No auto-publishing to YouTube/social platforms.
- Do not modify private ROOT Media Engine or BullRoot.
- Do not overwrite, delete or alter accepted benchmarks, finished videos, or existing workflows.
- Keep HyperFrames + FFmpeg as the standard backbone; Blender stays optional and shot-specific.

## Current status
- This PR registers the roadmap only.
- No new tool has been installed, upgraded, or added to a production workflow by this registration.
- First work item after this register is to verify HyperFrames v2 runtime evidence, then conduct the isolated FFmpeg built-in-effects test.
