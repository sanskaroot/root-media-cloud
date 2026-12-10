# TASK.md — Goose 10-Second HyperFrames Vertical Slice

## Objective
Create one original synthetic 10-second Hindi 2D scene. The trusted runner will use the existing HyperFrames + GSAP stack, FFmpeg final encoding, and ffprobe QC to produce a real MP4.

## Read only these compact references
1. `REGISTER_RECENT`
2. `MASTER_PLAN`
3. `SCENE_PLAN_SCHEMA`
4. `RENDER_TASK_SCHEMA`
5. `HYPERFRAMES_BENCHMARK_README`
6. `HYPERFRAMES_BENCHMARK_WORKFLOW`

These tools return bounded excerpts/summaries, not whole large files. Do not ask for other files.

## Only permitted write
Use `restricted_worker__write_scene_source` once to create exactly:
`motion-graphics/hyperframes-pilot/vertical-slice/index.html`

No other write paths, no overwrite. If it already exists, stop.

## Scene
Create an original, visually clear 10-second scene about a tiny seed becoming a young tree:
- Warm sunrise over a simple stylized landscape.
- A seed enters and settles into the soil; a sprout grows into a small tree.
- Leaves appear with staggered motion; sun rises slightly.
- Hindi title: `एक नन्हा बीज`.
- Closing line: `धैर्य से बड़ा बदलाव आता है।`.
- Use original inline SVG/CSS geometry only. No downloaded images, external fonts, remote URLs, copied characters, or third-party assets.
- Meaningful visible movement; keep all text/objects inside 1280×720.

## Technical contract
- Composition root: `id="root"`, `data-composition-id="root"`, `data-start="0"`, `data-width="1280"`, `data-height="720"`, `data-duration="10"`.
- Load GSAP only from `./node_modules/gsap/dist/gsap.min.js`.
- Use a paused GSAP timeline; register it as `window.__timelines.root = tl`.
- Keep total source under 12,000 UTF-8 bytes.
- No fetch, network, event handlers, eval, iframe, external import or remote content.

## Tool sequence
1. Call `restricted_worker__read_task` with `task_id: root-media-cloud-10s-v1`.
2. Call `restricted_worker__read_reference` for each of the six named references.
3. Call `restricted_worker__write_scene_source` once with the complete HTML string.
4. Call `restricted_worker__validate_scene_source` with `task_id: root-media-cloud-10s-v1`.
5. Finish with exact marker `GOOSE_VERTICAL_SLICE_COMPLETE` only after validation passes.

Do not blindly retry a failed/malformed tool call. If a tool rejects the content, stop and report the bounded error.

## Done means
Goose itself wrote the fixed HTML and the MCP validator passed. This is not yet render success. The trusted runner must independently pass HyperFrames lint/render, FFmpeg encode, ffprobe media checks and QC before the video is marked technically successful.
