# Production Status — Khan Sir Accident Short

**Date:** 2026-12-14
**Status:** PARTIAL — source-footage re-edit registered; source isolation and new creative render pending.

## VERIFIED QA
- Root SOP `agent.md` read in full.
- QA run 49155266468 SUCCESS: narration fetch/probe, HyperFrames Doctor, Lint, Validate and Visual Inspect all passed.
- Structural/automated evidence only; no final MP4 or human visual/audio QC exists yet.
- Narration duration and root composition duration: 91.946667s.
- No subtitles/captions/transcript overlays; concise scene-specific editorial labels only.
- Composition remains spatial previs/blockout, not premium-complete.

## RECOVERED TRIGGER METHOD
- Prior HyperFrames v2 cloud benchmark (2026-12-11): run 47968758473, 15s/360 frames, 8/8 QC checks (historical evidence).
- Recovered activation route: push a workflow change to the default `main` branch so its scoped `push` trigger starts the cloud job.
- Register-first plan commit: `d88b995378cfe79544b387913caa2ae8b3052381`.
- Added a narrowly scoped `push` trigger for changes to `.github/workflows/khan-sir-draft-render.yml`, retaining `workflow_dispatch` backup.
- Trigger/workflow commit: `f28d229acf1555ffabb2d3bd1058d52a160ba293`.

## DRAFT RENDER — VERIFIED COMPLETE
- GitHub Actions run: `49156008749`; job `draft-render` SUCCESS.
- HyperFrames rendered 2,759 frames; capture, encode and assembly completed.
- MP4: 1080x1920, 30fps, H.264 + AAC, 91.966667s, 8,994,320 bytes.
- Render time: 12m 24.9s; SHA256 `5ac1fd4285df533fd61a69739f551fc09cd8e700ed3e5832dd295e463dbf9a89`.
- Artifact: `16693698438`, https://github.com/sanskaroot/root-media-cloud/actions/runs/49156008749/artifacts/16693698438
- This was a technically successful render but the user rejected the creative result; it is not accepted as final.

## SOURCE-FOOTAGE RE-EDIT — REGISTERED PLAN (2026-12-14)
- Source release: `Khansir` (release ID `480714738`). Original reference MP4: `vidssave.com.Khan.Sir.Accident.3D.by.Professor.Of.How.720P.mp4` (13,545,953 bytes; SHA256 `50903493460b95ca30ee2ca58c8ceed23df1e20800da5c7d69fb2e218f131b98`).
- User direction: isolate the original 3D reconstruction footage into clean reusable segments; exclude/remove the on-camera/podcast speaker; retain the original narration recording `khansiracc.m4a` as the audio source.
- Planned pipeline: inspect source shot-by-shot; create a cut map with in/out timecodes; extract 3D-only clips; use these as visual references/source plates in HyperFrames + Three.js + GSAP, with Blender only where a true 3D rebuild materially improves a shot; add real licensed/credited photos and editorial text; expand/rewrite narration duration only after the user approves the expanded script; synchronize the final timeline to that narration.
- Preserve original release assets; create a separate working directory and new outputs. No overwrite or deletion of original footage.
- Before final rendering: preview the extracted clips and storyboard; confirm no talking-head footage remains; check real-photo sources/credits; render draft and inspect snapshots/audio.
- No paid tools/credits, billing, destructive action, or public publishing.

## CURRENT STATUS
- REGISTER: source-footage re-edit plan recorded before implementation.
- IMPLEMENTED: original reference and narration asset identified in `Khansir` release; previous draft render technically completed but creatively rejected by user.
- TEST EVIDENCE: run 49156008749 SUCCESS; 2,759 frames rendered; MP4 1080x1920/30fps/91.966667s; artifact uploaded.
- SOURCE EXTRACTION: not started; awaiting source download and shot-level inspection.
- FINAL: BLOCKED pending source-footage segmentation, re-edit, render and human QC.


## SOURCE-FOOTAGE INSPECTION PIPELINE — REGISTERED
- Reuse existing .github/workflows/inspect-khansir-reference.yml; it already fetches the exact release asset by registered asset ID 875956072 and verifies the expected byte size.
- Extend inspection to detect shot boundaries, extract each source shot as a separate video-only clip (no source speech/audio), create a timestamped CSV/JSON manifest and contact sheets, and upload a short-lived inspection artifact.
- Human visual review will classify each shot as 3D reconstruction / talking-head or podcast / other. Only 3D reconstruction shots will be selected for the new edit; speaker shots will be excluded.
- After visual review, commit the selected clip timecodes, source provenance and a reproducible extraction manifest. The final build will re-fetch the immutable original release asset and regenerate the selected clips; no large binaries will be committed to Git.
- No VideoDB/Runway paid usage: connected VideoDB account has no remaining upload or video-analysis allowance; no credits will be added.
