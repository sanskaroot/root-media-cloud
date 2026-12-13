# Hybrid Film Production Constitution v1
**Repository:** `sanskaroot/root-media-cloud`  
**Effective date:** 2026-12-13  
**Status:** REGISTERED / ADOPTED AS THE DEFAULT PRODUCTION STANDARD  
**Authority:** User-approved production direction; this document governs future film-pipeline design unless explicitly superseded.

## 1. Core constitution

**Do not render every output frame in Blender by default.** Use the least expensive technique that can deliver the required visual storytelling quality:

1. **Still image first** for establishing shots, locations, portraits, architecture, objects, and scenes where the subject does not need true body animation.
2. **Image-based motion second** using HyperFrames / GSAP and FFmpeg for controlled pan, zoom, push-in, pull-out, crop, parallax where valid, fades, crossfades, title animation, and transitions.
3. **Blender animation only where genuinely needed**: character walking/running/gestures, complex object motion, physically meaningful camera paths, or shots where still-image motion would look fake.
4. **Hybrid shots** may combine a Blender-rendered still/background with separately animated foreground elements, overlays, typography, and sound.
5. **FFmpeg is the final assembly and encoding layer**; HyperFrames/GSAP is the motion-graphics and timeline layer. Blender is a scene/asset/short-shot renderer, not the default renderer for all 24/30fps output frames.

The director/production planner must classify every scene before rendering. Do not force all scenes into one rendering method.

## 2. Default delivery and test profiles

| Profile | Resolution | Frame rate | Purpose |
|---|---:|---:|---|
| Fast proxy / first-minute test | 854x480 (16:9) | 24 fps | Validate timing, pipeline, transitions, narration and concurrency |
| Final master default | 1280x720 | 24 fps | Standard delivery unless the film brief explicitly requires another profile |
| Blender still assets | At least 1280x720; higher when useful | N/A | Preserve detail for pan/zoom and final 720p composition |
| Blender animated inserts | Shot-specific; normally 720p | 24 fps | Only essential character/action shots |

A 4.5-minute film at 24fps contains 6,480 output frames. This is the final timeline frame count, **not** a requirement to render 6,480 Blender frames. Still-image scenes are animated in the 6,480-frame final composition by the motion/encoding pipeline.

480p is a proxy/test profile, not an automatic final-quality target. Avoid enlarging low-resolution text or detailed artwork into the 720p master; render still assets at final or higher resolution. The final master is 720p/24fps unless a project-specific brief overrides it.

## 3. Scene classification contract

Every scene in `film.json` (or the project's equivalent timeline manifest) must declare:
- stable scene ID and order;
- duration and frame range;
- rendering mode: `still`, `image_motion`, `blender_animation`, or `hybrid`;
- source asset(s), asset dimensions and content hash;
- camera/motion treatment and transition in/out;
- text overlays, exact copy, language and safe-area constraints;
- voiceover/audio cues and mix intent;
- quality requirements and review status.

### Decision rules
- If the subject can remain visually still while the camera moves, prefer a still + HyperFrames/FFmpeg.
- If a character must visibly change pose or travel through space, use a short Blender animation insert.
- If only a few seconds of real animation are needed, render only that shot; do not animate the entire film around it.
- Never fake complex character movement with a simple zoom and call it animation.
- Reuse approved assets and cached outputs when their source hash and render settings are unchanged.

## 4. Blender still/animation benchmark protocol

- Compare Eevee still-render quality at 16 and 48 samples on the same representative scene, camera, resolution, color management and lighting.
- Inspect exposure, shadow detail, material readability, aliasing, edges and text/subject legibility; choose the lowest sample count that passes visual QC.
- For true animated inserts, benchmark a representative contiguous frame sample with actual per-frame progress logs. Also inspect representative keyframes across the shot to catch camera/pose problems.
- Record Blender version, render engine, sample count, resolution, frame rate, runner CPU/RAM, GPU/device/renderer evidence, elapsed time, average seconds/frame, output size and FFprobe results.
- Do not assume GPU acceleration from EGL library presence alone. Record actual renderer/device evidence.
- The prior 20-frame Blender benchmark (run #8) measured 603.2 seconds total, 30.16 seconds/frame, and projected about 150.8 minutes for 300 frames at its tested settings. It produced a technical H.264/720p/30fps QC pass, but the inspected image was materially underexposed. This is a warning baseline, not a target and not proof that all Blender scenes will have the same cost.
- Never launch a long/full Blender render based on an unrepresentative 2-frame smoke test.

## 5. HyperFrames / FFmpeg production contract

Use HyperFrames/GSAP and FFmpeg for:
- still-image camera movement (pan/zoom/push/pull);
- approved parallax/depth effects where source layers support them;
- fade, crossfade, wipe and scene transitions;
- animated Hindi/English typography, titles, lower-thirds and subtitles;
- narration, music and sound-effect placement, ducking and final audio mix;
- final timeline assembly, frame-rate/resolution normalization and encoding.

Devanagari text must use a verified bundled font and be checked for shaping, matras, conjuncts, clipping, safe margins and readability. Typography is editorial content, not decoration: wording and timing must match the narration/storyboard.

## 6. Parallel execution and GitHub Actions policy

- Start with **5–8 concurrent scene jobs** for the first real test. Increase only after observing runner capacity, queue behavior, artifact transfer, rate limits, repository usage and account-policy compliance.
- A 20-job fan-out is an upper-bound experiment, not the default. It is not a promise that 20 jobs will always start immediately or finish faster.
- Each job must be isolated by scene ID and write to a unique artifact/cache key. No shared mutable output directory across workers.
- Keep worker count configurable; do not hardcode 20 as a mandatory concurrency setting.
- Public repository Actions usage must remain compliant with GitHub's current terms and fair-use rules. Do not use public Actions as an assumed unlimited general-purpose render farm. If policy or quota risk is unclear, use a smaller test or stop and report the blocker.
- No paid runner, paid API, new credential, or paid external rendering service without explicit user approval.
- Preserve only necessary, time-bounded artifacts; do not publish private or unreleased creative assets publicly.

## 7. Cache and incremental rebuild contract

- Cache key must include scene ID, source asset hashes, scene manifest hash, renderer/tool versions, resolution, sample count, color settings and relevant render parameters.
- Re-render only scenes whose inputs or settings changed.
- A cache hit must still verify the artifact exists and matches its recorded checksum.
- Never reuse a stale artifact after a source/setting change.
- Record SHA-256 for rendered stills, animated inserts, scene outputs and final master.

## 8. First-minute acceptance gate

Before a full film render:
1. Build a representative 60-second mixed-mode test, not a still-only or Blender-only test.
2. Include still-image motion, at least one transition, Hindi typography, voiceover/audio, and a real Blender animated insert only if the selected minute genuinely needs it.
3. Run 480p/24fps proxy first; measure actual scene render, encoding, artifact transfer and total wall-clock time.
4. Compare Blender still samples 16 vs 48 and record image quality evidence.
5. Inspect brightness/exposure, contrast, composition, motion smoothness, text shaping/readability, audio levels/sync, black/frozen frames and frame rate.
6. If proxy passes, produce the same minute at 720p/24fps and compare quality/runtime.
7. Only after this evidence should the planner estimate the full film runtime. Estimates such as 15–40 minutes are hypotheses until measured; never report them as guaranteed.
8. Save MP4, source manifest, per-scene outputs, logs, QC JSON, review images and SHA evidence as a time-bounded artifact.

## 9. Technical and creative quality gates

Technical PASS requires, as applicable:
- expected duration/frame count and constant target frame rate;
- expected resolution, codec, pixel format and audio streams;
- successful FFprobe checks;
- no unintended black/frozen frames, missing scenes or A/V sync failures;
- valid Devanagari shaping and no clipped/unsafe text;
- successful checksum verification and reproducible scene manifest.

Creative PASS requires human review of composition, lighting/exposure, subject clarity, motion quality, transitions, typography, pacing, narration fit and overall visual consistency. Automated QC does not grant creative approval.

A technically successful render may still be creatively rejected. Never advance a director-approval gate merely because CI is green.

## 10. Register-first execution and approval rules

All future changes follow:
**REGISTER → IMPLEMENT → VERIFY → COMMIT → REPORT.**

- Register the plan and acceptance criteria before code or workflow changes.
- Implement one bounded vertical slice at a time.
- Verify with real logs/artifacts, not documentation or mocked tests alone.
- Commit the evidence and report the exact commit/run/artifact references.
- Keep each production block/scene independently reviewable.
- Do not start downstream blocks or final assembly when the current required creative gate is not approved.
- User approval of this pipeline constitution authorizes adopting the method; it does **not** constitute creative approval of any film scene, nor permission for paid services, public release, or destructive actions.

## 11. Current Shaurya Bhawan status carried forward

- The latest registered Block 01 visual review in the project register is **CREATIVE QC: NOT APPROVED** because the reviewed output did not depict the required cinematic architectural hero scene; it showed an abstract radial/geometric motif. HyperFrames lint also reported an error requiring investigation.
- Therefore this constitution is adopted as the production method, but Block 01 remains a creative rework gate. Do not begin Blocks 02–27 or final assembly until Block 01 is corrected, technically checked, visually inspected and approved by the user.
- The separate Blender 20-frame benchmark is historical performance evidence only; it does not supersede the latest Block 01 creative review or approve the scene.

## 12. Required evidence in every production report

Report these fields:
- **IMPLEMENTED**
- **INTEGRATED**
- **REUSED**
- **TEST EVIDENCE**
- **SECURITY & EXECUTION-BOUNDARY EVIDENCE**
- **SHA / RUN / ARTIFACT**
- **BLOCKERS**
- **TECHNICAL QC** and **CREATIVE QC** separately

Use GREEN / PARTIAL / BLOCKED only when supported by evidence. No percentage progress unless it is derived from actual completed scene/frame/job evidence and the denominator is stated.
