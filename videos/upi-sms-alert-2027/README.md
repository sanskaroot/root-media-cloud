# UPI SMS Alert — full-length video source package

- Format: 1080×1920 portrait, 30fps, H.264.
- Duration: 79.03 seconds, 37 storyboard shots.
- Source composition: `index.html`; shot plan: `storyboard.md` / `storyboard.json`.
- Original vector illustrations: `assets/*.svg`.
- Animation: GSAP scene choreography with camera push/pull, background and grid drift, ring rotation, subject parallax, staggered Hindi typography and clean scene handoffs.
- Typography: Noto Sans Devanagari (loaded from Fontsource CDN in the current composition).
- No user narration/voice is included. The cloud workflow creates both a silent master and a separate temporary synthetic non-narration sound-bed review copy. The sound-bed copy is not the final voice mix.
- All rendering, frame extraction, FFprobe QC and artifact packaging run on GitHub-hosted Ubuntu; no laptop render required.

## Cloud production workflow
The feature-branch workflow `.github/workflows/upi-sms-alert-8s-preview.yml` now renders the complete 79.03-second timeline. It runs HyperFrames doctor/lint/validate-or-check/inspect-or-snapshot, renders the full composition, exports review frames/contact sheet, checks media properties and black frames, computes SHA-256, and uploads both MP4s plus evidence as a 3-day GitHub Actions artifact.

## Acceptance
A successful workflow run and automated QC are necessary but not sufficient. Review the full contact sheet and representative frames before calling the video production-final. No YouTube publishing or external deployment is part of this workflow.
