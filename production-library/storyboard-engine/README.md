# Storyboard Engine v1

Consumes a validated Story v1 document and creates an ordered, deterministic scene plan.

## Usage
```sh
node production-library/storyboard-engine/plan-storyboard.js input-story.json output-storyboard.json
node production-library/storyboard-engine/test-storyboard.js
```

## Rules
- One scene maps to one source narration paragraph.
- Each scene stores the source chapter ID and paragraph index; narration itself stays in Story Engine.
- Hindi chapter titles are carried as complete strings; source story is never mutated.
- Scene duration is a deterministic estimate based on whitespace-delimited word count, bounded to 5–20 seconds.
- Hard limits: 500 scenes and 3,600 seconds total runtime.
- Visual intent is metadata only: chapter opening or concept explanation.

## Ownership boundary
This engine does not generate images, characters, backgrounds, animation, audio, captions or video. It does not call TTS/ASR, network services or paid APIs.
