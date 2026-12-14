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
