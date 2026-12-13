# Shaurya Bhawan Block 01 — superseding creative correction
Date: 2026-12-13
Branch: feat/shaurya-blender-block01-20261213
Parent pilot register: register/SHAURYA_BHAWAN_VOICE_FILM_PILOT.md

## Supersedes
This addendum supersedes any conflicting Block 01 creative direction in older shot lists, briefs, or prototype scripts. The previous building-only Block 01 and generic radial-light shot are rejected as incomplete.

## Approved Block 01 scope
- Duration: first 10 seconds of the source narration; silent video output. Do not add narration/audio to this block. Original audio remains immutable and is muxed once only during final approved 27-block master assembly.
- Script source: existing Whisper transcript JSON from Actions artifact 16653539057 / run 49061123223. Preserve raw ASR token and separately record a cautious Hindi-normalized suggestion; do not present uncertain ASR spellings as verified.
- User requires word-by-word visual coverage in spoken order: one visual cue/image record per spoken word/token. Keep function words represented by a meaningful related visual cue, not omitted.
- Within this single 10-second block, sequence must clearly show: (1) Shaurya Bhawan / conceptual multi-building headquarters reveal, (2) Indian Army personnel/formation, (3) a broad, non-graphic historical battlefield impression, (4) India map with illuminated national boundaries, and (5) soldiers standing ready to defend. Use brisk, readable cinematic beats; these subjects/actions are mandatory, not optional.
- Do not depict real security-sensitive facility layouts, operational military positions, or weapon specifications. Architecture is a conceptual visual, not a factual reconstruction.
- Bright, premium, polished cinematic art direction: emerald/forest green, warm yellow/gold, saffron and ivory; clear midtones, strong subject separation, readable lighting. No lifeless black/dark frames.
- Target 1280x720, 30fps. Silent H.264 MP4. No subtitles unless specifically present as word-level editable emphasis; keep text editable in HyperFrames/GSAP, not baked into Blender imagery.
- Tool routing: Blender stills/layers; HyperFrames + GSAP deterministic word typography/timeline; FFmpeg motion/assembly/QC. Small Three.js animation only if runtime support is verified and it materially improves the result; otherwise report it as not integrated.
- Contact sheet and actual MP4 must be inspected. Technical QC alone is not creative acceptance.

## Word timing boundary
- Transcript indicates the first 10 seconds include tokens beginning: Saurivhan (0.05–4.28), Bhajdiya (4.63–5.02), Sena (5.02–5.22), ki (5.22–5.32), Neh (5.32–5.43), Mukhyala (5.49–5.87), ki (5.87–6.00), Puri (6.00–6.72), Kahani (6.73–7.84), Kaltna (7.89–8.59), ki (8.59–8.84), je (8.84–9.09), des (9.09–9.47), ki (9.47–9.72), Surakcha (9.72–10.73).
- The 10-second cut falls inside the ASR token “Surakcha”; do not pull later tokens “se/chude” into the first 10 seconds.
- Naturalized Hindi suggestions (e.g. “शौर्य भवन”, “भारतीय”, “सेना”, “नए”, “मुख्यालय”, “पूरी”, “कहानी”, “कल्पना”, “देश”, “सुरक्षा”) remain editorial suggestions pending direct transcript/audio validation. Keep raw token + normalized suggestion in the word map.

## Execution and approval gates
1. This addendum is the Gate Register entry and must be committed before any implementation.
2. Then revise Block 01 shot list, Blender brief/script and create the auditable word-to-visual manifest; preserve Blocks 02–27 unchanged.
3. Render only Block 01 on one sequential free runner. Do not dispatch full-film/27-block production.
4. Deliver verified MP4 + contact sheet/storyboard + FFprobe/QC evidence + SHA-256. If runner dispatch is unavailable from this branch or any required dependency is unsupported, report BLOCKED with exact evidence.
5. Do not start Block 02 until user explicitly approves Block 01.

## Status
REGISTERED FIRST. Implementation, render, QC and creative review are pending. No MP4 completion is claimed.
