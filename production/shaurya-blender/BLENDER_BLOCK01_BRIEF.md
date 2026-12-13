# Shaurya Bhawan — Blender Block 01 Production Brief

## Render contract
- Scope: Block 01 only, first 10.000 seconds of source narration.
- Output: silent MP4; no narration/audio in this block. Original narration remains immutable and is muxed once only in the final approved master.
- Target: 1280 × 720, 30 FPS, 300 frames. Do not silently downgrade; report runner constraints.
- Deliver: MP4, word-to-visual manifest, contact sheet, QC JSON, render log and SHA-256.

## Script and word-level visual contract
- Use the existing Actions transcript evidence. Preserve each raw ASR token and separately record a cautious normalized Hindi suggestion.
- One visual cue/image record for every spoken token in exact spoken order, including function words. Do not omit small words.
- Do not include tokens that begin after the 10-second boundary. The ASR token beginning at 9.72s overlaps the 10s cut; represent it only within the available first 10 seconds.
- Keep uncertain transcript spellings marked as uncertain; do not invent missing words or extend the script.

## Mandatory 10-second visual sequence
1. 0.0–2.8s — Bright, premium conceptual Shaurya Bhawan headquarters reveal. Show multiple building masses/campus scale, warm daylight, landscaped approach and readable architecture. Not an exact architectural/security reconstruction.
2. 2.8–4.8s — Indian Army personnel in a dignified formation; generic, non-identifiable silhouettes/figures.
3. 4.8–6.4s — Broad, non-graphic historical battlefield impression: distant formations, terrain, haze and dramatic sky. No graphic injury, weapon specifications or tactical detail.
4. 6.4–8.2s — Stylized India map with clearly illuminated national boundary outline; keep geography legible and avoid disputed-border claims.
5. 8.2–10.0s — Soldiers standing ready to defend, composed and alert; retain a clear national/headquarters context.

All five visual beats must be perceptible in this one block. Use brisk, intentional match cuts and word-led cues, not a single building shot stretched across 10 seconds.

## Art direction
- Bright, polished cinematic image quality. Emerald/forest green, warm yellow/antique gold, saffron and ivory.
- Clear key/fill/rim separation, visible midtones, clean highlights, detailed but uncluttered compositions.
- No crushed blacks, empty dark frames, muddy exposure, childish/cartoonish styling or random glow.
- Keep essential Hindi typography editable in HyperFrames/GSAP; do not bake text into Blender images.
- Small Three.js motion element only if runtime support is verified and the result adds visible value; otherwise record not integrated.

## Production and QC
- Blender authors high-quality stills/layers; HyperFrames + GSAP own word-level editable typography and deterministic timeline; FFmpeg creates continuous motion/transitions and silent H.264 output.
- Verify exact 1280x720/30fps/10s/frame count; black/freeze checks; inspect representative frames and contact sheet; calculate SHA-256.
- Inspect the actual MP4 and report any creative mismatch. Technical success alone is not acceptance.
- No Blocks 02–27 until explicit user approval of Block 01.

## Status
Register correction committed first. This brief defines the required implementation; no render or QC pass is claimed until verified.
