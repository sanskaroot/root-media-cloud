# Batch 9 HyperFrames Font and Clip Ownership Remediation

Date: 2026-12-11
Repository: sanskaroot/root-media-cloud
Branch: feat/production-library-render-e2e-batch9

## Evidence-led finding
After the manifest fixture digest correction, hosted run 48840439024 passed Story 13/13, Storyboard 15/15, Integration 20/20 and Render Adapter 14/14, generated the three-scene manifest and HyperFrames project, then failed HyperFrames lint.

Lint evidence:
- Blocking error: font_family_without_font_face for Noto Sans Devanagari. Installing the OS font alone does not make it available to HyperFrames cloud capture; the project must package and declare the font.
- Warnings: timed elements lack class="clip".
- Warnings: nested scene markup is flagged as a sub-composition candidate.

## Remediation plan
- Bundle a rights-cleared Noto Sans Devanagari font file inside the generated HyperFrames project's capture/assets/fonts directory.
- Use the runner's installed font source and convert to WOFF2 using the Ubuntu woff2 utility; do not fetch a third-party font from an unverified source.
- Add a matching @font-face declaration with the exact relative asset path and weight.
- Mark every timed scene element with class="clip".
- Re-run lint. Treat nested structure warnings as non-blocking only if lint passes and actual captured frames are visually inspected; if the runtime shows clipping/timing problems, refactor into supported sub-compositions.
- Continue to one-worker HyperFrames render, FFmpeg mux, ffprobe, A/V alignment, visible motion, black-frame scan, preview frames and SHA-256.

## Acceptance
No render acceptance until hosted MP4 exists, QC passes, and actual representative frames show correct Devanagari glyphs/matras and intended scene timing. Record exact Action run, artifact, MP4 SHA and frame review.

## Boundaries
Synthetic-only. GitHub-hosted Ubuntu 24.04, one worker. No paid APIs, credentials, private lesson assets, Suraj voice, TTS, publishing, deployment, RME/Windows Worker or BullRoot. No main merge.
