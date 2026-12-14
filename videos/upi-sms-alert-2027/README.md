# UPI SMS Alert Short — render-ready source package

- Format: 1080×1920, 30fps, 36 shots, 79.03s provisional.
- Source: index.html; storyboard: storyboard.md / storyboard.json.
- Original vector art: assets/*.svg.
- No narration, TTS, music or audio included. User voice will be added after silent visual review.
- Noto Sans Devanagari is referenced; repository has no bundled font file. Install fonts-noto-core in render environment.

## Checks (not yet executed)
```bash
npm install
npx hyperframes doctor
npx hyperframes lint
npx hyperframes validate
npx hyperframes inspect --samples 15
```

## Render command — DO NOT RUN until explicit user approval
```bash
npx hyperframes render --fps 30 --quality standard --workers 1 --output renders/upi-sms-alert-silent.mp4
```
After voice delivery, retime shots/subtitles from the recording, then mix voice and sound design.


## GitHub cloud preview gate
The branch workflow `.github/workflows/upi-sms-alert-8s-preview.yml` runs the HyperFrames runtime checks and is limited to rendering seconds 0–8. It uploads logs, per-second review frames, contact sheet, MP4, ffprobe QC and SHA-256 as a short-retention Actions artifact. The preview uses a temporary synthetic tone only; narration is intentionally absent until the user's voice recording is supplied. Later shots are not part of this run.
