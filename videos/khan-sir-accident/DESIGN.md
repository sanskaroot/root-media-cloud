# DESIGN.md — Khan Sir Accident Motion Film

## Style Prompt
Premium midnight investigative motion picture with a story-podcast sound spine. Spatial, cinematic, tactile 2.5D/3D environments—not slides. Alternate narrator/podcast bridges with fully staged CGI highway, vehicle, route, toll, fog, rescue and hospital scenes. Purposeful camera language, layered depth, atmospheric perspective and editorial Hindi typography integrated into action.

## Colors
- #08111F — midnight navy / base environment
- #B9C4D0 — fog grey / atmosphere
- #FFB547 — amber / route, key words, hazard cues
- #E34B4B — emergency red / brief impact accent
- #F5F7FA — white / primary typography

## Typography
- Mukta — Hindi display and scene headlines; verify Devanagari shaping
- Rajdhani — Latin numerals, time, map metadata and compact labels

## Motion Signature
- Three.js: spatial highway, reusable white SUV and dark rescue SUV rigs, road/toll/map/hospital sets, layered fog and motivated 3D camera tracking.
- GSAP: paused seekable timelines, staggered kinetic headlines, SVG route drawing, camera-wrapper moves, headlight/fog/road-line transitions and restrained impact choreography.
- HyperFrames: deterministic master timeline, scene tracks, narration audio and composition duration.
- SVG/HTML: all Hindi typography, labels, route diagrams, locator arrows and editorial data graphics.
- FFmpeg: audio cleanup, loudness, music ducking, SFX mix, H.264 encode and technical QC.
- Blender: optional only for a hero asset/deformation that Three.js cannot achieve; save the headless script and source asset.

## Composition Rules
- Portrait 1080x1920, 30fps, 91.946667s (verified narration duration).
- Narration is audio-only: NO subtitles, captions, transcript overlays, SRT, Whisper or word-by-word highlighting.
- On-screen text is limited to concise headlines, keywords, names, locations, dates and numbers from script/storyboard.
- Every shot has active environment/foreground, moving hero subject or camera, and integrated graphic typography. New visual information every 2–4 seconds.
- Distinct motivated camera language per shot; no repetitive zoom-only scenes.
- Build hero-frame layout before animation; keep text readable while atmosphere moves.
- Every scene has an entrance and motivated transition; only final shot may fade out.
- Keep text within central 82% safe area; never split Devanagari glyphs/matras.

## Podcast Audio Direction
- Supplied narration is the story spine: clear, forward and natural.
- Use restrained night-road ambience, engine/tire movement, toll mechanism, fog-muted atmosphere, impact transient, rescue/hospital ambience and resolved ending only where licensed and credited.
- Music ducks under narration. SFX are sparse and motivated; never bury speech.
- No invented dialogue, emergency-call audio, clinical readings or documentary evidence.

## What NOT to Do
- No PowerPoint, slide deck, static slideshow, still-image sequence or generic title-card film.
- No subtitles, captions, transcript overlays, SRT or word-by-word highlighting.
- No unlicensed reference frames, presenter likeness, footage, 3D models, sound or music.
- No invented accident evidence, exact road geometry, medical readings or police records.
- No unverified place-name labels burned into final.
- No nondeterministic animation, autonomous loops, Math.random, Date.now or infinite GSAP repeats.
