# TASK.md — Goose 10-Second HyperFrames Vertical Slice

## Mission
Create one original, synthetic 10-second 2D motion-graphics scene using the repository's accepted HyperFrames + GSAP stack. The trusted workflow will render it, encode it with FFmpeg, inspect the real MP4 with ffprobe, and produce a machine-readable QC report.

## Read first
Use the restricted MCP tools to read:
1. `REGISTER.md` recent project entries.
2. `register/SANSKAROOT_PRODUCTION_HOUSE_GOOSE_MASTER_PLAN.md`.
3. `schemas/scene_plan.schema.json`, `schemas/asset_manifest.schema.json`, `schemas/render_task.schema.json`, and `schemas/qc_report.schema.json`.
4. `motion-graphics/hyperframes-benchmark-v2/README.md`, its `index.html`, and its workflow.
Treat the benchmark as a technical reference only. Do not copy its characters, scene artwork, story text, or source code.

## Your only write permission
Create exactly one file using `write_scene_source`:
`motion-graphics/hyperframes-pilot/vertical-slice/index.html`

Do not request or infer other write paths. Do not write tests, workflows, schemas, registers, package files, or any other files. Do not overwrite an existing file. If the fixed file already exists, stop and report the blocker.

## Scene brief
Create an original, visually clear Hindi scene about a tiny seed becoming a young tree:
- A warm sunrise over a simple stylized landscape.
- A small seed enters, settles into the soil, sprouts, and grows into a young tree.
- Leaves appear with gentle staggered motion; the sun rises slightly.
- Hindi title: `एक नन्हा बीज`.
- Hindi closing line: `धैर्य से बड़ा बदलाव आता है।`.
- Use original inline SVG/CSS geometry only; no downloaded images, external fonts, remote URLs, copyrighted characters, or third-party assets.
- Make motion visibly meaningful, not a static slide. Keep all important text and objects inside the 1280×720 frame.

## HyperFrames/GSAP contract
- One composition root: `id="root"`, `data-composition-id="root"`, `data-start="0"`, `data-width="1280"`, `data-height="720"`, `data-duration="10"`.
- Load the already-installed GSAP runtime only from `./node_modules/gsap/dist/gsap.min.js`.
- Create a paused GSAP timeline with total motion contained within 10 seconds.
- Register it as `window.__timelines.root = tl`.
- Use the established HyperFrames composition conventions from the benchmark.
- No external imports, fetches, network calls, event handlers, eval, iframe, or embedded remote content.

## Output constraints
- Keep the complete HTML source under 18,000 UTF-8 bytes.
- Use semantic, readable HTML/CSS/JS and accessible labels for SVG artwork.
- Do not include credentials, personal data, private assets, or unsupported claims.
- Do not alter any other file.

## Required tool sequence
1. Read the task and listed references.
2. Plan the composition briefly.
3. Call `write_scene_source` once with the complete HTML string.
4. Call `validate_scene_source`.
5. Only if validation succeeds, finish with the exact marker `GOOSE_VERTICAL_SLICE_COMPLETE`.
If a tool call fails or returns malformed arguments, do not repeat blindly. Report the exact bounded error and stop.

## Done means
Goose has actually written the fixed HTML file and its MCP validator passes. This is only the agent-authored source milestone. The separate trusted workflow must still run HyperFrames lint/render, FFmpeg encode, ffprobe checks, and QC before the video is called technically successful.
