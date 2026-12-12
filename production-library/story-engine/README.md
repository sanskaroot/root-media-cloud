# Story Engine v1

The Story Engine owns structured source scripts, chapter order and narration text. It validates and serializes story documents for a downstream Storyboard Engine.

## Usage

```sh
node production-library/story-engine/validate-story.js production-library/story-engine/fixtures/valid-hindi-story.json
node production-library/story-engine/test-story.js
```

## Contract guarantees
- Stable story/project/chapter IDs and contiguous chapter order.
- Explicit source provenance.
- Bounded title, paragraph, chapter and total text sizes.
- Hindi/Unicode narration strings are preserved exactly; validation does not rewrite or normalize text.
- Deterministic JSON summary output and machine-readable validation errors.

## Ownership boundary
This component does not generate stories, storyboards, scenes, assets, voice/audio, captions or video. It does not call TTS/ASR, network services or paid APIs. Storyboard Engine is a separate downstream component.
