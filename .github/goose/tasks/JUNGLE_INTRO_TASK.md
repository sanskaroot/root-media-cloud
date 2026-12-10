# Goose task — 20-second SANSKAROOT KIDS Jungle Intro

## Objective
Author one original 20-second 1280×720 HyperFrames HTML composition for the SANSKAROOT KIDS channel. Goose authors the scene source; the trusted runner performs rendering, encoding and QC.

## Required creative direction
- A joyful, cinematic, child-friendly jungle at sunrise; vibrant natural greens and warm golden sunlight.
- Original, consistent character designs: friendly lion, elephant, monkey, deer, tiger, bear, rabbit, colorful parrots and small birds.
- Four timed visual beats: (0–4s) wide jungle reveal with layered foliage and birds; (4–9s) animal ensemble enters/reveals; (9–15s) playful interaction with subtle parallax and simple expressive movement; (15–20s) ensemble gathers and the exact final title "SANSKAROOT KIDS" becomes large, centered, readable and holds.
- Hybrid look: primarily clean 2D vector/SVG artwork, with lightweight layered depth/parallax only. No Blender, raster downloads, external images, external fonts or remote assets.
- Original background music feel and gentle jungle/animal ambience will be added by trusted FFmpeg using generated synthetic audio only. Do not generate audio or fetch media.
- No narration, no subtitles, no extra title or watermark.

## Rights and originality
Do not reproduce Disney Jungle Book characters, poses, costumes, logos, scene compositions or other copyrighted character designs. Use original generic animal silhouettes and faces. No external assets or URLs.

## Technical contract
- HTML document with root element markers: id="root", data-composition-id="root", data-start="0", data-width="1280", data-height="720", data-duration="20".
- Load GSAP only from ./node_modules/gsap/dist/gsap.min.js.
- Create a paused GSAP timeline and assign window.__timelines.root = tl.
- All elements remain within the 1280×720 canvas and have visible motion across the 20 seconds.
- Source must be valid UTF-8, <= 30,000 bytes.
- No network, fetch, XMLHttpRequest, WebSocket, eval, dynamic import, iframe, external URL, inline event handler, secret or credential.
- Use inline SVG/CSS and local GSAP only.

## Exact restricted tool sequence
1. Call restricted_worker__read_task with task_id root-media-cloud-jungle-intro-20s-v1.
2. Call restricted_worker__read_reference exactly once with name MASTER_PLAN.
3. Call restricted_worker__write_scene_source exactly once with the complete HTML.
4. Call restricted_worker__validate_scene_source with task_id root-media-cloud-jungle-intro-20s-v1.
5. Finish with exact marker GOOSE_JUNGLE_INTRO_COMPLETE only after validation succeeds.

No retries after a malformed or rejected tool call. Stop and report the bounded error.

## Completion boundary
Passing the MCP validator proves only that Goose wrote one bounded source file. The trusted runner must still pass HyperFrames lint/render, FFmpeg encode, ffprobe/QC, audio checks and artifact inspection before the MP4 is considered technically complete.
