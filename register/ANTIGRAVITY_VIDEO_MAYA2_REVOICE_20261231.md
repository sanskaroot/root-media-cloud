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

## Status
REGISTERED. Workflow implementation and execution pending.
