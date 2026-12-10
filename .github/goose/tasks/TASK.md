# TASK.md — Goose 10-Second HyperFrames Vertical Slice

## Objective
Create one original synthetic 10-second Hindi 2D scene. The trusted runner will use the existing HyperFrames + GSAP stack, FFmpeg final encoding, and ffprobe QC to produce a real MP4.

## Read only this compact reference
1. `MASTER_PLAN`

Do not read schema files, benchmark HTML, workflow files, or any other reference. The fixed validator and trusted render workflow enforce the technical contract.

## Only permitted write
Call `restricted_worker__write_scene_source` once to create exactly:
`motion-graphics/hyperframes-pilot/vertical-slice/index.html`

No other write paths and no overwrite. If it already exists, stop.

## Scene
Original, visually clear seed-to-tree scene:
- Warm sunrise over a simple stylized landscape.
- A tiny seed settles into soil; a sprout grows into a small tree.
- Leaves appear with staggered motion; sun rises slightly.
- Hindi title: `एक नन्हा बीज`.
- Closing line: `धैर्य से बड़ा बदलाव आता है।`.
- Inline SVG/CSS geometry only; no downloaded images, external fonts, remote URLs, copied characters, or third-party assets.
- Meaningful visible movement; all text and objects inside 1280×720.

## Technical contract
- Root: `id="root"`, `data-composition-id="root"`, `data-start="0"`, `data-width="1280"`, `data-height="720"`, `data-duration="10"`.
- Load GSAP only from `./node_modules/gsap/dist/gsap.min.js`.
- Use a paused GSAP timeline and register `window.__timelines.root = tl`.
- Keep source under 12,000 UTF-8 bytes.
- No fetch, network, event handlers, eval, iframe, external import, or remote content.

## Tool sequence
1. Call `restricted_worker__read_task` with `task_id: root-media-cloud-10s-v1`.
2. Call `restricted_worker__read_reference` exactly once for `MASTER_PLAN`.
3. Make one `restricted_worker__write_scene_source` call with the complete HTML.
4. Call `restricted_worker__validate_scene_source` with `task_id: root-media-cloud-10s-v1`.
5. Finish with exact marker `GOOSE_VERTICAL_SLICE_COMPLETE` only after validation passes.

Do not retry a malformed/rejected tool call. Stop and report its bounded error.

## Done means
Goose itself wrote the fixed HTML and the MCP validator passed. This is not render success. The trusted runner must independently pass HyperFrames lint/render, FFmpeg encode, ffprobe checks and QC before the video is technically successful.
