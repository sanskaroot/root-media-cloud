# Production Register — 20 Fruits World-Class Educational Film

**Status:** REGISTERED / PRODUCTION PENDING  
**Master register commit:** 74aa7fc2179c27cf75a81c9c413746c7b80d682c  
**Repository:** sanskaroot/root-media-cloud  
**Reference:** https://youtu.be/0YS0J3e-7vo  
**Target:** approximately 05:41, 20 fruit lessons.

## Required reads
- `Agent.md`
- `REGISTER.md`
- `register/MAYA2_NATIVE_V4_TTS_MASTER_REGISTER.md`
- `explainer-engine-v7/chatgpt-god-v7-4/build_chatgpt_god.py`
- `explainer-engine-v7/chatgpt-god-v7-4/god_engine.js`
- `explainer-engine-v7/meta-muse-v7-4/build_meta_muse.py`
- `explainer-engine-v7/meta-muse-v7-4/muse_engine.js`
- Relevant v7.4 workflow and successful run logs.

## Current findings
- Both v7.4 engine variants are registered in the repository.
- Existing v7.4 workflow baseline inspected: ChatGPT God v7.4 is a manual-only 720×1280 / 30fps reel workflow, with existing Modal voice generation, faster-whisper captions, HyperFrames lint/render, anti-static-frame QC and GitHub Release publication.
- The source video's aspect ratio must be verified before selecting the final composition. The reference structure appears to be landscape educational content; do not silently force a vertical crop.
- Existing v7.4 builders currently contain project-specific scene systems. Reuse the engine's registered timeline/render architecture, but do not replace unrelated project content or overwrite its existing assets.

## Production requirements
- Original bilingual script in `script.md`.
- Full sentence/word timestamp map generated from the final voice track.
- 20 accurate fruit whiteboard illustrations.
- 20 corresponding original farm/orchard demonstration scenes.
- Fixed presenter identity references and wardrobe continuity.
- Accurate English spelling and Hindi translation.
- Original music/SFX or licensed assets.
- Scene-by-scene snapshots at start/middle/end.
- Final MP4 full-decode and audio/video QC.
- Final GitHub Release with MP4 + ffprobe/QC JSON.
- Update this file and MASTER_REGISTER with evidence only after the corresponding stage succeeds.

## Cost and security gates
- Free-first. Reuse existing GitHub Actions and registered credentials only.
- No paid model/API calls or new credentials without a separate explicit approval after showing exact price.
- Never expose secret values.
- Do not publish to YouTube as part of video rendering. Upload is a separate task through the registered SYA path.

## Known blocker
The connected GitHub interface can write repository files and inspect Actions, but does not expose workflow dispatch. A manual workflow run cannot be claimed unless it appears in GitHub Actions. A safe push-triggered production workflow may be considered only after the production implementation and static/security validation are complete; otherwise provide the exact owner dispatch action.

## Completion report template
IMPLEMENTED / INTEGRATED / REUSED / TEST EVIDENCE / SECURITY & EXECUTION-BOUNDARY / SHA / BLOCKERS.
