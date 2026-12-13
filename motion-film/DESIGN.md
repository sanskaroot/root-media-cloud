# Shaurya Bhawan Motion Film — Visual Identity

## Style Prompt
Premium Indian defence documentary: monumental, precise, human and quietly heroic. The film should feel like a modern museum installation in motion, not a gaming trailer or a generic AI slideshow. Use deep midnight ink, warm ivory, brushed antique gold and a restrained vermilion signal accent. Compose with architectural grids, cartographic lines, measured negative space and tactile paper/metal textures. Motion is deliberate: maps travel with purpose, structures assemble in layers, typography lands with authority, and transitions carry the story forward.

## Colors
- Midnight ink: #101C2B — primary canvas
- Deep slate: #203449 — panels and map landmass
- Warm ivory: #F3EBDD — primary text
- Antique gold: #C9A45C — architecture, route, key facts
- Vermilion: #B84A3A — limited alert/marker accent
- Mist blue: #8FA8B8 — secondary cartographic lines

## Typography
- Hindi display and body: Noto Serif Devanagari (bold/regular; editorial authority)
- Data labels and English metadata: IBM Plex Mono (tabular numerals)
- Use one expressive Hindi face per scene; use mono only for small factual labels and coordinates.
- Minimum rendered sizes: Hindi headline 60px at 1920x1080; body 28px; data labels 20px.

## Motion Language
- Map camera: smooth, intentional geographic push-in with route draw-on and pin arrival.
- Architecture: layered parallax, east/west wing reveal, central circular motif assembly; no fake real-world exact floorplan.
- Type: staggered, decisive entries; counters animate only to sourced values.
- Scene handoff: push/zoom-through as primary; gold line wipe and soft light bloom as accents.
- Ambient motion: slow map drift, subtle glints, moving route dash, gentle depth parallax. Avoid perpetual zoom on every scene.
- Sound: preserve original narration; add restrained original percussive/air/metallic accents and low instrumental bed only if produced from free tools and kept under speech.

## What NOT to Do
- No static still-image slideshow or a single repeated zoom effect.
- No copying reference footage, script, graphics, music or branding.
- No invented building details, operational/security details, military imagery implying classified activity, or unsupported claims.
- No excessive flag overlays, weapon montages, gaming HUDs, cheap glitch spam or unreadable tiny captions.
- No AI-generated talking-head/voice clone and no replacement narration.


## Director's treatment and composition rules — 2026-12-13

- Every narration-timed scene is a discrete visual sequence with explicit in/out, purpose, camera direction, back-to-front layer order, headline/supporting copy, caption-safe zone, transition out, and four timed micro-beats. The generated `storyboard.json` carries this shot plan for review and reproducibility.
- Scene and caption DOM elements carry their own `data-start` / `data-duration` lifetimes; scene exit is explicit so stale layers cannot sit above later scenes. The renderer is not expected to infer or repair layout intent.
- Captions occupy a dedicated bottom safe band (left/right inset 180px, bottom 112px, max height 142px); visual stage is lifted to preserve separation. Scene titles, visuals, captions and footer have separate zones.
- Art direction per sequence: map push and route draw; legacy timeline; abstract location locator; conceptual architectural parallax reveal; sequential metric counters; circular-core design explanation; green-systems flow; directorate network hub; dignified held outro. Use restrained movement and clear negative space; avoid generic cards, repeated zooms, clutter and fake building plans.
- HyperFrames validation remains fail-closed. Do not mark decorative overlaps as acceptable just to silence diagnostics; correct the actual geometry/lifetime/stacking first.
