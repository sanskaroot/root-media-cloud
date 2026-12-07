# HyperFrames Motion Graphics Benchmark v2

A synthetic/original 15-second, three-shot Hindi Panchatantra-style motion-graphics sample featuring a lion and a rabbit.

## Render profile
- HyperFrames CLI 0.10.18; GSAP 3.14.2; Node 22.19.0.
- 1280×720, 24 fps, H.264/yuv420p, one worker.
- Manual GitHub Actions dispatch only; no laptop installation.
- No private assets, voice recordings, paid APIs, secrets, external storage, or auto-publishing.

## Visual goals
- Three connected story beats: forest introduction, rabbit's well trick, moral/end card.
- Character entrances, body/head/limb motion, rabbit hop/point, motivated camera movement, scene transitions, layered depth, and timed Hindi typography.
- Keep all source editable in index.html.

## QC
The workflow checks render duration, dimensions, frame rate, codec, pixel format, output size, sampled-frame motion, black frames, and SHA-256. Automated QC does not prove natural character motion, correct typography, or story quality; those require frame/MP4 inspection and user review.
