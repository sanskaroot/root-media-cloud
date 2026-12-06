# ROOT Media Cloud — Project Register

**Status:** Initial scope registered; prototype implementation in progress  
**Repository:** `sanskaroot/root-media-cloud`  
**Default branch:** `main`

## Objective
Build an isolated, free-first GitHub Actions proof of concept that renders and validates a short synthetic video in the cloud. This is a disposable infrastructure test, not a production deployment or a replacement for ROOT Media Engine.

## Scope — Phase 1
- Use GitHub-hosted Ubuntu runner and FFmpeg.
- Generate a 10-second synthetic 1280×720, 24 fps MP4 with generated test video and sine-wave audio.
- Validate duration, dimensions, frame rate, and audio stream using `ffprobe`.
- Publish the MP4 as a short-retention GitHub Actions artifact (1 day).
- Trigger manually with `workflow_dispatch` only.

## Safety boundaries
- Synthetic assets only. Never upload private voice samples, scripts, customer data, proprietary RME assets, API keys, tokens, or credentials.
- Do not access or modify `root-media-engine`, BullRoot, broker credentials, or trading systems.
- No deployment, external storage, paid API, billing, paid runner, or paid service.
- Target cost: ₹0 using available GitHub-hosted free allowance; free usage is quota-limited and is not guaranteed unlimited.
- No push, schedule, pull-request, or automatic workflow triggers.
- Do not run the workflow until the user explicitly authorizes a test run.

## Acceptance criteria
1. Workflow is manual-only and uses a GitHub-hosted Ubuntu runner.
2. FFmpeg creates a playable 10-second synthetic MP4 at 1280×720 and 24 fps with an audio stream.
3. `ffprobe` checks the generated file and fails the job if required properties are missing.
4. Artifact upload is successful with 1-day retention.
5. Test evidence, workflow run URL, and relevant commit SHA are recorded here after an authorized run.

## Change control
- Register first → work second → result third.
- Preserve existing repository content; no destructive operations.
- Report implementation status separately from verified workflow-runtime status.
- No GREEN/PASS claim without a successful workflow run and inspectable evidence.

## Activity log
- 2026-12-07: Repository verified through the connected GitHub account. Repository was empty (GitHub Contents API returned 404: “This repository is empty”). Initial scope and safety boundaries registered before implementation.
