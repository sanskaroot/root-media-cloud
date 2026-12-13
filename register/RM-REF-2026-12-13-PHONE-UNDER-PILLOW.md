# RM-REF-2026-12-13 — Reference-level recreation: phone under pillow

**Date:** 2026-12-13  
**Status:** REGISTERED — implementation not started  
**Repository record:** `sanskaroot/root-media-cloud` (public, register-only)  
**Feature branch:** `feat/reference-benchmark-phone-under-pillow`  
**Reference:** YouTube Short `a9igyt1bLyM` (85.89 seconds; imported and analyzed with scene/OCR/transcription outputs)  
**Production target:** Root Motion Engine / Sanskaroot production workflow

## User decision and intended result
The user explicitly selected the supplied Short as a quality benchmark. The target is a video at the same overall production level, not an ambitious redesign. Do not add stylistic experiments or extra effects in the name of improvement. Match the reference's pacing, scene density, text hierarchy, visual clarity, color contrast, transitions and overall finish. Deliver quickly, but do not claim a finished result before a render artifact and QC exist.

## Reference evidence captured
- Duration: 85.89 seconds; portrait short-form composition.
- Analysis completed: 24 scene intervals; OCR and Hindi speech transcription completed.
- Main narrative beats: hook/sleeping person and phone under pillow; family radiation concern; research/data; radio waves and SAR explanation; heat/battery warning; blue light/notifications and sleep; three practical steps; doctor caveat; comment/follow CTA.
- Visual grammar: mostly static or gently composed scenes with sequential bold text overlays, simple icons, occasional presenter/doctor shots, stylized teal/blue environments with warm orange/yellow highlights, short cuts and a few blur transitions. The reference relies on timing and graphics more than constant camera movement or complex 3D.
- Detailed source transcript and source frame dumps are not copied into this public register.

## Scope
- Create one original Hindi explainer on the same subject and with comparable runtime (target 80–90 seconds), matching the reference's level rather than exceeding it.
- Preserve the reference's scene rhythm and approximate scene density; use original visuals, narration and wording.
- Use the established production backbone: HyperFrames + GSAP for scene timing/graphics, FFmpeg for assembly/encode/QC. Three.js only where a specific simple 3D visual is needed. Blender is limited to selected stills; no frame-by-frame Blender rendering.
- Target portrait 1080×1920, 30 fps if the existing approved pipeline supports it; otherwise preserve the verified pipeline's supported profile and report the actual output.
- Reuse existing pinned dependencies and accepted components. Do not add new frameworks or tools.
- Produce a single review MP4 and compact QC evidence; no public release.

## Non-goals
- No redesign, visual experimentation, gratuitous 3D, complex character rigging, or extra effects beyond what is needed to match the benchmark.
- No copying of the reference's exact frames, presenter, voice, music, graphics, or wording.
- No paid video generation, paid API, paid runner, new credentials, or billing.
- No YouTube/social publishing, public release, or automatic distribution.
- No use of the source video as a production asset.

## Repository and asset boundary
- This public repository change is registration-only. Do not commit private scripts, narration, voice samples, generated production frames, user assets, or final video.
- Actual production source/assets must remain in the authorized private Root Motion Engine workspace. Access to or modification of the private repository is a separate boundary and is not authorized by this public register entry alone.
- Do not alter BullRoot or any unrelated repository.
- No public workflow artifact may contain private or proprietary production content.

## Architecture
1. Reference benchmark: use the already-completed 24-scene/OCR/transcript analysis as planning evidence.
2. Script/storyboard: original wording, fact-check scientific claims before voice/render; map every narration beat to a shot and on-screen text.
3. Visuals: use simple original stills/2D compositions as default; Three.js only for essential diagram/phone/heat/radio-wave shots; Blender selected stills only.
4. Motion: GSAP inside HyperFrames; restrained text reveals, icon entrances and limited camera moves.
5. Finish: FFmpeg encode, audio mux, ffprobe and QC; retain one worker by default.
6. Review: inspect representative frames and full MP4; status remains PARTIAL until visual/audio review.

## Acceptance criteria
- Runtime 80–90 seconds unless the verified narration timing requires a small adjustment.
- Portrait 9:16; readable Hindi typography and safe margins.
- Scene count and pace comparable to the 24-interval reference; no long empty/static gaps.
- Visual level matches the reference's simple presenter/graphic explainer style; do not exceed scope with unnecessary polish.
- Original script and all scientific claims fact-checked; no unsupported claims about radiation, cancer, SAR, Apple/Harvard/WHO studies.
- Audio/video duration and start aligned; no clipping, black-frame defects, missing glyphs, broken transitions or missing assets.
- MP4 opens and plays; ffprobe/QC report and SHA-256 recorded.
- User watches the result before final acceptance. No publish action.

## Test and evidence plan
- Validate storyboard duration and scene timing before rendering.
- Run the authorized private production workflow only after confirming workspace and current register.
- Inspect FFmpeg/FFprobe output, resolution, fps, duration, audio streams, A/V sync, black-frame scan, audio peaks and output SHA-256.
- Extract representative frames and inspect the complete video visually/audio.
- Record exact branch, commit SHA, workflow run, artifact location, QC and user review separately.

## Security, cost and approvals
- Free-first; no paid generation or services. If the available render route requires payment or a new credential, stop and report the blocker.
- No new secrets, external storage, deployment, public publishing, or destructive cleanup.
- No private assets in this public repository.
- No workflow dispatch or merge to main without the user's explicit approval.
- Do not claim GREEN from a storyboard, source code, or successful job alone.

## Rollback
This registration adds only documentation on a feature branch. If rejected, close the branch/PR without touching accepted workflows, artifacts, or the default branch. Do not delete anything without fresh approval.

## Result record — pending
- REGISTER: pending commit confirmation.
- IMPLEMENTED: not started.
- INTEGRATED: not started.
- REUSED: reference analysis; existing HyperFrames + GSAP + FFmpeg policy.
- TEST EVIDENCE: pending.
- SECURITY & EXECUTION-BOUNDARY EVIDENCE: public register only; no production assets copied.
- STATUS: PARTIAL / REGISTERED ONLY.
- SHA: pending.
- BLOCKER: private production workspace and permitted execution route must be confirmed before actual render work.
