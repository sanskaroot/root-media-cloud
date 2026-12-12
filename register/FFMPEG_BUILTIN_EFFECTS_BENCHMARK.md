# FFmpeg Built-in Effects Benchmark — Register First

**Status:** REGISTERED — implementation follows in a later commit on this feature branch  
**Date:** 2026-12-12  
**Repository:** `sanskaroot/root-media-cloud`  
**Branch:** `fix/ffmpeg-effects-batch1-refresh-20261212`  
**Base commit:** `35c07f91583cd6c7cc527553c0fe348b2f203da6`

## Objective

Evaluate FFmpeg's existing built-in effects as reusable finishing/compositing tools without installing a new renderer or replacing HyperFrames. Test a short synthetic motion sample only.

## Exact isolated test

- GitHub-hosted `ubuntu-24.04`; push to the dedicated feature branch only; one job/worker.
- 10.6-second target, 1280×720, 24 fps; synthetic `testsrc2` inputs only; no user recordings, story assets, copyrighted media, or external services.
- Exercise `zoompan` camera movement, two `xfade` transitions, `drawtext` titles including a Devanagari shaping/font diagnostic, and a separate `overlay` layer.
- The first real run proved that the ubuntu-24.04 image did not contain FFmpeg (render script exited 127). Install Ubuntu's repository `ffmpeg` package only inside the disposable GitHub-hosted runner; do not install on the laptop or add a persistent repository dependency. Install Noto fonts on the disposable runner only if needed for the Hindi diagnostic.
- Record exact FFmpeg/FFprobe versions, complete build configuration/license flags, available filter capabilities, drawtext shaping-option availability, font family/path, exact render command, wall time, output bytes, ffprobe JSON, black-frame scan, three sampled frame hashes, MP4 SHA-256 and QC JSON.
- Preserve the MP4, representative PNG frames, command/build logs and reports in a three-day Actions artifact. No artifact cleanup/deletion is part of this task.

## Acceptance gates

1. Workflow is feature-branch push only, least-privilege, single-worker, and runs on a standard hosted runner.
2. Required filters `zoompan`, `xfade`, `drawtext`, and `overlay` are detected and exercised; missing filters are recorded as blockers rather than silently skipped.
3. Rendered MP4 probes as H.264/yuv420p, 1280×720, 24 fps and 10.3–10.9 seconds.
4. Black-frame scan reports no black events; sampled frames differ; output SHA-256 and exact versions/build flags are recorded.
5. Hindi shaping and font support are reported honestly; extracted preview frame is retained for human inspection. Automated text checks do not prove correct Devanagari rendering.
6. The dedicated feature-branch push triggers the isolated workflow; user reviews the MP4/artifact before any adoption decision.

## Official references and license gate

- Filter documentation: https://ffmpeg.org/ffmpeg-filters.html
- FFmpeg legal/license notes: https://ffmpeg.org/legal.html
- FFmpeg is generally LGPL 2.1-or-later; optional GPL components can change the applicable license. Record the actual runner build configuration and do not infer the binary's licensing status from the generic project license alone.
- This task uses the runner-provided binary; it does not redistribute or bundle FFmpeg.

## Boundaries

- No new renderer/tool installation, no paid APIs/services, billing, secrets, credentials, external storage, publishing, or scheduled/automatic execution.
- No local laptop render or install.
- No changes to private ROOT Media Engine, BullRoot, accepted benchmarks, completed videos, or existing workflows.
- HyperFrames remains the default authoring/motion-graphics lane; FFmpeg remains the standard encode/audio/probe/QC lane. This test does not promote FFmpeg filters to a standalone scene-authoring replacement.

**Status at registration:** Scope recorded; implementation and runtime verification not yet performed.


## Reconciliation note — 2026-12-11

The original PR #18 branch was 101 commits behind current main and marked dirty. This implementation is ported onto a fresh feature branch from current main; no force merge or history rewrite was used. The benchmark workflow is configured to run only on pushes to this exact branch so the hosted render can be evidenced without requiring a manual-dispatch connector action.


## Implementation result — 2026-12-11

- First real run exposed missing FFmpeg on the Ubuntu 24.04 runner (exit 127); workflow corrected to install Ubuntu's FFmpeg package in the disposable job only.
- Successful Actions run: https://github.com/sanskaroot/root-media-cloud/actions/runs/48689195287.
- QC: **9/9 PASS** — 10.625s, 1280×720, 24fps, H.264/yuv420p, zero black-frame events, three distinct sample frames, non-empty MP4, font files present.
- FFmpeg/FFprobe: 6.1.1-3ubuntu5. Drawtext reports text_shaping available.
- Sample frames at 1s/5s/9s were visually inspected; Hindi diagnostic appears correctly shaped/readable in the first sample. This does not equal full video or production adoption approval.
- Artifact ID: 16476096201; size 10,383,258 bytes; MP4 SHA-256: 2d76bf35bb7c00510a8b491bfd2c3f741457a054cee79ac618e3cc3a2b8940a6.
- **Status: TECHNICAL PASS / SAMPLE VISUAL CHECK PASS / PRODUCTION ADOPTION PENDING.**
