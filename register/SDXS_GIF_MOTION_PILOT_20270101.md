# SDXS GIF Motion Pilot Register — 2027-01-01

## Root-cause correction — FFmpeg camera-motion GIF

- **Observed failures:** runs #1 `53166523129` and #3 `53166618426` generated the SDXS keyframe PNG successfully, but the FFmpeg step was terminated by a GitHub-hosted runner shutdown signal. Run #2 `53166582042` was cancelled.
- **Evidence:** run #3 job log shows keyframe generation completed (`MODEL_LOAD_SECONDS=5.394`, `KEYFRAME_GENERATION_AND_SAVE_SECONDS=9.506`), FFmpeg started, then at 16:41:09Z the runner reported `The runner has received a shutdown signal` and `The operation was canceled`.
- **Root cause:** FFmpeg used an infinite looped PNG input (`-loop 1`) while `palettegen` waited for end-of-stream. The filter graph therefore had no finite input EOF to complete palette generation reliably; the runner shutdown interrupted the step. This is a pipeline design bug, not a model-generation failure.
- **Correction:** use the single PNG as a finite one-frame input (remove input `-loop 1`); let `zoompan` expand that frame into exactly 72 frames at 24 fps; run palette generation/use on that finite stream. Add a hard step timeout and verify output with ffprobe including duration and frame count.
- **Scope:** this pilot is a single-image camera-motion effect, not actual object/character animation. User's intended next deliverable is 10 separate animated GIFs, one per each of the 10 SDXS PNG source images—not one slideshow GIF. Do not substitute a slideshow.
- **Execution boundary:** public GitHub ubuntu-24.04 CPU runner only; no paid provider, credentials, or external GPU. Preserve the SDXS 10-PNG workflow and its existing Release.
- **Status before correction:** BLOCKED — PNG generation works; GIF step hangs until runner shutdown; no GIF Release evidence.
