# Chapter 3 — Sectors of the Indian Economy

Date: 2026-12-25
Status: SOURCE REGISTERED + STORYBOARD DRAFTED — narration/render implementation pending

## User-approved production brief
- One complete English-language educational documentary video.
- Narration: one consistent, pleasant English TTS voice, generated as one continuous narration track where practical.
- Final output: 1280×720 (720p), 30 fps, H.264/yuv420p, AAC 192 kbps.
- Visual approach: cinematic Sanskar host plus deterministic full-screen educational boards. Use HyperFrames + GSAP for typography, transitions, camera-like motion and visual sequencing; use Three.js selectively for meaningful 2.5D/3D explanatory scenes; use FFmpeg/RME for final assembly.
- Every topic, line, figure, table, MCQ, answer and explanation in the supplied source must be represented on screen and covered in narration. No omissions, silent truncation, clipped text or unreadable dense layouts.
- One complete video only; no chapter splitting into separate deliverables.
- Free-first. No paid services, new credentials, public publishing or destructive changes without separate approval.

## Source preservation
- Store the user-provided source script in `production/sanskaroot-kids/chapter-03/source.md` without silently rewriting factual claims.
- Create a separate editorial/fact-check ledger for questionable or conflicting claims; retain the original text and explicitly annotate any proposed corrections.
- The source includes all five economic sectors; primary-sector revolutions and summary table; GDP contribution table; secondary-sector employment trends; sunrise sectors; organized/unorganized comparison; six questions; answer key and full explanations.
- Known internal source conflict to review before final educational narration: Q1 answer key marks (a), while its explanation lists all three causes and therefore supports (d). Q3 wording/options may permit multiple correct answers. Do not silently alter; resolve in an editorial ledger and keep source wording available.

## Storyboard and production architecture
1. Build a line-by-line source inventory and stable content IDs.
2. Build a single English narration script covering every source content ID, with simple child-friendly explanations and examples; retain all original facts/tables/questions.
3. Generate one consistent English TTS narration track; select the clearest natural-sounding free-first voice available in the RMC environment, and record exact voice/model/settings.
4. Create full-screen HTML/CSS learning boards for all text-heavy material and exact tables; animate every heading, bullet, row and key figure using HyperFrames + GSAP.
5. Add a limited number of high-quality cinematic host/key visual scenes; use Three.js for selective 2.5D/3D only where it improves understanding, not as decoration that competes with reading.
6. Use a coherent visual language, readable typography, strong color contrast, meaningful motion, smooth transitions and safe margins.
7. Assemble one continuous 720p video with RME/FFmpeg, narration-led timing and synchronized captions.
8. Validate source coverage, TTS continuity/pronunciation, board legibility, timing, audio sync, frame dimensions/codecs and full decode.

## Acceptance gates
- Source file read-back matches the supplied content and includes every section/table/question/solution.
- Content inventory has no unassigned source lines or data values.
- Narration script maps every content ID; no topic is skipped.
- All tables are fully represented; dense data may span multiple animated boards but must not be dropped.
- Every MCQ, option, answer and explanation is visible and narrated.
- English narration uses one consistent voice and has no missing/corrupt segments.
- HyperFrames/GSAP animation is smooth and does not compromise readability; Three.js scenes remain purposeful and performant.
- Final file is exactly 1280×720 at 30 fps, H.264/yuv420p with AAC 192 kbps; FFprobe metadata and full FFmpeg decode pass.
- One final MP4 only; no public upload without separate authorization.

## Current status
- REGISTERED: Chapter 3 production brief and content-preservation requirements.
- SOURCE: pending commit/read-back verification.
- SCRIPT/STORYBOARD/TTS/RENDER: not yet implemented.
- TEST EVIDENCE: no render or QC claimed yet.


## Progress update — 2026-12-25
- Source saved: `production/sanskaroot-kids/chapter-03/source.md` (complete user-provided source; read-back verified; 18,057 characters).
- Storyboard saved: `production/sanskaroot-kids/chapter-03/storyboard.md` (S00–S13 coverage map; includes all source sections and all six questions/solutions).
- Editorial ledger saved: `production/sanskaroot-kids/chapter-03/editorial-fact-check.md` (Q1/Q3 ambiguity, revolution attribution checks, GDP/GVA denominator caution and initial official-source references).
- Master index updated in `REGISTER.md` before source implementation.
- Existing RMC workflows inspected: HyperFrames CLI 0.10.18 and GSAP 3.14.2 are already used in repository; existing HyperFrames/GSAP and Sanskaroot Kids 20s examples are reusable references, not proof of a full Chapter 3 render.
- **Current status:** SOURCE SAVED / READ-BACK VERIFIED; STORYBOARD DRAFTED; FACT-CHECK OPEN. English TTS generation, full HyperFrames + GSAP + selective Three.js composition, 720p render and QC are still pending. No final MP4 is claimed.


## Progress update — exhaustive cinematic storyboard V2 — 2026-12-25
- Storyboard expanded to a board-by-board production blueprint with 65 numbered board concepts, full line coverage ranges, visual direction, narration requirements, transition choreography, table-splitting rules, timing policy and acceptance gate.
- Coverage manifest created: production/sanskaroot-kids/chapter-03/coverage-manifest.json.
- Inventory: 230 non-empty instructional source lines and 163 table cells. Every inventory record has a stable source line ID, planned board mapping and narration segment ID. Current status is mapped-pending-script-and-render, not rendered/verified.
- All six MCQs, options, answer key and complete solutions are explicitly covered. Q1 and Q3 editorial issues remain flagged; original source remains unchanged.
- Next: validator, narration script, voice selection/test, then implementation of the continuous 720p animated film renderer. Final MP4 is not yet produced.


## Coverage validator implementation — 2026-12-25
- Added standard-library validator: production/sanskaroot-kids/chapter-03/tools/validate_coverage.py.
- Added GitHub Actions coverage gate: .github/workflows/sanskaroot-kids-chapter03-coverage.yml (read-only contents permission; no secrets, TTS, rendering or publishing).
- First Actions run ID 51756072527 completed with failure caused by escaped board-ID regex patterns. Validator code has been corrected and the master register records the failure honestly.
- The corrected validator has not yet produced a verified green Actions run. Coverage validation therefore remains PARTIAL.


## Narration script and integrity validator — 2026-12-25
- Generated narration-script.md: 230 source-linked segments, including 227 spoken segments and 3 non-spoken Markdown table separators.
- Updated coverage-manifest.json with narration script path/blob SHA and voice-review pending status.
- Extended validate_coverage.py to validate source lines, table cells, narration segment headers, exact source text, board mapping and script blob SHA.
- GitHub Actions rerun is pending; do not report the extended gate as green until its output is checked.


## Narration and film renderer implementation — 2026-12-25
- Added `tools/generate_narration.py`: Edge Neural TTS, one consistent `en-US-AriaNeural` voice, source-linked VO segments, continuous MP3 and measured timing manifest.
- Added `tools/build_composition.py`: 65-board 1280x720 composition, GSAP transitions, selective Three.js background scene, exact source text cards and structured table display.
- Added `.github/workflows/sanskaroot-kids-chapter03-film.yml` to generate narration, render with HyperFrames, mux with FFmpeg, verify FFprobe metadata/full decode and upload a private 14-day workflow artifact.
- Execution is cloud-first. No paid voice API, credentials, public upload or 1080p output.
- TTS/render/QC remain pending until GitHub Actions returns a successful run and the MP4 artifact is verified.


## Active film pipeline run — 2026-12-25
- Corrected markdown parsing regexes in the composition builder before latest workflow checkout.
- Latest workflow run 51757120559 is executing: dependency installation started; narration, render and QC pending.
- Superseded run 51756989704 was cancelled before TTS generation and produced no output artifact.
- Status remains PARTIAL until one continuous MP4 passes FFprobe and full decode.


## HyperFrames failure diagnosis and corrective batch — registered before implementation — 2026-12-25
- Failed workflow run: 51757206578; job: 160003697381.
- Successful stages: dependency installation, 230-record narration inventory check, complete English narration generation, 65-board composition build.
- Blocking stage: HyperFrames lint. Exact errors: (1) `Math.random()` makes Three.js particle placement nondeterministic; (2) `requestAnimationFrame` uses wall-clock timing and cannot synchronize with HyperFrames frame capture/GSAP timeline. FFmpeg mux, FFprobe/full decode and artifact upload were skipped.
- Additional lint diagnostics: 131 warnings, including nested board markup warnings; review these and remove avoidable warnings where the composition contract permits.
- Registered remediation: deterministic seeded particle coordinates; remove requestAnimationFrame; drive Three.js scene rendering from GSAP timeline updates; add static guards and run the exact pinned HyperFrames lint before any full render.
- No new full render until lint passes. Keep 230 source records/163 table cells and narration intact. No public upload, paid service, secrets or 1080p.
- Status: PARTIAL. No final MP4 produced or verified.


## Deterministic HyperFrames renderer remediation — implementation — 2026-12-25
- Failure diagnosis from run 51757206578: two lint blockers, `non_deterministic_code` for `Math.random()` and `requestanimationframe_in_composition` for wall-clock `requestAnimationFrame()`. Narration synthesis and composition build had succeeded; render/mux/QC/artifact were skipped.
- Implemented deterministic seeded Three.js particle coordinates and removed requestAnimationFrame. Three.js rendering is now attached to GSAP root timeline update/start callbacks.
- Split the 65 boards into individual child HTML compositions under `renderer/boards/`, mounted as 65 empty root timeline clip elements via `data-composition-src`; each clip has the `.clip` class.
- Added builder assertions for 65 unique clips, deterministic APIs, positive durations and narration-aligned total duration.
- Added Actions preflight to validate child composition count, mount count, IDs, deterministic APIs, audio presence and narration/timeline duration. HyperFrames lint now runs as its own mandatory gate; render is a separate downstream step and cannot start on lint failure.
- **Verification pending:** this code is committed, but the new Actions run has not yet proved HyperFrames lint/render compatibility. Continue to report PARTIAL until one MP4 artifact passes FFprobe metadata checks and full decode.
- Preserve original source, all 230 source-linked narration records and all 163 table cells. No public upload, paid services, credentials or 1080p.


## HyperFrames child-composition schema refinement — registered before correction — 2026-12-25
- The new 65-board split must meet the exact HyperFrames mount contract: host `data-composition-id` must match the child root ID; host requires `data-composition-src`, `data-start`, `data-duration`, `data-track-index`, `data-width` and `data-height`.
- Child HTML will use a `<template>` containing one root with matching composition ID, dimensions, styles and content. Static child roots will be marked `data-no-timeline`; the parent root timeline remains responsible for transitions and the deterministic Three.js scene.
- Strengthen preflight to verify every host/child ID pair, template root, dimensions, track index and timing before HyperFrames lint/render.


## HyperFrames schema-conformant 65-board composition — implementation — 2026-12-25
- Each board is now a separate template-based HyperFrames sub-composition. All 65 host clips include matching composition ID, source path, timeline start/duration, track index and 1280x720 canvas dimensions.
- Each child root uses the same composition ID as its host and registers its own paused GSAP timeline for title, accent and content entrance. Parent GSAP timeline spans the full narration and drives deterministic Three.js scene updates.
- HyperFrames owns clip visibility from data timing; removed script-based host visibility toggles. GSAP vendor bundle is copied into `renderer/boards/vendor/` so child script paths stay within project root.
- Builder checks every host/child ID pair, template wrapper and GSAP timeline registration. Workflow preflight checks all 65 mounts and children, timeline/audio duration alignment, and narration file presence before HyperFrames lint.
- Run 51757989429 was cancelled during dependency setup while successive corrective commits were landing; it did not validate the final version. Final run pending. No MP4 produced.


## Final renderer run hygiene — registered before implementation — 2026-12-25
- Generator will clear only stale generated `renderer/boards/BRD-*.html` files before writing the current 65 child compositions. This avoids accidental stale composition discovery on reused workspaces; vendor bundle and unrelated assets are preserved.
- After this small hygiene change, let one final PR-triggered run validate the latest builder and workflow together. Do not push more commits while it is running.


## Final media QC correction — registered before implementation — 2026-12-25
- QC currently reads `avg_frame_rate` while FFprobe requests only `r_frame_rate`; this mismatch would cause a false QC failure. Request both fields and assert the available average frame rate.
- Correct the audio sample-rate label to 48 kHz and assert the final MP4 duration is within 0.5 seconds of the measured full narration duration, preventing silent voice truncation by `-shortest`.
- Record this as a pre-acceptance correction; no final MP4 is accepted without these checks.


## Final QC implementation and integrated run — 2026-12-25
- FFprobe now requests `avg_frame_rate` as well as `r_frame_rate`; the 30fps check reads the emitted average frame-rate field.
- Audio sample-rate label corrected to 48 kHz. Added a final MP4 duration check against the complete measured narration duration with 0.5-second tolerance to prevent silent narration truncation.
- Builder prints explicit evidence for all 65 HyperFrames child-composition mounts, matching IDs, templates, dimensions, tracks and child GSAP timelines.
- Integrated final workflow run 51758385638 is pending/queued. Status remains PARTIAL until all render and media QC gates pass and the artifact is verified.
