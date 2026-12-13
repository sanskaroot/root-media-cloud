# DESIGN.md — Khan Sir Accident Motion Film

## Style Prompt
Premium midnight investigative 2.5D explainer. Recreate the reference's alternating presenter-led beats and cinematic CGI highway scenes using original assets. The visual language is tactile and spatial: layered road planes, atmospheric fog, deep parallax, strong vehicle silhouettes, restrained amber route graphics, precise Hindi typography and purposeful camera moves. It must read as one continuous motion film, never as a PowerPoint deck or static slideshow.

## Colors
- #08111F — midnight navy / base environment
- #B9C4D0 — fog grey / secondary information
- #FFB547 — amber / route, key words, hazard cues
- #E34B4B — emergency red / short impact accent only
- #F5F7FA — white / primary typography

## Typography
- Mukta — Hindi display and scene headlines; verify local Devanagari shaping before render
- Rajdhani — Latin numerals, time, map metadata and compact labels

## Motion Signature
- Three.js camera tracking, orbital 3/4 vehicle views, overhead road views, layered 2.5D maps and depth-based parallax.
- GSAP choreographed entrances, route-line builds, kinetic Hindi keywords and transition timing.
- HyperFrames owns the deterministic master timeline and scene durations.
- FFmpeg handles audio, encoding, frame inspection and technical QC.
- Use a restrained vocabulary: headlight-flare reveal, fog dissolve, road-line wipe, whip-pan for the impact beat, warm wedding-light dissolve, calm clinical fade.

## Composition Rules
- Portrait 1080x1920, 30 fps, approximately 63 seconds.
- Every shot has atmosphere/background, moving hero subject and typography/subtitle layers.
- Keep text in safe area; never split Devanagari glyphs or matras.
- Use 3–7 large key words; narration remains audio-only; no scene headlines or captions.
- Every scene has a distinct camera or motion idea; avoid repetitive ambient zoom.
- Prefer reusable geometry and transforms to expensive per-frame effects.

## What NOT to Do
- No PowerPoint, slide deck, static slideshow, or generic title-card sequence.
- No unlicensed original reference frames, presenter likeness, footage, 3D models, or music.
- No invented accident evidence, exact road geometry, medical readings, or police records.
- No gore or graphic injury depiction.
- No unverified place-name labels burned into the final.
- No nondeterministic animation, autonomous loops, Math.random, Date.now, or infinite GSAP repeats.


## User-approved text rule
- No subtitles, captions, transcript overlays, SRT, Whisper, or word-by-word speech highlighting.
- Narration is audio-only. Use concise scene-specific headlines, keywords, names, locations, dates and numbers selected from the existing script.
- Typography must be editorial labels integrated into each animated scene, never a full spoken-line transcription.
