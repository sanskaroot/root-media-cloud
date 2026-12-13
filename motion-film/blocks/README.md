# Shaurya Bhawan — modular block production

The production is planned as 27 independent visual units: 26 nominal 10-second blocks and a final 8.458667-second block, derived from the verified 268.458667-second source narration.

- Machine-readable director shot plan: [shot-list.json](shot-list.json)
- Speech subtitles: disabled by default. The narration is a single continuous master track.
- Each block is an independently rendered silent video asset. The final FFmpeg stage normalizes and transitions video blocks, then muxes the narration once.
- Engine choices are per-shot. HyperFrames + GSAP is the default for 2D/2.5D maps, diagrams, kinetic typography and parallax. Blender is reserved for shots where true 3D geometry, camera orbit/fly-through, lighting and depth materially improve the story. Hybrid composition is permitted.
- Blender candidates in the shot list are not yet evidence of Blender use. A representative headless render benchmark must pass before assigning a batch of shots to Blender.
- The transition handles are planned as 0.6-second visual overlaps. To preserve the exact narration runtime, block renders will include the required transition handles and FFmpeg offsets will be computed from ffprobe durations. Narration itself is never cut or crossfaded at block boundaries.

## Current status

Shot plan authored and committed. Renderer implementation, Blender benchmark, independent block renders, FFmpeg assembly and runtime QC are pending. No new workflow run has been launched by this shot-plan commit.
