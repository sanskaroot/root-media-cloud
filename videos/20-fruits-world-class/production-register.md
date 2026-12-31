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


## Additional engine audit — 2026-12-31
- Inspected `.github/workflows/wan22-doc-1min-voiced.yml` and `tools/wan22-modal/build_wan22_doc_voiced.py`.
- This is not a valid renderer for the requested film: it consumes the fixed `wan22_doc_raw_352x640.mp4` input (the checked-in asset is 3,986,976 bytes), runs a fixed 12-line nature-science narration in 12 × 5-second slots, and outputs a 1-minute 9:16 video. It does not accept this project's 20-fruit script, storyboard, or 5:41 timeline.
- The workflow's own release notes mention a Modal H100 generation cost of approximately US$0.29 for that separate 1-minute source. This is a paid path and is not authorized for this project; no paid call was made.
- No GitHub workflow-dispatch action is exposed by the connected GitHub tools. A run was not triggered, and no MP4/QC result is claimed.
- Next valid implementation must use the registered v7.4 engine with a dedicated 16:9 scene package and a verified asset-generation path, or obtain explicit approval for a priced generation route. Reusing the unrelated 1-minute Wan asset would be a false completion and is prohibited.


## User-approved production execution — 2026-12-31
- **User approval:** Use the existing registered Maya2 Native v4 / Modal voice route for this film, accepting its minimal generation cost. Do not switch voice identity or provider.
- **Visual direction approved:** Create original fruit figures and whiteboard illustrations as SVG; no paid video-generation model is required for the fruit figures.
- **Engine lock:** Explainer Engine v7.4 only. Reuse the registered v7.4 Meta Muse / HyperFrames + GSAP architecture and FFmpeg finishing/QC. Do not route through Wan 2.2, another renderer, or an unrelated old MP4.
- **Scope:** Original 16:9 bilingual learning film; 20 distinct fruit scenes; English spelling + Hindi name; paired whiteboard and fruit demonstration visual treatments; full narration from the existing project script.
- **Execution boundary:** Modal voice call may be made only from the GitHub Actions workflow using the existing repository secrets. No secret values may enter source, logs, artifacts, or chat. No new secret or paid visual API.
- **Acceptance:** final MP4 must exist, full-decode, pass duration/codec/resolution/audio checks and motion QC. Do not claim completion before evidence.
- **Status:** APPROVED FOR IMPLEMENTATION. Render still pending.
