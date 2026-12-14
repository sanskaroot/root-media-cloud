# Agent V2 Adoption Register

Date: 2026-12-14
Status: REGISTERED — implementation pending at registration time

## Decision
Adopt the user-supplied **Video Master Instructions v2 (2D / 2.5D Cinematic)** as the new versioned video-production instruction set.

## Files
- Existing root `agent.md`: preserve unchanged as the previous instruction version.
- New root `agent-v2.md`: store the supplied v2 instructions verbatim.
- For new video jobs, read the complete `agent-v2.md` before work and follow its staged approval gates.

## Required production gates
1. Read the full v2 file; read HyperFrames skills beginning at `/hyperframes`; inspect Blender, FFmpeg, and run `npx hyperframes doctor`.
2. Create and review `storyboard.md`, grounded in word timestamps; each scene is one idea and 2–5 seconds.
3. Create three key-scene style frames and show them for review.
4. Create a 10-second motion + audio test and show it for review.
5. Only after approval, produce the complete video in 5–8-scene batches; inspect each batch before proceeding.
6. For supplied footage, preserve the original, probe and inspect it, create `edit-plan.md`, and keep video muted with separate audio.
7. Enforce deterministic HyperFrames/GSAP/Three.js timing and the stated motion, typography, sound and depth rules.
8. Run lint/check and inspect beginning, middle and end snapshots of every scene. Score each scene on depth, motion, readability, audio sync and novelty; revise any score below 8/10.
9. Never report completion for work not actually run and visually/audio inspected. Report tool limitations honestly; do not silently substitute easier methods.

## Workflow change
The previous v1 shortcut of moving directly from storyboard to production is superseded. The three-style-frame gate and 10-second motion/audio approval gate are mandatory.

## Scope
This is a production-instruction update only. It does not authorize paid services, publishing, destructive changes, or unrelated Root Media Engine modifications.
