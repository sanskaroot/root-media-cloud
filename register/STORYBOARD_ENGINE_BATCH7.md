# Storyboard Engine v1 — clean-mainline integration

## Registered scope
- Consume Story v1 documents from `production-library/story-engine/`.
- Validate stable story/chapter/paragraph references and complete paragraph coverage.
- Produce deterministic storyboard v1 scenes with stable IDs, contiguous sequence, and bounded durations/runtime.
- Preserve Hindi source text and leave the input story immutable.
- Keep this engine contract-only: no animation, assets, audio, captions, rendering, publishing, or deployment.

## Implementation files
- `production-library/storyboard-engine/storyboard.v1.schema.json`
- `production-library/storyboard-engine/fixtures/valid-hindi-storyboard.json`
- `production-library/storyboard-engine/plan-storyboard.js`
- `production-library/storyboard-engine/test-storyboard.js`
- `production-library/storyboard-engine/README.md`
- `.github/workflows/storyboard-engine-batch7.yml`

## Acceptance
1. Pull-request Actions run on the exact head SHA.
2. Story v1 and storyboard v1 schemas/fixtures parse and validate.
3. Deterministic storyboard contract tests pass.
4. CLI-generated output parses and contains expected storyboard scenes.
5. Artifact uploaded, downloaded, inspected, and SHA-256 recorded.
6. Branch is ahead-only from current main and GitHub reports mergeable.
7. Merge only after all gates pass; verify main ref and post-merge workflow evidence.

## Security / execution boundary
- GitHub-hosted Ubuntu runner, Node 22, CPU-only.
- Workflow permissions: contents:read.
- No external network calls, dependencies, secrets, private assets, TTS/ASR, render, paid APIs, deployment, or publishing.
- Repository scope only: `sanskaroot/root-media-cloud`.
- Passing contract tests does not establish visual/video/audio production readiness.
