# UPI SMS Alert — Cinematic Production

## Registered source
- Narration: public GitHub Release asset `Suraj-asset/upisms.m4a`.
- Source storyboard: 37 narrative beats from `videos/upi-sms-alert-2027` historical package commit `5755c0293d52d19789a07f1eb7b69a0d73eb5d15`.
- Output: portrait 1080x1920, 30fps H.264/AAC.

## Implementation
- `build.mjs` deterministically generates 37 shot-specific SVG files and a 37-scene HTML composition.
- GSAP animates camera-like push-ins, rotations and layered motion.
- Three.js provides depth particles, a 3D camera and orbital geometry.
- Audio duration is measured by FFprobe in CI and passed to the scene generator.
- The provided narration is muxed as the final audio track; no synthetic narration is used.

## Acceptance gates
1. Confirm the downloaded voice SHA-256 against the release metadata.
2. Generate exactly 37 unique SVG files; compare file hashes to ensure no repeated artwork.
3. Run HyperFrames doctor, lint and validate.
4. Render the silent visual master; mux the registered voice.
5. Verify final MP4 with FFprobe, black-frame scan, frame samples, duration and SHA-256.
6. Human visual review is required before calling the result creatively approved.

## Known limitations
- The initial generator divides the measured voice duration evenly among 37 beats. It is a timing scaffold, not speech-level alignment. A transcription/beat-alignment pass is required before final approval.
- Three.js and GSAP are loaded from public CDNs at render time; network availability is required.
- GitHub Actions execution and final artifact availability must be confirmed from an actual workflow run.
