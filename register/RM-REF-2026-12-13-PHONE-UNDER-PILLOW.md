# RM-REF-2026-12-13 — Phone-under-pillow reference remake

Repository: sanskaroot/root-media-cloud  
Feature branch: feat/motion-engine-phone-safety-20261213  
Date: 2026-12-13  
Status: REGISTERED FIRST — implementation pending  
Reference: YouTube Short a9igyt1bLyM, analyzed duration 85.89 seconds; 24 scene intervals with visual/OCR/Hindi speech analysis.

## User's controlling brief
Make an original Hindi explainer at the same overall production level as the supplied Short. Match the existing pace, scene density, composition clarity, text hierarchy, visual contrast and restrained transitions. Do not redesign it, over-polish it, add unnecessary 3D, or experiment in the name of improvement. Deliver a real review MP4; never claim completion without an MP4 and evidence.

## Governing production system — Sanskaroot Motion Engine
Use the already-registered Sanskaroot Motion Engine constitution in register/SHAURYA_BHAWAN_VOICE_FILM_PILOT.md:
- Blender: selected high-quality stills, transparent layers or hero assets; not frame-by-frame final rendering.
- FFmpeg/FFprobe: zoom/pan/crop, fades, transitions, overlays, final assembly, encoding and technical QC.
- HyperFrames + GSAP: deterministic composition/timelines, timed scene changes and editable Hindi typography.
- Three.js: optional only for a specific genuine 3D camera/object move that adds value and passes a separate benchmark.
- Reuse existing pinned versions and components. No parallel renderer or new framework.

## Reference use and rights
- Use the completed 24-scene/OCR/transcript analysis as a visual planning reference.
- Do not copy the reference's exact frames, presenter, voice, music, graphics or wording, and do not create a near-identical frame-by-frame derivative. Recreate each visual beat with original assets in the same visual grammar. Exact source footage may be used only if the user establishes the necessary reuse rights.
- The target is a new explainer, not a source-video re-upload or lightly modified copy.

## Story and visual grammar
- Target runtime: approximately 80–90 seconds, with scene count and rhythm comparable to the 85.89s reference.
- Portrait 9:16. Use the existing pipeline's supported profile; target 1080x1920/30fps only if verified.
- Story beats: phone under pillow hook; practical RF explanation; distinguish exposure from proven harm; device/SAR context where verified; heat/battery safety; nighttime blue-light/sleep habits; simple practical steps; balanced close/CTA.
- Style: composed graphic-explainer scenes, bold timed Hindi text, clean icons/diagrams, occasional original presenter/doctor-style visual only if assets are available, teal/blue base with warm orange/yellow accents, concise cuts and restrained blur/fade transitions. Keep visual changes aligned with the reference's density rather than adding constant motion.
- No TTS. No narration is added unless a user-owned/authorized audio source is explicitly available. Initial render is silent.

## Scientific accuracy gate
- Verify all medical/safety claims against authoritative sources before final script and overlays.
- Do not repeat unverified source claims about cancer, WHO/Harvard studies, sample sizes, Apple warnings or SAR limits.
- Use careful wording; distinguish established device-safety practices from uncertain health claims. No fearmongering.

## Implementation sequence
1. Read this register and the Sanskaroot Motion Engine constitution before coding.
2. Create a scene/asset manifest from the reference's 24 intervals; preserve the reference's pacing and scene density.
3. Build original stills/graphics; review a contact sheet before animation.
4. Render with HyperFrames + GSAP/FFmpeg using one sequential hosted runner; Blender only for selected stills if the asset adds value.
5. Probe the MP4; check duration, aspect ratio, FPS, codec, frame count, black/frozen frames, text legibility, motion, transitions and SHA-256.
6. Inspect representative frames and full video. Technical QC and creative acceptance are separate.
7. Record commit, workflow run, artifact ID, output SHA, timings, QC and blockers.

## Cost, security and approval boundaries
- Free-first; no paid generation, paid APIs, paid runners, new credentials, billing or external storage.
- No public publishing, main merge, destructive cleanup or changes to unrelated projects.
- Keep generated production media out of public Git history; use short-retention review artifacts only if their contents are suitable for a public repository.
- One sequential runner by default; no parallel fan-out without measured headroom and explicit approval.

## Evidence and status
- Reference analysis: 24 scene intervals; 85.89s.
- Sanskaroot Motion Engine A/B reference: 640x360/24fps/10s; full Blender 1,630.01s vs Blender still + FFmpeg 4.70s (~347x in that test only).
- REGISTER: completed before implementation on this branch.
- IMPLEMENTED / INTEGRATED / REUSED: pending.
- TEST EVIDENCE / render artifact / FFprobe / SHA-256: pending.
- SECURITY & EXECUTION-BOUNDARY EVIDENCE: pending.
- STATUS: PARTIAL — registered only; no video rendered yet.
- BLOCKERS: source-frame reuse not authorized; create original visual assets. Scientific claims require verification.


## Fact-check and editorial lock — 2026-12-13 (before implementation)
- FDA says the weight of scientific evidence has not linked cell-phone RF radiation with health problems: https://www.fda.gov/radiation-emitting-products/cell-phones/radio-frequency-radiation-and-cell-phones
- NCI explains phone RF is non-ionizing and too low-energy to damage DNA; its evidence summary says current evidence suggests cell-phone use does not cause brain or other cancers in humans: https://www.cancer.gov/about-cancer/causes-prevention/risk/radiation/cell-phones-fact-sheet
- India DoT/TEC states the handset SAR limit is 1.6 W/kg averaged over 1 gram of tissue: https://dgtelecom.gov.in/emf-radiation/ and https://www.tec.gov.in/public/sar-lab
- Apple safety guidance says keep a phone/charger well ventilated while charging and do not place a charging device under a pillow, blanket or body: https://support.apple.com/en-in/guide/iphone/iph301fc905/27/ios/27
- JAMA Network Open reports an association between bedtime screen use and shorter sleep/worse self-reported sleep quality in an adult cross-sectional analysis; do not present this as proof of causation: https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2831993
- Editorial wording locked: distinguish RF exposure from ionizing X-rays; do not claim phones cause brain damage/cancer; present SAR as an exposure-compliance measure, not a personal cancer-risk score; separate charging/heat safety from RF-health claims; describe bedtime screen evidence as an association, not certainty.
- This fact-check is complete enough for a balanced explainer. Do not add unsupported WHO sample counts, Harvard claims, Apple cancer warnings, or unverified product-specific warnings.


## Implementation committed — 2026-12-13
- Added motion-film/phone-safety/scene-plan.json: 24 original graphic beats, total 85.89s, variable 2.6–4.69s scene durations, 720x1280/30fps, silent review output.
- Added motion-film/phone-safety/index.html: original SVG compositions with deterministic GSAP timeline; Hindi text remains editable. Visual language follows the reference's graphic-explainer pacing, teal/blue foundation and warm orange/yellow accents.
- Added motion-film/phone-safety/validate_plan.py: checks scene count/order/duration, output profile and prohibited medical overclaims.
- Reused the registered HyperFrames 0.10.18 + GSAP 3.14.2 + FFmpeg path. Blender/Three.js are intentionally not forced into this 2D graphic-explainer because the reference grammar does not require a true 3D shot; use them only if a later shot proves it needs them.
- No source frames, presenter, original voice, music, or protected graphics were copied. No TTS or narration; first render is silent as requested.
- Code commits: scene plan 57495dda1c5e960b71dcf2e8d4d4a9d5e9bbec99; validator 52a9b5cd152dd985dab91327ad4bc754a2c5b09b; composition 5f1498c86f6ce8b3ae684847b4604f9fbd6fcea8.
- Runtime workflow and render/QC are the next gate; no MP4 or GREEN status is claimed yet.


## Render gate failure + corrective plan — 2026-12-13 (registered before next implementation)
- Run #49114513291 / head `aea824bd9d9684453cdae02bb35b6fc09506e388`: scene-plan validator PASS (24 scenes, 85.89s, 720x1280, 30fps, silent); FFmpeg and Noto Sans Devanagari install PASS; GSAP 3.14.2 and HyperFrames 0.10.18 install PASS.
- Failure: `hyperframes lint phone-safety/index.html --json` exited 1. The workflow redirected stdout to `output/hyperframes-lint.json`, so the job log does not expose the CLI diagnostic; render/QC/artifact steps were skipped. No MP4 exists from this run.
- Corrective implementation must first capture both stdout and stderr without discarding diagnostics, record CLI help/version, verify supported lint/render command syntax against the pinned 0.10.18 CLI, and test a one-frame/short-duration composition before attempting the full 85.89s output.
- Do not treat an HTML/GSAP animation page as a valid HyperFrames composition until the pinned CLI confirms it. If HyperFrames does not support this page format, use the already-registered engine's supported renderer path (browser capture/FFmpeg assembly) rather than guessing CLI syntax or claiming HyperFrames integration.
- Acceptance: a short render must produce a playable MP4 with visibly changing frames and readable Hindi before full render; full render must then pass duration/profile/black-frame/freeze review and SHA-256. Visual comparison must target reference-level scene density, clarity, timing, contrast and transitions; no claim of exact clone or rights-infringing source-frame reuse.
- Status: BLOCKED at renderer/lint integration. No review MP4, no QC, no SHA-256. User requires benchmark-level visual quality; technical success alone is not creative acceptance.


## Diagnostic captured — HyperFrames lint failure — 2026-12-13
- Run #49115148984 / commit `5ba2d0f08b1597ca344dcecca8070129d24f8c38`: environment, plan validator (24 scenes / 85.89s / 720x1280 / 30fps), GSAP install and HyperFrames CLI install all PASS. Lint now emitted its full JSON diagnostic; render/QC/upload skipped.
- Exact finding 1: `invalid_inline_script_syntax` at `index.html:82:127`, parser reports `Unexpected token (48:126)`. Inspection points to the generated SVG foreignObject HTML string embedding a single-quoted font-family inside a single-quoted JavaScript string; correct quoting and run a JS syntax check before lint.
- Exact finding 2: `font_family_without_font_face` at `index.html:13:6`; HyperFrames cannot package the OS-installed Noto Sans Devanagari font for cloud rendering. Add a renderer-resolvable font source (Google Fonts family or captured local WOFF2 with @font-face) and verify Hindi glyph shaping in rendered frames.
- No MP4 exists. Do not skip these checks or suppress lint. Next: correct only these two reported issues, run lint, then render a short smoke preview before full render.
