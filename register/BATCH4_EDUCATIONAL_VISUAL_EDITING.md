# Batch 4 — Educational Storytelling and Advanced Visual Editing

**Status:** Implementation added; exact-head hosted verification pending.
**Branch:** feat/batch4-visual-editing-register-first-20261212
**Base:** 90f1415624debcd0c0759723fc6ef973a77a584a

## Scope
- Define a deterministic shot/scene traceability contract linking each rendered shot to storyboard scene IDs, source asset IDs, timing, visual treatment and narration/caption references.
- Add reusable transition, lower-third, picture-in-picture (PIP), B-roll and diagram/Manim shot specifications.
- Validate timing bounds, safe defaults, required source references, overlap rules and unsupported effects; fail closed on missing provenance.
- Keep FFmpeg as final renderer; visual specs remain renderer-neutral and do not introduce a second render owner.

## Implemented files\n- `production-library/visual-editing/shot-manifest.v1.schema.json`\n- `production-library/visual-editing/validate-shot.js`\n- `production-library/visual-editing/test-shot.js`\n- `production-library/visual-editing/fixtures/shot-manifest.v1.json`\n- `.github/workflows/visual-editing-batch4.yml`\n\n## Acceptance
- JSON schema plus CLI validator and deterministic positive/negative tests.
- Hosted exact-head GitHub Actions on pinned actions, CPU-only, contents:read.
- Artifact includes schemas, validator, tests, fixtures and register; download and inspect it.
- Ahead-only compare, mergeability, merge SHA and post-merge main verification.

## Boundaries
No paid APIs, secrets, third-party assets, image generation, GPU, heavy ML/CLIP/PyTorch, automatic publishing/deployment, changes to ROOT Media Engine/Worker, BullRoot or local devices. Synthetic fixtures only; pending rights are not production approval. No full production pilot is claimed by contract tests.
