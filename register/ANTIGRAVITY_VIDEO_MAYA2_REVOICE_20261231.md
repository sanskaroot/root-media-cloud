# Antigravity Video — Maya2 Native v4.0 Re-voice

Date: 2026-12-31
Repository: sanskaroot/root-media-cloud
Branch: main

## User intent
Replace the old sound in the existing 30.7 MB vertical video with the complete Maya2 Native v4.0 Hindi narration. Do not shorten or accelerate narration. Extend the visuals to the narration's full duration. Publish the final MP4 in a new GitHub Release.

## Exact inputs
- Source release tag: `wan22-doc-1min-voiced`
- Source MP4: `wan22-doc-1min-voiced-1080x1920.mp4`
- Source size: 30,741,323 bytes (30.7 MB)
- Maya2 audio release tag: `plant-thoughts-maya2-tts`
- Audio file: `plant-thoughts-maya2-hindi-tts.mp3`
- Audio size: 1,660,076 bytes

## Processing contract
1. Download only the exact release assets above.
2. Probe inputs and decode-check the Maya2 MP3.
3. Loop source video as necessary; map only its video stream and the Maya2 MP3 audio stream. Never map the source audio.
4. Do not use atempo, asetrate, or any narration-trimming operation.
5. Render H.264/AAC, source dimensions, 30fps, yuv420p; duration is the full narration duration.
6. Verify output duration against narration, video/audio streams, and full decode.
7. Publish MP4 and QC JSON to release tag `antigravity-maya2-revoice-final`.

## Execution boundary
- GitHub Actions and FFmpeg only.
- No Azure, paid APIs, new secrets, local rendering, or YouTube upload.
- Release creation is limited to this exact output.
- Do not report success until the workflow run and release assets are independently checked.

## Implementation and verified execution — 2026-12-31

Workflow: .github/workflows/antigravity-maya2-revoice.yml
Run: 52924995759 — completed / success.
Run URL: https://github.com/sanskaroot/root-media-cloud/actions/runs/52924995759

### Source and replacement assets
- Source video Release: wan22-doc-1min-voiced
- Source MP4: wan22-doc-1min-voiced-1080x1920.mp4 (30,741,323 bytes)
- Maya2 TTS Release: plant-thoughts-maya2-tts
- Replacement MP3: plant-thoughts-maya2-hindi-tts.mp3 (1,660,076 bytes; 69.105 s; SHA-256 e13a4782f27e32e08871882ee9843bc1b59ffc121659fba6863f3e0697a27ef6)

### QC PASS
- Old source audio was not mapped; only source video stream + new Maya2 audio stream.
- Narration trimmed: false. Narration speed changed: false.
- Visual source looped to full narration duration.
- Final duration: 69.133 s; narration duration: 69.105 s; difference 0.028 s.
- Final streams: H.264 video, 1080×1920, 30 fps; AAC audio, 48 kHz mono.
- Full FFmpeg decode completed without error.
- Final output size: 35,816,344 bytes.
- QC JSON: antigravity-maya2-revoice-qc.json.

### Published Release
- Tag: antigravity-maya2-revoice-final
- Asset: antigravity-maya2-revoice-final.mp4
- QC asset: antigravity-maya2-revoice-qc.json
- URL: https://github.com/sanskaroot/root-media-cloud/releases/tag/antigravity-maya2-revoice-final

Implementation boundary: GitHub Actions + FFmpeg; no Azure, paid API, new secret, local rendering, or source-audio reuse.

Status: GREEN — workflow success, QC PASS, Release publication verified in job logs. YouTube upload is a separate SYA uploader operation and is not implied by this video Release.


## Final benchmark linkage and agent handoff — 2026-12-31
- **Upstream TTS register:** `register/MAYA2_NATIVE_V4_TTS_MASTER_REGISTER.md`; read it first for the locked Maya2 Native v4.0 / `suraj_maya2` / Hindi synthesis and mastering profile.
- **Upstream TTS run:** `52906412423`, Release `plant-thoughts-maya2-tts`, exact MP3 `plant-thoughts-maya2-hindi-tts.mp3`, 69.105s, 48 kHz mono, SHA-256 `e13a4782f27e32e08871882ee9843bc1b59ffc121659fba6863f3e0697a27ef6`.
- **Re-voice workflow implementation:** `.github/workflows/antigravity-maya2-revoice.yml`, implementation commit `cac765865cbc7f5c4d5fba428a8b72621d814ded`, run `52924995759`.
- **Verified final output:** Release `antigravity-maya2-revoice-final`, asset `antigravity-maya2-revoice-final.mp4`, 35,816,344 bytes, 69.133s, H.264 1080x1920 30fps + AAC 48kHz mono; full decode PASS; old source audio discarded; narration remained speed 1.0 and untrimmed.
- **Mistake/correction:** do not assume a 30.7 MB video is automatically the intended source; confirm the production register and exact Release asset. The registered source was `wan22-doc-1min-voiced-1080x1920.mp4`. Do not map its audio. Do not force narration to fit by speeding/trimming; loop the visual stream instead.
- **Re-voice implementation boundary:** existing GitHub Releases + GitHub Actions + FFmpeg only; no Azure, new credential, paid service, local render, retraining, or original audio reuse.
- **Separate YouTube step:** final Release publication does not mean YouTube upload. Follow `register/YOUTUBE_MASTER_RELEASE_TO_SYA_UPLOAD.md` and verify new `UPLOAD_SUCCESS` + `LEDGER_RECORDED`; do not treat `IDEMPOTENT_SKIP` as a new upload.
- **Status:** GREEN for TTS generation and video re-voice; YouTube upload is a separate operation and remains pending until its own evidence is verified.
