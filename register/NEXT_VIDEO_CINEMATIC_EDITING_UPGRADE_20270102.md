# Next Video Cinematic Editing Upgrade — 2027-01-02

**Status:** REGISTERED — mandatory creative direction for the next benchmark video. This is a forward-looking upgrade; it does not alter or overwrite the already-published Printing Again MP4.

## User feedback to preserve

The Printing Again benchmark is positively approved for its narration, voice-to-text relationship, Hindi typography and overall direction. Preserve that quality. The user specifically requests the following refinements in the next video:

1. Remove the thin yellow line repeatedly appearing/disappearing along the bottom. Treat it as unwanted decorative/progress UI; do not render it anywhere unless a future script explicitly requires a meaningful timeline.
2. Keep the current strong typography and voice relationship, but make large headline/key-phrase text use a deliberate multi-colour treatment rather than one flat colour. Use colour to distinguish meaningful words/semantic roles, not random rainbow colouring.
3. Large text currently arrives and exits too quickly. Give headline typography a graceful entrance, readable hold and graceful exit, with smooth easing and enough screen time for a first-time viewer to read it.
4. Image changes currently create a dark dip/flash before the next image appears. Eliminate this. Maintain continuous background/luminance and use designed transitions between outgoing and incoming visuals.
5. Images should move slowly and enter from varied directions/treatments. Do not reveal every image full-screen at once. Compose editorial layouts: framed image windows, picture-in-picture, left/right split-screen, top/bottom split-screen, layered foreground/background, cropped detail panels, and multiple relevant images on one canvas.
6. Use HyperFrames + GSAP + Three.js to create purposeful designed backgrounds and layered scenes. The image can be a framed insert over a designed background; it need not fill the entire screen.
7. Preserve narration sync, clarity, and factual integrity. The viewer must have time to understand the spoken idea and read the on-screen text.

## Creative direction: v7.5 “Cinematic Editorial Composition”

The next benchmark should be treated as an evolution of v7.4, not a replacement for its sentence-to-scene rule. Every sentence/semantic beat still receives a distinct, purposeful composition. Add the following:

### A. Typography system
- Preserve the proven Devanagari font/rendering path and animate complete words or lines, never individual Devanagari glyphs in ways that can break shaping.
- Use a restrained semantic palette: warm ivory/white for primary reading text; cyan/teal for technology/data; amber/gold for money, key figures or caution; coral/red only for risk/problem; green only for verified positive outcomes; muted secondary colour for context. Adapt palette to the story and maintain strong contrast.
- Colour only selected high-value words or phrases within a headline; keep the rest neutral. Do not colour every word or change colours arbitrarily.
- Use controlled text hierarchy: one dominant headline, supporting line/data label, and existing full narration captions. Avoid competing oversized text blocks.
- Text entrance: generally 0.45–0.80 s with smooth ease-out (fade + small directional offset/scale or mask reveal); exit: generally 0.35–0.60 s with ease-in. These are starting ranges, not rigid constants.
- Hold the complete headline long enough to read comfortably. Default editorial target: at least 1.5–2.5 s after full reveal for a short phrase; longer for dense or numerical text. Extend based on word count and phone-size review. Never sacrifice readability to hit a motion quota.
- Stagger only a small number of semantic words (roughly 80–140 ms) when it improves emphasis. Avoid frantic per-word popping. Respect spoken emphasis, not just equal timing.
- Use easing and follow-through; avoid linear movement, abrupt disappearance and continuous distracting bouncing.

### B. Image motion and transition grammar
- Keep a continuous, stable base canvas. No black/dark flash, opacity-to-black gap, or brightness dip between ordinary scene changes.
- Use cross-dissolve, masked reveal, directional slide, slow push/pull, parallax hand-off, match cut, or restrained whip transition only when the narrative and outgoing/incoming motion justify it.
- Vary transition direction and layout intentionally across scenes (left, right, upward, downward, depth/scale, masked reveal); do not randomize. Track screen direction and approximate motion speed across adjacent scenes unless a deliberate reversal communicates meaning.
- Default image treatment: slow camera drift/push/pan over approximately 4–8 s per visual beat where scene duration permits. Use gentle parallax/depth separation and subtle scale changes; do not animate still images so aggressively that they become distracting.
- Transition duration starting range: approximately 0.35–0.70 s for most scene hand-offs; use shorter/longer only when pace and story justify it. The transition must not obscure key facts or create an empty/dark frame.
- Prefer continuous compositing: incoming image begins over/within the existing background before the outgoing image leaves. Keep background tone and luminance stable across the hand-off.
- No repetitive single-card template. Preserve v7.4 zero-repeat composition: no two consecutive semantic beats should reuse the same overall layout silhouette.

### C. Editorial composition library
Select the composition that explains the sentence best; rotate among these patterns:
- Full-bleed cinematic image with slow camera move.
- Framed image/card window over an authored HyperFrames background (grid, gradient, abstract 3D environment, data texture, newsroom/editorial set).
- Picture-in-picture: primary visual plus a smaller supporting image, map, document or evidence crop.
- Two-panel left/right split for comparison, cause/effect or before/after.
- Top/bottom split for sequential evidence or parallel contexts.
- Asymmetric magazine/editorial layout with a large image and one or two small supporting inserts.
- Detail crop/macro panel to reveal a relevant object, number, document or texture.
- Layered 2.5D foreground/midground/background with restrained depth and camera movement.
- Data-led scene: chart, number, map or diagram integrated into the designed background, not a generic slideshow card.

Every insert must add meaning. Avoid decorative image grids that compete with narration. Keep important subjects, labels and captions inside mobile-safe margins. Never crop away factual context or imply that illustrative AI imagery is documentary evidence.

### D. Audio, pacing and narration
- Preserve the successful Maya2 narration/voice workflow, voice identity and audio QC profile unless a new project-specific register approves a change.
- Keep text reveals keyed to authored narration timing and semantic emphasis. Current phrase-weighted timing is an estimate, not phoneme-level alignment; do not claim perfect word sync.
- Preserve full spoken captions and the user's existing no-extra-music/no-extra-voiceover constraint unless explicitly changed.
- Use J/L audio continuity only when it helps a visual transition; never introduce unwanted sound effects/music by default.

## Engineering implementation guidance

- Renderer remains HyperFrames + GSAP + Three.js; FFmpeg remains final mux/QC. Do not use PPT/slideshow or Remotion as final renderer.
- Build reusable GSAP transition helpers for: masked reveal, directional panel slide, cross-dissolve without dark gap, slow Ken Burns/push-pull, split-screen reveal, framed insert entrance/exit, and parallax hand-off.
- Define a small tokenised palette and timing/easing constants in one place; scene-specific overrides must be explicit and documented.
- Remove or disable the recurring bottom yellow line/progress decoration at the source component level. Add a regression test asserting the unwanted element/selector is absent from rendered HTML and/or scene DOM.
- Add automated checks for no unintended black frames/luminance collapse at scene boundaries, no empty gaps, no overlapping text/caption regions, valid image bounds and mobile-safe margins. A simple frame sample check is not a substitute for human playback review.
- Generate a contact sheet plus selected transition/key-frame strips. Review actual rendered video at normal speed on a phone-sized display, not only still frames.
- Do not regenerate narration or source images merely to implement editing changes. Reuse approved voice/assets where they remain semantically appropriate; regenerate only when the new script/storyboard requires new material.
- No paid APIs, new subscriptions, billing, secrets or credentials. Prefer existing free/open tooling and cached assets.
- Do not modify or overwrite the existing Printing Again release. The next benchmark is a new production with its own register, branch, run evidence and Release.

## Mandatory acceptance gates for the next benchmark

1. Root register, this upgrade register, master Printing Again benchmark, topic production register, v7.4 visual benchmark, voice and asset registers are read before work.
2. Storyboard shows deliberate layout variety and records transition type/direction, image crop, camera motion, background, text palette and text hold duration per beat.
3. No recurring thin yellow bottom line/progress bar in any scene.
4. Large text uses restrained semantic multi-colour emphasis, smooth entrance/exit, and verified readable hold.
5. No black/dark flash or luminance dip at normal scene changes; outgoing/incoming images overlap or transition continuously.
6. Slow image motion is visible but subtle; direction/layout variation is intentional and no consecutive beats reuse the same composition silhouette.
7. Split-screen, framed inserts, picture-in-picture and designed backgrounds are used where they genuinely clarify the story; not forced into every scene.
8. Devanagari shaping, captions, contrast, safe margins and small-screen readability pass visual review.
9. HyperFrames lint, GSAP warnings, Python/Node tests, FFmpeg pre-mux/final QC, complete decode, ffprobe and SHA checks all pass.
10. Human review watches the complete render at normal speed and confirms text can be read without pausing. Automated checks alone cannot grant editorial GREEN.
11. Release is published only after all gates pass; read back the exact Release asset and evidence. No merge to main without explicit approval.

## Research references and applied principles

- Oxford training resource, “Motion Design for Communication”: kinetic typography must remain readable; use clear hierarchy/contrast; animate Devanagari by word or line because glyph-by-glyph motion can break shaping; motion should not compete with reading. https://oxford.edu.eu/training/animation-and-motion-graphics/4/
- University of the West of England film guidelines: graphics should be clean and bold; transitions need a purpose; split-screen can communicate two simultaneous views. https://www.uwe.ac.uk/-/media/uwe/documents/about/services/film-guidelines-2018.pdf
- University of Southern Denmark, “Guide to Visual Storytelling”: allow viewers longer to absorb information; use transitions/cutaways to maintain flow; pace should fit the narrative. https://findresearcher.sdu.dk/ws/portalfiles/portal/289288809/Guide_to_visual_storytelling_ENG_online.pdf
- StudioBinder, “Ultimate Guide to Scene Transitions”: choose cuts, dissolves, match cuts, wipes, whip pans and J/L cuts according to the story rather than applying effects indiscriminately. https://www.youtube.com/watch?v=TKXBAaQB03U
- Nikon, “Cut to the chase”: match cuts connect shapes/actions/movement; plan composition and speed continuity. https://www.nikon.nl/nl_NL/learn-and-explore/magazine/tips-and-tricks/cut-to-the-chase-10-tricks-to-add-pace-and-energy-to-your-edits

**Research synthesis:** the upgrade is not “more effects everywhere.” It is clearer editorial hierarchy, longer reading time, motivated movement, continuous visual hand-offs, purposeful split/framed compositions, and a consistent visual language. The user’s approved voice/text quality is preserved; the next benchmark raises the cinematography and edit design.

**Status:** REGISTERED / NEXT-BENCHMARK REQUIREMENT. No code, existing MP4, workflow or Release has been changed by this registration.
