# Agent V2 Adoption Register

Date: 2026-12-14
Status: REGISTERED — staged production active; full render blocked at V2 storyboard gate

## Decision
Adopt the user-supplied **Video Master Instructions v2 (2D / 2.5D Cinematic)** as the new versioned video-production instruction set.

## Files
- Existing root `agent.md`: preserve unchanged as the previous instruction version.
- New root `agent-v2.md`: store the supplied v2 instructions verbatim.
- For new video jobs, read the complete `agent-v2.md` before work and follow its staged approval gates.

## Required production gates
1. Read the full v2 file; read HyperFrames skills beginning at `/hyperframes`; inspect Blender, FFmpeg, and run `npx hyperframes doctor`.
2. Create and review `storyboard.md`, grounded in word timestamps; each scene is one idea and 2–5 seconds.
3. Create three key-scene style frames and show them for review.
4. Create a 10-second motion + audio test and show it for review.
5. Only after approval, produce the complete video in 5–8-scene batches; inspect each batch before proceeding.
6. For supplied footage, preserve the original, probe and inspect it, create `edit-plan.md`, and keep video muted with separate audio.
7. Enforce deterministic HyperFrames/GSAP/Three.js timing and the stated motion, typography, sound and depth rules.
8. Run lint/check and inspect beginning, middle and end snapshots of every scene. Score each scene on depth, motion, readability, audio sync and novelty; revise any score below 8/10.
9. Never report completion for work not actually run and visually/audio inspected. Report tool limitations honestly; do not silently substitute easier methods.

## Current Khan Sir Accident job — registered before further implementation
- User explicitly instructed: continue under Agent V2 and complete quickly; no waiver of V2 approval gates.
- Full `agent-v2.md`, HyperFrames composition skill, HyperFrames CLI skill and GSAP skill were read in this turn.
- Project visual identity source `videos/khan-sir-accident/DESIGN.md` read; palette/fonts remain authoritative.
- Existing storyboard v3 has 19 scenes spanning 91.946667s. It is NOT V2-compliant: timing is broad rather than word-timestamped, scenes exceed the 2–5s one-idea requirement, and the source script itself is marked unverified against the audio.
- Existing composition `index.html` is a spatial previs/blockout, not a finished film. It contains seven source video elements without required `data-start` and `data-track-index` attributes; earlier lint run 49203796946 failed on these seven media elements. Render/verification steps were skipped and no MP4 was produced by that run.
- The old 91.966667s technical draft from run 49156008749 was rejected creatively and is not a deliverable.
- Current V2 gate: obtain/confirm word-level narration timestamps and revise storyboard into 2–5s idea scenes. Then create three still style frames, followed by a 10-second motion+audio test. Do not proceed to full-video batches until the user approves the test.
- Source narration duration is registered as 91.946667s; original audio must remain unchanged and separate from muted video.
- No paid tools, no public publishing, no destructive source changes.

## Workflow change
The previous v1 shortcut of moving directly from storyboard to production is superseded. The three-style-frame gate and 10-second motion/audio approval gate are mandatory.

## Scope
This is a production-instruction update only. It does not authorize paid services, publishing, destructive changes, or unrelated Root Media Engine modifications.


## Immediate cloud execution plan — Khan Sir word-timestamp gate
- Execution location: GitHub Actions `ubuntu-latest` only. The user's Windows device is not required and must not be requested.
- Registered next action: add a free, CPU-only narration transcription workflow using faster-whisper with word timestamps; download only the registered narration release asset, verify its SHA256 and 91.946667s duration, and upload timestamp JSON + transcript as a short-retention workflow artifact.
- This is a non-publishing, non-destructive action. No paid API, secret, or new credential is required.
- After the artifact is inspected, revise the storyboard to 2–5s idea scenes grounded in the timestamps; then proceed to three style frames and the 10-second motion/audio approval gate.
- No full render is authorized before those gates pass.


## Cloud transcription workflow implementation
- Workflow added: `.github/workflows/khan-sir-word-timestamps.yml`.
- Implementation commit: `c22c64e7e77ce26a87e69518c3f47df0ef64f5e9`.
- Runtime: GitHub Actions `ubuntu-latest`; FFmpeg + faster-whisper tiny CPU int8; no paid API or secret.
- Input: registered Khan Sir narration release asset; SHA256 and expected 91.946667s duration are hard-checked before transcription.
- Output: `word-timestamps.json`, `transcript-hi.txt`, and source-duration evidence as a 7-day workflow artifact.
- Verification status: IMPLEMENTED; execution NOT YET VERIFIED. A push-event run lookup for the workflow commit returned no workflow run. Do not claim timestamps generated until a run and artifact are observed.


## User override — current Khan Sir video stays on existing production path
- Decision recorded 2026-12-14: user explicitly directs that this Khan Sir Accident video be completed using the already-downloaded source footage, existing narration and current project assets.
- Agent V2 approval gates are deferred for this one video. They apply starting with the next video project.
- Do not wait for word-timestamp transcription, three style-frame approval or the 10-second V2 test for this current video.
- Reuse the existing 7 curated source selects, narration, storyboard and composition where valid; fix only the issues required to render this deliverable.
- Preserve the original footage and narration; no new source download, paid service, new credentials or laptop action.
- This override is limited to this Khan Sir video only; it does not change the default V2 policy for the next video.
- Current next step: validate the existing composition/assets and cloud render workflow, implement a focused repair, run render + ffprobe + visual/audio inspection, then commit evidence and report honestly.


## Focused HyperFrames lint repair — registered before implementation
- Latest Khan Sir Draft Render run 49202143883 confirmed source and narration downloads + SHA/duration checks pass; HyperFrames Doctor passes.
- Render stopped at HyperFrames lint: seven source-footage video elements lack `data-start`; 19 timed editorial sections lack `class="clip"`. The nested editorial markup is reported as warnings, not the seven blocking errors.
- Registered repair: add explicit timeline start/duration/track metadata to the seven muted source videos, add `clip` class to the 19 existing timed sections, preserve all footage windows and original narration, then rerun the same cloud workflow and inspect the MP4 artifact.
- Scope remains this Khan Sir video only; no paid service, publishing, source replacement, or laptop use.


## HyperFrames lint repair implementation evidence
- Focused fix committed in `videos/khan-sir-accident/index.html`: commit `8f60e54961211ae8fec67b3844ee4b6f7113fdb`.
- Added `data-start`, `data-duration`, and `data-track-index` to all seven muted source-footage video elements; added `class="clip"` to all 19 timed editorial sections.
- Production status evidence committed: `eba10afa91f3d131105d385436c5731e89519b43`.
- The GitHub integration cannot dispatch Actions; push-event lookup returned no run. Manual dispatch is still required for workflow ID `452631117`. No final MP4 or QC claim until the run artifact is inspected.
