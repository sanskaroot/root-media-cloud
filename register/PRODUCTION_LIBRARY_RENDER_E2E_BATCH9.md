# Batch 9 — HyperFrames + FFmpeg synthetic end-to-end render

## Objective
Prove that a Batch 8 render manifest can drive a real HyperFrames/GSAP scene composition and that FFmpeg can produce a final synthetic Hindi MP4 on GitHub-hosted compute.

## Architecture
Story v1 → Storyboard v1 → Batch 8 render manifest → manifest-to-HTML adapter → HyperFrames/GSAP scene render → FFmpeg final mux/encode → ffprobe/QC evidence.

## Technical constraints
- GitHub-hosted Ubuntu 24.04 only; no laptop render.
- Node 22.19.0; pinned HyperFrames 0.10.18 and GSAP 3.14.2.
- Install and verify Noto Sans Devanagari on runner.
- 1280×720, 24fps, H.264/yuv420p, AAC synthetic tone track for benchmark only.
- One render worker; no new queue/daemon or paid API.
- Hindi strings remain whole DOM text nodes; escape text before inserting into HTML.
- FFmpeg is the final mux/encode owner; HyperFrames/GSAP own scene motion.
- Publication remains disabled.

## Required implementation
- Adapter consumes only a validated Batch 8 manifest and produces deterministic HyperFrames HTML/source.
- Each storyboard scene becomes one visual scene with source narration text, on-screen heading, bounded duration and GSAP transitions.
- Validate manifest version, IDs, contiguous scene order, durations, Hindi text, asset references and render profile before HTML generation.
- Tests cover HTML escaping, Devanagari preservation, deterministic output, missing fields, bad IDs, duration bounds and scene count.
- Hosted workflow installs pinned toolchain, lints/renders with one worker, adds synthetic audio via FFmpeg, probes output and performs QC.

## Acceptance
1. Register-first and detailed brief committed before implementation.
2. Adapter contract tests pass.
3. HyperFrames render succeeds on hosted runner.
4. FFmpeg final MP4 contains H.264/yuv420p video and AAC audio; expected resolution/fps/duration.
5. A/V alignment, black-frame scan, visible-motion checks and SHA-256 pass.
6. Upload MP4, generated HTML, QC JSON, probe JSON and preview frames.
7. Inspect representative frames; Hindi glyphs/matras and scene sequence must be visually correct.
8. No public publishing; synthetic-only test assets.

## Explicit non-goals
No real lesson content, Suraj voice sample, TTS, ASR model inference, private assets, paid services, credentials, external storage, deployment or auto-publish. This batch does not establish long-form performance or production lesson acceptance.

## Status
REGISTERED FIRST — implementation pending. No merge without explicit user approval.


## Fresh exact-head render evidence — 2026-12-12
- PR #87 head `74eb9ab9aa70001dbe38748cf36e06860e501e22`; hosted run `48899433703`, job `synthetic-render` (`150386359191`) SUCCESS.
- Pipeline executed: validated Batch 8 manifest → HyperFrames 0.10.18 scene render → FFmpeg final mux/encode → ffprobe/QC → representative frame capture → artifact upload.
- Output: 15.0 seconds, 1280×720, H.264/yuv420p, 24fps, AAC; video/audio durations both 15.0s; visible-motion checks PASS; no black-frame events; all 9 QC checks PASS.
- MP4 SHA-256 `1cdae9e062487236f60aae598c8dabd99795293876be36abc4187c12e38e76a6`; artifact ID `16580414616`; ZIP SHA-256 `47f34d1fa1155f18a9485fcf79f7f694fe099e1e4b38cc9af0f1f2db81ed4883`.
- **Scope remains PARTIAL for the full Film Studio blueprint:** synthetic storyboard/audio tone only; 24fps rather than the requested 30fps; no real Hindi narration, captions, 3-minute lesson, three approval gates or human production A/V acceptance. This is not a finished film.
- Security boundary: hosted single worker, synthetic-only assets, no private lesson/voice, no paid service/credentials, no publishing/deployment.
- **Next work registered before implementation:** (1) clean-mainline reapply of this manifest-to-HyperFrames-to-FFmpeg pilot; (2) parameterize/assert 30fps rather than silently accepting 24fps; (3) verify caption rendering and Hindi glyphs; (4) integrate approved Hindi voice only after Batch 3 bakeoff and provenance gate; (5) build a 60–180s end-to-end approval-gated pilot with human frame/audio review. No auto-publish.
