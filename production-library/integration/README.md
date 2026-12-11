# Production Library Integration v1

This first integration seam validates Story v1 and Storyboard v1, confirms exact paragraph-to-scene coverage, and emits a deterministic render manifest.

## Run
```sh
node production-library/storyboard-engine/plan-storyboard.js production-library/story-engine/fixtures/valid-hindi-story.json /tmp/storyboard.json
node production-library/integration/build-manifest.js production-library/story-engine/fixtures/valid-hindi-story.json /tmp/storyboard.json production-library/integration/fixtures/execution.v1.json /tmp/render-manifest.json
node production-library/integration/test-integration.js
```

## Ownership and gates
- Story Engine owns narration text; Storyboard Engine owns ordered scene plan.
- HyperFrames owns scene composition; GSAP owns motion inside those scenes.
- FFmpeg remains the only final renderer.
- Audio is external-asset-only; no TTS or voice cloning.
- One worker, concurrency=1, bounded retries, idempotency key and checkpoint required.
- Human approval is required before final render. A separate publish approval gate is recorded; publication remains disabled.
- Accepted outputs cannot be overwritten; create a new version.
- Asset provenance, license, commercial-use, redistribution and SHA-256 are mandatory.

This manifest is a contract output only. It does not execute HyperFrames or FFmpeg and does not claim an MP4 was rendered.


The workflow runs on feature-branch pushes and pull-request changes; hosted execution is required before any runtime status is reported.
