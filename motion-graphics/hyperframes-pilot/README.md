# HyperFrames Motion Graphics Pilot

A synthetic-only, editable 12-second 1280×720 / 24 fps motion-graphics composition.

## Local commands

Requires Node.js >=22.19 and FFmpeg. The GitHub Actions workflow installs the pinned CLI without installing anything on the user's laptop.

```bash
npm install --prefix motion-graphics/hyperframes-pilot --no-save --no-package-lock gsap@3.14.2\nnpx --yes hyperframes@0.10.18 lint ./motion-graphics/hyperframes-pilot
npx --yes hyperframes@0.10.18 render ./motion-graphics/hyperframes-pilot --output renders/hyperframes-motion-pilot.mp4 --fps 24 --quality draft --workers 1
```

The workflow is manual-only. It uses a GitHub-hosted Ubuntu runner, synthetic vector artwork, no secrets, no paid APIs, and a three-day artifact retention period.

The SVG bear, text, scene layers, camera movement, and GSAP timeline remain editable in `index.html`. The output is a silent MP4 by design; no voice or production assets are used.
