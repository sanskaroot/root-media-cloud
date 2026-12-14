# Production Status — Khan Sir Accident Short

**Date:** 2026-12-14
**Status:** BLOCKED — source extraction download step failed; correction registered.

## VERIFIED QA
- Root SOP `agent.md` read in full (blob SHA `e06c63648317dcbcc7f02cbe3a6041694d9f10f8`).
- QA run 49155266468 SUCCESS: narration fetch/probe, HyperFrames Doctor, Lint, Validate and Visual Inspect all passed.
- Structural/automated evidence only; no final MP4 or human visual/audio QC exists yet.
- Narration and composition duration: 91.946667s.
- No subtitles/captions/transcript overlays; concise scene-specific editorial labels only.
- Composition remains spatial previs/blockout, not premium-complete.

## DRAFT RENDER — TECHNICAL SUCCESS, CREATIVE REJECTION
- GitHub Actions run 49156008749; 2,759 frames; MP4 1080x1920, 30fps, H.264/AAC, 91.966667s; artifact 16693698438.
- SHA256: `5ac1fd4285df533fd61a69739f551fc09cd8e700ed3e5832dd295e463dbf9a89`.
- User rejected the creative result. Not accepted as final.

## SOURCE-FOOTAGE RE-EDIT — USER DIRECTION
- Release: `Khansir`, release ID `480714738`.
- Original MP4 asset ID `875956072`, 13,545,953 bytes, SHA256 `50903493460b95ca30ee2ca58c8ceed23df1e20800da5c7d69fb2e218f131b98`.
- Preserve original source and narration; isolate 3D reconstruction footage; exclude the speaking person; use HyperFrames + Three.js + GSAP, Blender only where it adds value; add licensed/credited real photos and stronger editorial text; expand narration with a fact-checked script before final synchronization.
- No paid tools/credits, destructive changes, or public publishing.

## EXTRACTION IMPLEMENTATION AND FAILURE
- Added `videos/khan-sir-accident/scripts/extract_reference_shots.py`: PySceneDetect cut detection, silent per-shot H.264 clips, midpoint thumbnails, JSON/CSV manifest and contact sheet.
- Added `.github/workflows/inspect-khansir-reference.yml` to fetch source and upload a short-lived inspection bundle.
- Run `49200599565` (commit `e1eb9e06cef53563bb72b8ccdbb9739331558416`) FAILED at source download; remaining steps skipped; no artifact produced.
- Exact failure from job log: GitHub API asset URL request returned HTTP 403. Release metadata confirms asset ID 875956072 is still uploaded and the browser download URL exists.
- REGISTERED CORRECTION: use the verified `browser_download_url` from the release asset metadata (direct public release URL) rather than the API asset endpoint in the workflow; retain exact byte-size and SHA256 verification. Then rerun and inspect the artifact before selecting any 3D shots.
- Scene detection alone does not identify speakers. Human contact-sheet/clip review remains mandatory before marking speaker footage excluded.

## CURRENT STATUS
- REGISTER: failure evidence and download correction recorded before implementation.
- IMPLEMENTED: extraction script and workflow exist in GitHub.
- TEST EVIDENCE: run 49200599565 FAILED at download (HTTP 403); no clips/artifact exist yet.
- FINAL: BLOCKED pending corrected source fetch, shot segmentation, human visual classification, re-edit, render and QC.


## SECOND EXTRACTION RUN — DOWNLOAD FIX VERIFIED, SCRIPT API BUG FOUND
- Run `49200975105` downloaded the original release asset successfully from the public release URL.
- Download integrity verified in runner log: 13,545,953 bytes; SHA256 exactly matches registered source hash `50903493460b95ca30ee2ca58c8ceed23df1e20800da5c7d69fb2e218f131b98`.
- FFmpeg/ffprobe and PySceneDetect/Pillow installation succeeded.
- Extraction failed in the Python script at scene iteration: `TypeError: 'int' object is not iterable`. PySceneDetect `SceneManager.detect_scenes()` returns a scene count; actual timecode pairs must be read using `SceneManager.get_scene_list()`.
- No artifact or clips were uploaded. This is a confirmed code bug, not a source download problem.
- REGISTERED NEXT FIX: use `manager.detect_scenes(video)` followed by `manager.get_scene_list()`; retain fallback for no detected cuts; rerun the same workflow and inspect the artifact. Do not classify speaker removal complete until contact-sheet/clip review.


## THIRD EXTRACTION RUN — SUCCESS + HUMAN CONTACT-SHEET CLASSIFICATION
- Run `49201147394` SUCCESS, commit `4e67ebcc4ba2a305c63e714b6c4e175066b7eb1e`.
- Original source downloaded and integrity-checked against registered SHA256.
- Artifact `khan-sir-source-shot-inspection`, ID `16711624430`, 40,728,067 bytes; contains 14 silent H.264 shot clips, midpoint thumbnails, 32 timeline thumbnails, CSV/JSON manifests and contact sheet. Artifact retention expires 2026-12-17.
- Artifact downloaded and contact sheet reviewed. Confirmed speaker-only podcast shots: 002 (5.167–9.783s), 006 (23.233–29.050s), 013 (55.983–62.950s). These are excluded from visual selects.
- Candidate reconstruction/visual selects: 001 (0.000–5.167s, SUV road hook), 003 (9.783–12.250s, Bihar/Patna map), 005 (12.700–23.233s, Fortuner road/vehicle), 007 (29.050–35.467s, night highway follow), 008 (35.467–44.900s, aerial highway), 010 (45.117–47.500s, injured passenger close-up), 011 (47.500–50.750s, rescue arrival), 012 (50.750–55.983s, hospital). Shots 004 (0.45s), 009 (0.217s), 014 (0.12s) are too brief/dark/duplicative for primary use; keep only as source reference, not selected.
- Source footage includes baked-in Romanized captions and graphic arrows. These are part of the source pixels, not separate subtitle tracks. Reframe/crop or mask only where visually clean; do not pretend captions were removed.
- Audio was removed from every extracted clip. Original narration remains separate and unchanged.
- HUMAN REVIEW: speaker shots identified and excluded from the candidate visual list. This does not yet constitute full clip-by-clip motion QC or a finished re-edit.
- REGISTERED NEXT: build a curated selects package using shots 001, 003, 005, 007, 008, 010, 011, 012; produce a preview/contact sheet for those selects; then integrate as visual layers in the HyperFrames/Three.js/GSAP composition. Preserve source clips and original narration. No final render claim until visual/audio QC.


## CURATED SELECTS — FIRST VISUAL QC CORRECTION
- Curated-selects workflow run `49201448875` SUCCESS; artifact `16711914611` (14,442,615 bytes), seven-day retention.
- Eight candidate clips were generated and ffprobe-checked. Human visual review found shot 001 is split-screen and includes the speaking presenter in its lower half; therefore it is NOT approved for use as-is.
- REGISTERED CORRECTION BEFORE REBUILD: remove shot 001 from the approved selects. Keep shots 003, 005, 007, 008, 010, 011 and 012 only. Rebuild and re-inspect package. Source captions/arrow graphics remain burned into source footage and must be handled by framing/masking/editorial overlays, not falsely reported as removed.


## CURATED SELECTS V2 — VERIFIED SUCCESS
- Script correction commit `3efb9da1d8a1dac98119abe9f10f93a7b4edb228` excludes split-screen presenter shot 001.
- Workflow run `49201651574` SUCCESS; curated artifact `16713240298`, 13,058,403 bytes, SHA256 `f3ee7f3039eb9bdc3cd4659c88bbd6e205eecc94e9973512927ffaac5965915a`, expires 2026-12-21.
- Downloaded and inspected the rebuilt manifest: exactly 7 selected clips (source shots 003, 005, 007, 008, 010, 011, 012); each clip is silent and ffprobe-readable. Combined intended footage duration 39.716s.
- Speaker-only shots 002, 006, 013 excluded; split-screen presenter shot 001 excluded after visual QC.
- Selected material includes Bihar/Patna map, Fortuner, night highway, truck/fog, injured passenger reconstruction, rescue arrival and hospital.
- LIMITATION: original Romanized captions and graphic arrows are burned into source video pixels; they are still present in these selects. Next production stage must creatively mask/crop/reframe or replace these elements where appropriate, then integrate selected footage into HyperFrames/Three.js/GSAP scenes with the existing narration.
- Current state: curated source footage extraction VERIFIED; cinematic re-edit/render NOT YET IMPLEMENTED; final MP4 NOT YET CREATED or QC-approved.


## RE-EDIT IMPLEMENTATION PLAN — REGISTERED BEFORE CODE
- Objective: integrate only the seven human-reviewed silent source selects into the existing portrait HyperFrames/Three.js/GSAP composition; preserve narration track and 91.946667s master duration.
- Approved source footage shots: 003, 005, 007, 008, 010, 011, 012. Excluded speaker shots 002/006/013 and presenter split-screen 001.
- Implementation order: (1) fix selects package contact-sheet path and retain per-clip probes; (2) add deterministic media staging workflow to place verified clips under the project assets path without committing binary renders; (3) integrate footage as timed visual planes/textures in Three.js with controlled camera framing and masks/crops where possible; (4) keep typography and existing original narration; (5) run HyperFrames doctor/lint/validate/render, inspect scene snapshots and audio-video QC.
- Constraints: no subtitle/transcript overlay, no paid tools, no publishing, preserve original release assets. Burned-in Romanized captions/arrows cannot be assumed removable; frame/crop only when visual content remains legible.
- Completion gate: no GREEN/final claim until rendered MP4 exists and scene/audio QC is reviewed. Current work remains implementation-in-progress.


## RE-EDIT IMPLEMENTATION — CODE INTEGRATED, RENDER NOT YET VERIFIED
- Plan registered first: commit `2025157edb81c2407ed786a30e919cb5544a30ed`.
- Curated selects contact-sheet workflow bug fixed: commit `d2709d8edf3062e6b8e63afbf2dba9ca262f7d96` (now references approved shot 003, not excluded shot 001).
- Timed source-footage layers added to `index.html`: commit `d6f29cbf0afe00d8cde0e822821c6dfcd6dac0b5`. Seven local silent video assets are layered above Three.js environment and below editorial typography/vignette. GSAP seek-time callback synchronizes clip visibility/playback/currentTime to scene intervals. Footage windows: Fortuner 13.712–18.380s; map 18.380–23.048s; night highway 32.383–37.051s; aerial highway 37.051–41.719s; injury 65.058–69.726s; rescue 69.726–74.394s; hospital 74.394–79.062s.
- Draft render workflow updated: commit `a81f28f62887534c2111de5e59356cfc4fbe7fdb`. It downloads and verifies the original source by byte count + SHA256, regenerates seven silent selects, stages them under `assets/source-selects/`, then runs HyperFrames Doctor/Lint/Validate/Inspect and draft render.
- BLOCKER: this GitHub integration exposes read/write repository and Actions run/artifact inspection, but no workflow-dispatch action. GitHub App/API-created commits do not automatically trigger Actions runs. Latest workflow run list shows no new draft render run after the changes. Need a manual workflow dispatch in GitHub Actions or a connected tool with workflow-dispatch permission to execute the render.
- TEST EVIDENCE: source footage clips individually generated and ffprobe-verified in run `49201651574`; new footage-layer integration has not yet been browser-rendered or inspected. Do not call this finished.
- CURRENT: IMPLEMENTED code + workflow staging; PARTIAL verification; final MP4/render QC BLOCKED pending Actions execution.


## 2026-12-14 — HyperFrames lint repair applied; cloud dispatch still pending
- Registered repair first: commit `b40f60fc6426775dd6d25e2cacb5fe6530f59e22`.
- Failure evidence inspected from Khan Sir Draft Render run `49202143883`, job `151361970755`: original source download + SHA256 and narration download + SHA256/duration succeeded; HyperFrames Doctor succeeded; lint failed on 7 source-video elements missing `data-start`. The 19 timed editorial sections also lacked `class="clip"` (warnings).
- IMPLEMENTED: added timeline metadata to all 7 footage videos, preserving their existing windows (map 18.380s; Fortuner 13.712s; night 32.383s; aerial 37.051s; injury 65.058s; rescue 69.726s; hospital 74.394s); added `clip` class to all 19 editorial sections.
- Code commit: `8f60e54961211ae8fec67b3844ee4b6f7113fdb`.
- TEST EVIDENCE: local patch consistency checks passed (7/7 video metadata, 19/19 editorial clip classes). A push-event run lookup for the repair commit returned no workflow run; GitHub connector does not expose workflow-dispatch. No new MP4 exists yet.
- CURRENT: IMPLEMENTED repair; render remains BLOCKED until workflow `Khan Sir Draft Render` (workflow ID `452631117`) is manually dispatched in GitHub Actions. After dispatch, inspect render artifact, ffprobe and visual/audio QC before GREEN.
