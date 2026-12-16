# UPI SMS Alert — Cinematic Production

## Registered source
- Narration: public GitHub Release asset `Suraj-asset/upisms.m4a`.
- Expected SHA-256: `66f0b78ebefb2d0fd0dc9c58bd0252b5eda43ae506dd7f773a6c169ba2fe3531`.
- Measured narration duration: 91.008 seconds.
- Output: portrait 1080x1920, 30fps H.264/AAC.

## Implemented architecture
- `build.mjs` emits one root HyperFrames composition and 37 external shot sub-compositions.
- Every shot has its own composition ID, finite paused GSAP timeline, timed host slot, and one uniquely generated SVG file.
- Root composition registers its own finite paused timeline and includes the narration as a declarative `<audio>` clip; HyperFrames owns media seeking and mixing.
- Three.js background motion is driven by the root's seekable GSAP timeline; no wall-clock autoplay or manual scene visibility switching.
- Noto Sans Devanagari is pinned through Fontsource 5.3.2 and copied into local assets; GSAP and Three.js load from pinned local npm dependencies, not public CDNs.
- Scene timing is currently an equal provisional split of the 91.008-second voice. It is **not speech-aligned** and must be reviewed before creative approval.

## Build-time acceptance gates
1. Verify registered voice SHA-256 and measured duration.
2. Generate exactly 37 SVGs with 37 unique SHA-256 hashes.
3. Generate exactly 37 child composition files and unique scene IDs.
4. Verify root and child timeline registrations, narration element, bundled font, local JS dependencies, and total scene-slot duration.
5. Run HyperFrames browser ensure, doctor, lint, check, and timeline inspection.
6. Render once at 1080x1920/30fps with native audio.
7. Verify MP4 streams, dimensions, frame rate, duration, audio presence, black-frame report, representative frame samples, and SHA-256.

## Approval boundaries
- Free GitHub-hosted runner only; no paid API, paid runner, new credentials, or RME changes.
- No public release/publish without explicit approval.
- Do not call the video final until technical QC and human visual review pass.
