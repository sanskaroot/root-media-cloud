# SDXS GIF Motion Pilot Register — 2027-01-01

## Root-cause correction — FFmpeg camera-motion GIF

- **Observed failures:** runs #1 `53166523129` and #3 `53166618426` generated the SDXS keyframe PNG successfully, but the FFmpeg step was terminated by a GitHub-hosted runner shutdown signal. Run #2 `53166582042` was cancelled.
- **Evidence:** run #3 job log shows keyframe generation completed (`MODEL_LOAD_SECONDS=5.394`, `KEYFRAME_GENERATION_AND_SAVE_SECONDS=9.506`), FFmpeg started, then at 16:41:09Z the runner reported `The runner has received a shutdown signal` and `The operation was canceled`.
- **Root cause:** FFmpeg used an infinite looped PNG input (`-loop 1`) while `palettegen` waited for end-of-stream. The filter graph therefore had no finite input EOF to complete palette generation reliably; the runner shutdown interrupted the step. This is a pipeline design bug, not a model-generation failure.
- **Correction:** use the single PNG as a finite one-frame input (remove input `-loop 1`); let `zoompan` expand that frame into exactly 72 frames at 24 fps; run palette generation/use on that finite stream. Add a hard step timeout and verify output with ffprobe including duration and frame count.
- **Scope:** this pilot is a single-image camera-motion effect, not actual object/character animation. User's intended next deliverable is 10 separate animated GIFs, one per each of the 10 SDXS PNG source images—not one slideshow GIF. Do not substitute a slideshow.
- **Execution boundary:** public GitHub ubuntu-24.04 CPU runner only; no paid provider, credentials, or external GPU. Preserve the SDXS 10-PNG workflow and its existing Release.
- **Status before correction:** BLOCKED — PNG generation works; GIF step hangs until runner shutdown; no GIF Release evidence.


## Run #4 — camera-motion fix verified; timing captured (2027-01-01)

- **Run:** #4 `53167925011`, commit `ed39751306736fedcb7a1d57f0b1d30a21715b0f`; conclusion SUCCESS: https://github.com/sanskaroot/root-media-cloud/actions/runs/53167925011
- **Workflow wall time:** 2m 39s (16:44:13Z–16:46:52Z).
- **SDXS model load:** 3.972 s. **Keyframe generation + save:** 2.971 s.
- **GIF output:** 512x512, 72 frames, 24 fps, 3.000 s, 7.7 MiB. FFmpeg processing completed and ffprobe frame-count assertion passed.
- **Artifact:** https://github.com/sanskaroot/root-media-cloud/actions/runs/53167925011/artifacts/18413123136
- **Preview Release:** https://github.com/sanskaroot/root-media-cloud/releases/tag/sdxs-camera-motion-gif-4
- **Root-cause fix verified:** removing infinite PNG input loop allowed palettegen to reach EOF and complete. Earlier runs #1/#3 failed at FFmpeg and #2 was cancelled. Do not repeat this infinite-loop/filter-graph mistake.
- **Important quality correction:** run #4 is still only camera push-in motion. It is NOT the requested video-like subject animation. It must not be represented as completed user deliverable.

## Next work — 10 independent video-like image animations (REGISTER FIRST)

- **User requirement:** create 10 separate short animated GIFs, one derived from each of the 10 PNGs in Release `sdxs-10prompt-preview-3`. Each should look like a 1–2 second video with plausible subject/environment movement, not a slideshow and not a static image with camera zoom.
- **Correct production method:** use an image-to-video / generative motion model to synthesize temporally coherent intermediate frames for each source image; then use FFmpeg only for frame-rate conversion, palette optimization, and GIF encoding. FFmpeg is not the motion generator.
- **Preflight gate:** inspect available model/runtime and license, estimate CPU/RAM/disk/time. Keep execution on free public GitHub CPU runner unless an existing free GPU resource is explicitly available. Do not introduce paid APIs, credentials, or billing. If a credible video model cannot run in this boundary, report BLOCKED with evidence instead of silently substituting zoom/pan.
- **Batch structure:** process 10 source PNGs independently; save 10 separate clips/GIFs with source-to-output manifest, per-image generation time, encoding time, total workflow time, and frame-count/duration checks. Preserve source PNGs and previous Releases.
- **Acceptance:** each output must show actual subject/environment change across frames, not merely camera movement; user visually reviews outputs. Suggested initial target: 1–2 seconds per GIF, 12–16 fps, 512x512 unless model requires otherwise.
- **Known previous mistakes to avoid:** infinite-loop FFmpeg input; filter graph that cannot reach EOF; assuming camera zoom equals animation; combining 10 images into one slideshow when 10 independent animations were requested; claiming success without artifact/Release and frame validation; failing to record timing and register evidence.
- **Status:** camera-motion pipeline GREEN after run #4; requested 10 video-like animations NOT YET IMPLEMENTED — preflight/model feasibility must be completed before generation.


## Video-model feasibility preflight (2027-01-01)

- **Finding:** a real video-like GIF needs an image-to-video model to synthesize temporally coherent frames; FFmpeg remains only the encoder. A CPU-only GitHub Actions runner is not an acceptable assumption for current I2V diffusion models.
- **Candidate for a free-GPU test:** LTX-Video 2B distilled, because the official LTX repository lists a 2B distilled checkpoint intended for faster/lower-VRAM use; the Diffusers LTX guide states the LTX pipeline needs approximately 10 GB VRAM. References: https://github.com/Lightricks/LTX-Video and https://github.com/huggingface/diffusers/blob/main/docs/source/en/api/pipelines/ltx_video.md
- **Proposed execution boundary:** a user-launched Google Colab free GPU session only if a suitable GPU is actually allocated; no paid Runway/Fal/Replicate/Modal/Azure, no credentials, and no surprise billing. If Colab does not allocate enough VRAM, stop and report BLOCKED; do not silently fall back to zoom/pan.
- **Planned output:** process the 10 PNG source files independently with image-to-video prompts tailored to each subject; generate short MP4 clips with coherent subject/environment movement; convert each MP4 to its own optimized looping GIF with FFmpeg. Preserve each MP4 as an intermediate for review; deliver 10 GIFs plus a manifest and per-image timing log.
- **Timing plan:** record model load/download separately, per-image I2V generation time, GIF encoding time, and total batch wall time. Do not claim the 2m39s camera-motion run is the time for true I2V animation.
- **Gate:** before implementing the GPU notebook, confirm a no-cost Colab GPU is available. Until then, do not dispatch CPU-only I2V work or create fake animations.
