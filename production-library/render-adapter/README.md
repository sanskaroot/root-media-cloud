# Manifest → HyperFrames Adapter

Consumes a validated Batch 8 render manifest and creates deterministic HTML scenes for HyperFrames. Hindi text is escaped before HTML insertion and remains whole text nodes. GSAP controls scene entrance/exit timing; FFmpeg remains the final mux/encode stage.

Run:
```sh
node production-library/storyboard-engine/plan-storyboard.js production-library/story-engine/fixtures/valid-hindi-story.json /tmp/storyboard.json
node production-library/integration/build-manifest.js production-library/story-engine/fixtures/valid-hindi-story.json /tmp/storyboard.json production-library/integration/fixtures/execution.v1.json /tmp/manifest.json
node production-library/render-adapter/manifest-to-hyperframes.js /tmp/manifest.json /tmp/hyperframes-project
node production-library/render-adapter/test-render-adapter.js
```

This adapter is synthetic benchmark infrastructure. It does not publish, access private media or add TTS.
