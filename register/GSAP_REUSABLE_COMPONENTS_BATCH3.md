# Batch 3 — Reusable GSAP components inside HyperFrames

**Status:** REGISTERED — implementation not started  
**Date:** 2026-12-11  
**Repository:** `sanskaroot/root-media-cloud`  
**Branch:** `register/gsap-reusable-components-batch3`  
**Scope:** ROOT MEDIA CLOUD / Sanskaroot Production House only.

## Objective
Build a small, reusable set of original GSAP motion components inside the existing HyperFrames scene-authoring lane. GSAP is already used/pinned by the HyperFrames pilot; reuse the existing dependency and do not add a parallel renderer or install another animation framework.

## Planned component set
1. **Text reveal:** Hindi-safe opacity/position reveal with deterministic timeline duration; do not split Devanagari grapheme clusters into invalid fragments.
2. **Stagger entrance:** reusable group entrance for scene objects, with bounded stagger and explicit start/end times.
3. **Camera move:** controlled pan/zoom wrapper with stable SVG transform ownership (animate nested wrapper groups; do not override static outer SVG transforms).
4. **Scene transition:** reusable fade/slide transition helper, compatible with the existing HyperFrames timeline.
5. **Reduced-motion/static fallback:** scene must remain legible if animation is disabled or reduced to a static frame.

## Acceptance gates
- Read the existing HyperFrames pilot and jungle-intro scene before implementation; preserve their source and outputs.
- Keep existing GSAP version pin (3.14.2) and HyperFrames pin (0.10.18); no upgrade unless separately registered.
- Create a synthetic-only 8–12 second composition using original SVG/text shapes; no private scripts, voice WAVs, or user production assets.
- Add deterministic source/contract tests for timeline bounds, unique target ownership, safe SVG wrapper structure, text preservation, and reduced-motion fallback.
- Run the GitHub-hosted HyperFrames lint/render workflow on a feature branch; inspect artifact metadata, ffprobe, representative frames, motion evidence, black-frame scan and MP4 SHA-256.
- Use one worker, 1280×720, 24 fps; no laptop rendering or heavy GPU work.
- Reuse existing pinned GSAP; no additional package if avoidable.

## Security, cost and execution boundaries
- GitHub Actions hosted runner only; synthetic/original assets only.
- No paid APIs, paid runners, billing, new credentials/secrets, model calls, deployment, public publishing or auto-upload.
- No TTS engine, subtitle pipeline, model weights, private voice/media, or changes to accepted videos.
- Do not modify ROOT Media Engine / Windows Worker or BullRoot.
- No merge to main without explicit approval.

## Reporting requirements
Record IMPLEMENTED / REUSED / INTEGRATED, tests and actual Actions evidence, artifact ID/expiry, frame review, MP4 SHA-256, security/execution boundaries, commit SHA and blockers. Code changes alone are not GREEN. If rendering or visual review is incomplete, report PARTIAL.

## Initial state
- GSAP and HyperFrames already exist in the repository's pilot; this batch is a reuse/integration task, not a fresh dependency installation.
- Batch 2 CPU build and parser tests passed, but real Hindi ASR accuracy remains pending a rights-cleared Hindi audio fixture and model-license review.
- Batch 3 is registered only; implementation has not started.

\n## Implementation record — code added; runtime verification pending
- Feature branch: `register/gsap-reusable-components-batch3`.
- Added reusable helpers in `motion-graphics/gsap-components-batch3/gsap-components.js`: Hindi-safe whole-node text reveal (no grapheme splitting), bounded stagger, nested SVG camera motion, fade/slide scene transitions, and reduced-motion final-frame fallback.
- Added synthetic 10-second Hindi SVG composition and deterministic Node contract tests.
- Added GitHub Actions workflow reusing HyperFrames 0.10.18 and GSAP 3.14.2, one worker, 1280×720, 24 fps; scoped pull-request validation plus manual dispatch.
- Existing pilot and jungle-intro source files were not modified. No private voice, scripts, TTS, model, paid API, secret, deployment or publishing.
- Current status: implementation committed; Actions runtime, render artifact, ffprobe/QC, frame inspection and MP4 SHA-256 **PENDING**. Do not report GREEN until evidence is inspected.
