# Agent V2 Adoption Register

Date: 2026-12-14
Status: REGISTERED — staged production active; full render blocked at V2 storyboard gate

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

## Current Khan Sir Accident job — registered before further implementation
- User explicitly instructed: continue under Agent V2 and complete quickly; no waiver of V2 approval gates.
- Full `agent-v2.md`, HyperFrames composition skill, HyperFrames CLI skill and GSAP skill were read in this turn.
- Project visual identity source `videos/khan-sir-accident/DESIGN.md` read; palette/fonts remain authoritative.
- Existing storyboard v3 has 19 scenes spanning 91.946667s. It is NOT V2-compliant: timing is broad rather than word-timestamped, scenes exceed the 2–5s one-idea requirement, and the source script itself is marked unverified against the audio.
- Existing composition `index.html` is a spatial previs/blockout, not a finished film. It contains seven source video elements without required `data-start` and `data-track-index` attributes; earlier lint run 49203796946 failed on these seven media elements. Render/verification steps were skipped and no MP4 was produced by that run.
- The old 91.966667s technical draft from run 49156008749 was rejected creatively and is not a deliverable.
- Current V2 gate: obtain/confirm word-level narration timestamps and revise storyboard into 2–5s idea scenes. Then create three still style frames, followed by a 10-second motion+audio test. Do not proceed to full-video batches until the user approves the test.
- Source narration duration is registered as 91.946667s; original audio must remain unchanged and separate from muted video.
- No paid tools, no public publishing, no destructive source changes.

## Workflow change
The previous v1 shortcut of moving directly from storyboard to production is superseded. The three-style-frame gate and 10-second motion/audio approval gate are mandatory.

## Scope
This is a production-instruction update only. It does not authorize paid services, publishing, destructive changes, or unrelated Root Media Engine modifications.
