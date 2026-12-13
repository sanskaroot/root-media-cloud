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


## User visual-review feedback and next creative revision — 2026-12-13 (REGISTER FIRST)
### Feedback accepted
- User praised the improvement in the Hindi text and overall direction; preserve that progress rather than redesigning the film.
- Correct the composition/framing: the upper visual must not be cropped or pushed against the top edge. Reposition and scale the hero visual within deliberate safe margins; preserve the intended visual rather than clipping it.
- The 24-scene film must have meaningful motion inside every scene, not merely 24 mostly static compositions. Add purposeful camera/object/diagram movement, layered parallax, reveals and transitions, with pacing appropriate to each beat.
- Use **Three.js and GSAP heavily and visibly**:
  - Three.js: real 3D scene geometry/objects, camera movement, depth, lighting and parallax where they genuinely serve the shot.
  - GSAP: scene timelines, coordinated object motion, camera/transform animation, kinetic typography, staggered reveals and transitions. Avoid token/nominal integration; both must be used in the rendered output and evidenced.
  - Keep the pipeline deterministic and pinned; do not add paid services or a parallel renderer without approval.
- Hindi typography: preserve the improved wording, size and pacing; introduce intentional multicolour word/phrase emphasis with a controlled palette and strong contrast. Do not make every glyph randomly colourful.
- Remove the opaque text backing panel. Place text directly over the scene; use careful placement, shadow/stroke/gradient or a subtle local scrim only if required for legibility. No full-width text box by default.
- Use real photographs and real video footage where they materially improve the explainer (e.g. real phone/device, bedroom/charging context, credible real-world illustrative footage), blended with original 2D/3D graphics. Do not postpone real assets indefinitely, but do not fabricate assets as documentary evidence.
- Rights/editorial gate: use self-created, public-domain, Creative Commons or otherwise properly licensed footage/images, recording source and licence/attribution in the asset manifest. Do not download/reuse arbitrary copyrighted frames from the reference Short. If suitable rights-cleared media is unavailable, state the gap and use clearly illustrative original 3D/graphics rather than falsely presenting synthetic imagery as real footage.
### Visual acceptance checklist for next render
1. Top visual correctly framed, no accidental crop or top-edge crowding.
2. All 24 scenes show purposeful internal motion; inspect representative frames and motion across full timeline.
3. Three.js is used for genuine 3D shots and GSAP is used for orchestrated scene/timeline animation; record versions, scene IDs and evidence.
4. Colour-emphasised Hindi typography is readable and directly composited over the scene without opaque caption panel.
5. Real licensed imagery/video is used where it improves authenticity; asset provenance/licence is recorded.
6. Compare pacing, composition clarity, density, contrast and polish against the supplied reference's visual grammar without copying protected material.
7. Run technical QC and human visual review separately; no creative PASS based only on ffprobe/lint.
### Current render evidence / honest status
- Run #49115374769 succeeded on commit `8ee9c8ca22849be3373fc6480472f581de63f50d`.
- Artifact `phone-under-pillow-motion-engine-review`, ID `16676442669`, contains MP4 and QC evidence; MP4 85.90s, 720x1280, 30fps, H.264, silent, 7,833,011 bytes; MP4 SHA-256 `837b60be679b06cb0c37edd8aa227f7b9e9184de6e99d84666ad9d2294251661`.
- Technical QC PASS: duration/profile/codec/pixel format/silent output/file size/scene-change sampling/no-black-frame checks passed.
- Visual review PARTIAL/NOT ACCEPTED: contact sheet review found poor hero framing/scale, excessive empty space and repetitive compositions. The user praised text clarity/pacing but requested coloured text and removal of opaque backing panel.
- Freeze detector emitted events on intentional holds/static portions; those are review-only and are not treated as an automatic failure. Human motion review remains required.
- Current implementation did not use Three.js or Blender; GSAP is present. Do not claim Three.js integration until implemented and visible in rendered shots.
- Current artifact is a review render, not final delivery. No narration/audio has been added.
### Required sequence
Register this feedback first → implement visual correction and genuine Three.js + GSAP motion → add rights-cleared real assets with provenance → render → inspect contact sheet and full video → technical + visual QC → commit/report.


## Implementation batch — Visual Upgrade v2 (2026-12-13)
### REGISTERED BEFORE SOURCE CHANGES
- Preserve 24-scene timing, Hindi copy and the stronger text pacing from review render.
- Reframe artwork in a safe hero area (centered lower than the prior top-heavy/cropped composition); enlarge the visual stage and reduce dead space.
- Remove the opaque caption card and its vertical backing stripe. Overlay title/caption directly on the scene with subtle shadow/outline only.
- Use controlled multi-colour Hindi text emphasis (warm gold + mint/cyan + ivory); animate title/caption word groups with GSAP stagger while retaining readable holds.
- Add scene-specific GSAP motion: camera-like pan/zoom, object drift/rotation, wave pulses, orbit movement, diagram builds, heat shimmer, airflow, bell pulse, moon drift and transitions. No scene may remain a static card for its full duration.
- Integrate Three.js in the rendered composition, not merely as an installed dependency: create reusable 3D phone hero geometry, camera/light/depth, subtle moving particles and scene-linked transforms. Keep SVG illustrations as supporting overlays where appropriate.
- Real footage/photo use: first inventory existing rights-cleared assets and available free public-domain/CC sources. Only include assets whose origin/licence can be recorded in an asset manifest. Do not hotlink unlicensed stock or reuse reference-video frames. If no verifiable suitable asset can be secured in this batch, explicitly record the gap; do not label synthetic visuals as real.
- Maintain 720x1280/30fps/85.89s silent review encode and pinned tool versions; no paid API/service.
### Implementation acceptance
- Three.js import/runtime visible in render and smoke-tested; GSAP timelines animate all 24 scenes.
- Hero framing safe and larger; no unintended crop.
- No opaque caption panel; multi-colour text directly on scene remains readable.
- Technical QC plus visual contact sheet and representative motion review required. Technical pass alone is not visual acceptance.


## Visual Upgrade v2 implementation activity
- Register-first plan commit: `e241d0b4acee203cba6f732fd74f8d4940129f5e`.
- Caption panel removal, direct colour-emphasised text, per-word GSAP reveal and per-scene SVG motion: `ef2d45bd0264477595aef6ce109da79348f754e9`.
- Genuine Three.js module: 3D phone body/screen/camera island, pillow, lights, RF rings, particles; scene-linked GSAP transforms and camera animation: `345c800c1a526108f6c92eff23eba0ad23f4b57d`.
- Pinned Three.js 0.160.1 in package manifest: `c44faf23195d00d63f6a8673ba805f4e0fcba0b5`; render workflow installs pinned Three.js: `d2d48b495a7ceaa5584a28e73ab56ad10eeaba01`.
- First lint attempt exposed a literal escaped newline in the inline GSAP script. Exact syntax corrected in `2c42dae4892be94c1b0517d243af7b69981e6d27`. Earlier lint failure run #49116541646 was on pre-fix commit `ef2d45bd...`; render was skipped, no new MP4 created by that run.
- Latest verification run after correction: #49116661835, queued at time of registration; previous full Three.js workflow run #49116594564 was in progress on prior commit. Do not count either as passed until final run and logs confirm.
- Real-footage sourcing: a potentially suitable Wikimedia Commons CC BY-SA 4.0 photograph was identified: “The phone lying on the desk.jpg” by Ibrohim Toxirov, source page https://commons.wikimedia.org/wiki/File:The_phone_lying_on_the_desk.jpg. Its visible scene is a phone and charging cable on a desk, not a bedside scene; not yet downloaded or integrated. Licence attribution/share-alike obligations must be included if used. No real footage has yet been integrated into the current MP4.


## Visual Upgrade v2 — render #49116661835 QC result (2026-12-13)
- Run: https://github.com/sanskaroot/root-media-cloud/actions/runs/49116661835; head commit `2c42dae4892be94c1b0517d243af7b69981e6d27`; job `render-review` completed SUCCESS. All workflow steps passed: dependency/font install, 24-scene plan validation, pinned GSAP/HyperFrames install, lint, 85.89s render, probe/motion/black-frame/SHA checks, artifact upload.
- Artifact: `phone-under-pillow-motion-engine-review`, ID `16676584762`, ZIP 10,325,040 bytes, expires 2026-12-16. MP4: 85.90s, 720x1280, 30fps, H.264/yuv420p, silent, 10,262,035 bytes. SHA-256: `03745f68023ff3379a0f57f77de2efa559b24916560277e86af50a7d23a6fcfa`.
- Automated technical QC: PASS; 24-scene plan validation PASS; no black-frame events; no audio by design. Freeze detector events are review-only.
- Human visual QC: NOT ACCEPTED / PARTIAL. Contact-sheet inspection shows the hero/art layer is still clipped against the top edge in multiple scenes, the central visual area is substantially underused/empty, and compositions repeat similar abstract line/icon motifs. The output has improved direct multi-colour captions and no opaque caption panel, but this does not offset the framing/density defects.
- Three.js runtime/visible 3D contribution is NOT independently evidenced by the current QC package; code presence and a successful browser render are not proof of meaningful 3D in the final frames. Need targeted runtime evidence (console/WebGL status + frames where 3D geometry is clearly visible) and scene-by-scene motion review.
- Real photograph/video footage: NOT integrated. No provenance/licence asset manifest exists in this render package. Do not claim authentic footage use.
- Decision: keep artifact as technical review evidence only; do not mark creative acceptance, final delivery or publish-ready. Next corrective batch must register first: reposition/scale art inside safe frame, enlarge/compose hero visuals to occupy central stage, diversify 24 scenes with scene-specific visual storytelling, and add runtime evidence for Three.js/GSAP. Integrate a suitable rights-cleared real image/video only when its relevance and licence are verified and recorded.
- Status: TECHNICAL GREEN; CREATIVE PARTIAL/BLOCKED; FINAL DELIVERY NOT APPROVED.


## User-directed source-frame workflow proposal — 2026-12-13 (REGISTER FIRST; rights gate pending)
- User's revised direction: stop inventing/re-designing the 24 visuals. Inspect the supplied Short frame by frame; use the 24 corresponding visual beats as the primary source input to a HyperFrames/Blender enhancement workflow; make restrained improvements while preserving the source compositions; then assemble a new video from the enhanced raw visual assets.
- Exact source URL supplied again: https://youtube.com/shorts/a9igyt1bLyM?si=7_C0azPeDADNL9mL
- Historical record correction: the earlier 24 items recorded in this task are 24 scene intervals/visual descriptions across 85.89s, not a verified archive of 24 extracted image files. No repository path, artifact ID or checksum for a 24-frame image set was recorded. Do not claim those original image files are already available; locate/recover them only if an actual prior asset/archive can be verified.
- Rights gate: before extracting and reusing the third-party video's exact frames as image-to-image source material or producing lightly modified derivatives, establish that the user owns the video or has explicit permission/licence covering frame reuse and derivative works. Until then, exact-frame extraction/reuse is BLOCKED; use the 24-scene analysis only to create independently authored compositions, not traced/copy frames.
- After rights are established and source assets are actually available: register the exact 24-frame inventory (file names, source timestamps, dimensions, checksums, rights/provenance), choose HyperFrames or Blender based on a measured one-frame/one-shot enhancement test, preserve the source framing and improve only agreed details, inspect a contact sheet, then render/verify each output before final assembly. Do not launch a blind 24-frame batch before the test passes.
- No narration/audio at this stage; no paid APIs/services, new credentials, public publishing or main merge.
- Status: PROPOSED WORKFLOW REGISTERED; SOURCE FILES NOT VERIFIED; RIGHTS/AUTHORIZATION GATE BLOCKED; no extraction or enhancement started.


## User rights confirmation — source-frame enhancement authorized (2026-12-13)
- User explicitly confirms they have the rights to use the supplied Short's frames and to change/derive them for a new video. Treat this as the user's authorization for this project; do not re-ask the same rights question.
- Approved direction: use the original 24 source frames as the visual base; preserve each frame's composition/framing; apply restrained enhancement only (quality/clarity, lighting/colour balance, subtle depth or controlled motion where it does not redesign the scene); use Blender for image/scene enhancement where it adds value and HyperFrames/GSAP for timing/composition; assemble the enhanced raw assets into the review MP4.
- Do not invent replacement scene compositions. No new character, prop, camera angle, layout or visual beat unless it is already present in the corresponding source frame or required for a minimal technical repair.
- IMPORTANT INVENTORY GATE: the repository/task history still contains no verified 24-frame archive, file paths, timestamps-to-files mapping, dimensions or SHA-256 list. The user's rights confirmation does not prove the image files are present. First locate/recover the actual source frames or extract them from the supplied URL into a temporary, non-public workflow workspace; verify exactly 24 assets and record timestamp, dimensions and SHA-256 before enhancement.
- Run a single representative-frame test first. Compare source vs enhanced side by side; preserve composition and subject placement. Only after this test passes, process the remaining 23 frames, create a contact sheet, and assemble. Keep original frames unchanged and retain both source/enhanced checksums in the manifest.
- Free-first; no paid API/service, new credentials, public publishing or main merge. Do not commit copyrighted/source media into the public repository; use ephemeral workflow workspace/artifacts with short retention only if repository visibility and access controls are suitable. If safe handling cannot be established, stop and report the blocker rather than uploading source frames publicly.
- REGISTER status: RIGHTS CONFIRMED BY USER; SOURCE ASSET INVENTORY STILL UNVERIFIED; implementation may begin only after safe source retrieval and 24-file verification. No claim that enhancement or final video is complete.


## Source asset inventory verification — 2026-12-13
- Inspected the complete recursive Git tree for branch `feat/motion-engine-phone-safety-20261213`; no 24-frame image set, source-frame archive, or image assets were found under the phone-safety project. Verified present files are only `motion-film/phone-safety/index.html`, `scene-plan.json`, `validate_plan.py`, and the workflow; these are code/plan files, not the original 24 frames.
- The 24 scene intervals in prior analysis are not a substitute for original image files. No source image was extracted in this step, and no enhancement/render was started.
- Next required input: provide the 24 original frames as a ZIP or upload the frame files in chat. Then inventory count/dimensions/checksums, run one-frame Blender/HyperFrames enhancement test, visually compare, and only then batch the remaining 23.
- Status: RIGHTS CONFIRMED; SOURCE ASSETS NOT PRESENT/NOT RECOVERED; IMPLEMENTATION BLOCKED ON SOURCE FILES. This is a verified blocker, not a creative or renderer failure.


## 2026-12-13 — User confirms Three.js + GSAP in source-frame enhancement
- User explicitly adds Three.js and GSAP to the source-frame-first enhancement brief.
- Preserve all 24 source-frame compositions and subject/camera placement. No newly invented scene compositions.
- Blender: restrained per-frame asset enhancement only where measurable (lighting, material/depth polish, cleanup, subtle 2.5D layer separation); do not distort or replace source content.
- Three.js: add controlled depth/parallax or camera treatment only where the source frame supports it; preserve composition and avoid introducing new objects/visual story elements.
- GSAP: deterministic timelines for subtle motion, transitions, and typography/overlay timing in HyperFrames; avoid excessive motion.
- HyperFrames: final scene timing/composition and assembly from the verified enhanced source assets. Keep FFmpeg/FFprobe for encode and technical QC.
- Gate order: verify 24 source files and record dimensions/SHA-256 → enhance one frame → compare original/enhanced with user-facing evidence → only then batch remaining frames → assemble silent review MP4 → technical + human visual QC.
- Existing source-asset blocker remains: no 24-frame archive or verified extracted files found in the repository. Do not start batch processing until source ZIP/files are provided or recovered.
- Status: THREE.JS + GSAP REQUIREMENT REGISTERED; IMPLEMENTATION PENDING; SOURCE FILES BLOCKING.


## 2026-12-13 — Sleep with phone Release source located; production plan revised (REGISTER FIRST)
- Located the user's uploaded source in GitHub Release tag `Sleep-with-phone`: `vidssave.com.Sleeping.With.Your.Phone.Under.Your.Pillow_.Here.s.What.Happens._.Science.Facts.720P.mp4`.
- Release URL: https://github.com/sanskaroot/root-media-cloud/releases/tag/Sleep-with-phone ; direct asset URL: https://github.com/sanskaroot/root-media-cloud/releases/download/Sleep-with-phone/vidssave.com.Sleeping.With.Your.Phone.Under.Your.Pillow_.Here.s.What.Happens._.Science.Facts.720P.mp4
- GitHub release asset ID: 874863325; size 11,254,208 bytes; content type video/mp4; GitHub-reported SHA-256 `2b3d1d72dd40554ea3d54ecd58f26ad148829fd99a1c97c12bda2a1675aa9f87`.
- This is the authoritative source asset; do not ask the user to upload the ZIP again. Prior claim that source assets were missing is superseded for this MP4, but the 24 image files still need to be extracted and inventoried from this video.
- Updated production direction: use the actual video as the source, align scene cuts to the registered Hindi script/24-beat plan, extract source intervals and keyframes, then create a visibly enhanced 3D treatment while preserving each beat's original intent. Use Blender for depth/geometry/lighting/3D scene conversion where it can preserve the shot; Three.js for genuine real-time 3D camera/object/depth scenes; GSAP for timed camera, scene and Hindi typography animation; HyperFrames for final deterministic composition; FFmpeg/FFprobe for segmentation, encode and QC.
- Before any batch conversion: fetch the release asset on a hosted runner into ephemeral workspace (never commit MP4/frames to public Git); verify downloaded SHA-256 against the release digest; probe duration, dimensions, frame rate, audio streams; compare transcript/script to video and create timestamped scene manifest. Extract all source intervals/keyframes and record timestamps, dimensions, hashes.
- Build one representative 3D shot first and compare original vs enhanced; preserve core composition, character/subject identity, action and story continuity. User explicitly wants a strong 3D visual upgrade, so a simple text-only/flat SVG remake or nominal Three.js dependency is insufficient. Do not falsely label 2.5D parallax as full 3D conversion; report per-scene technique accurately.
- After one-shot review gate, process all script-aligned scenes, assemble a silent review MP4 (unless a separately authorized audio track is explicitly selected), inspect full video/contact sheet, run technical and human visual QC, then commit code/register and report evidence.
- Source video itself is currently in a public GitHub Release. Do not increase exposure by copying it or extracted frames into public Git history or another public artifact. No public publishing of derivative output.
- Cost/security boundaries unchanged: free-first, no paid APIs/services/runners, no new credentials, no public publish, no main merge, no destructive cleanup. One sequential hosted runner unless benchmark evidence and approval justify otherwise.
- Status: SOURCE FOUND / RELEASE METADATA VERIFIED; actual binary download, FFprobe inspection, script-to-shot alignment, extraction, 3D implementation and render remain pending. Do not claim video inspected or processed until runner evidence exists.


## Source ingest workflow added — 2026-12-13
- Added `.github/workflows/sleep-with-phone-source-ingest.yml` in commit `ee3c107f85d47d69c0b36004d08c0aad78eb8883`.
- Workflow downloads the exact release asset on ubuntu-latest, verifies the published SHA-256, runs FFprobe, extracts one midpoint keyframe per registered scene (24 total), and builds a 4x6 contact sheet plus timestamp manifest. Source MP4 and individual frame files remain in ephemeral runner workspace; only contact sheet, manifest, probe and integrity report are uploaded with 1-day retention.
- Workflow is visible/active in GitHub Actions (workflow ID 452347400). No run was returned for the workflow commit; current Actions connection exposes read-only workflow/run access and no workflow-dispatch action. Do not claim the workflow ran, source was downloaded, or keyframes were extracted.
- Next gate: run the workflow from its GitHub Actions page, inspect the resulting contact sheet and source probe, then register/build the one-scene Blender + Three.js + GSAP + HyperFrames 3D proof. Full 24-scene render remains pending.
- Status: REGISTERED + INGEST WORKFLOW COMMITTED; execution/visual inspection/3D proof/render BLOCKED pending workflow run.


## Source ingest executed successfully — 2026-12-13
- The workflow was automatically triggered by the push commit (no manual dispatch needed): run ID `49119623747`, run number 1, conclusion SUCCESS; job `ingest-and-inspect` completed all 7 steps successfully.
- Run URL: https://github.com/sanskaroot/root-media-cloud/actions/runs/49119623747
- Verified source download: 11,254,208 bytes; actual SHA-256 exactly matches release digest `2b3d1d72dd40554ea3d54ecd58f26ad148829fd99a1c97c12bda2a1675aa9f87`.
- FFprobe evidence: duration 85.786 seconds; video 720x1280; avg frame rate 30000/1001; SOURCE_PROBE=PASS.
- Extracted exactly 24 midpoint keyframes from registered 24-scene plan; log: `EXTRACTED 24 midpoint frames`; scene count assertions PASS.
- Artifact `sleep-with-phone-source-inspection`, ID `16678317323`, size 448,931 bytes, retention 1 day; includes scene contact sheet, keyframe timestamp manifest, ffprobe JSON and source integrity report. Artifact SHA-256 `96b7f78e543e42e1c2bb7800cebbdcbc24fe3224ef2efa3f6adc339b6beba84a`.
- Important: this run only verifies source and extracts representative midpoint frames. It does NOT yet produce any Blender/Three.js 3D treatment or final video. Next gate is visual inspection of the contact sheet + script/scene alignment, then one-shot 3D proof.
- Status: SOURCE INGEST + 24 KEYFRAME EXTRACTION = GREEN (technical evidence); VISUAL REVIEW + 3D PROOF + FULL VIDEO = PENDING.


## Contact sheet visually inspected — 2026-12-13
- Downloaded artifact `16678317323` and opened `scene-contact-sheet.jpg`; confirmed 24 portrait 720x1280 keyframes are present in the intended chronological sequence.
- Visual scan confirms the source has scene variety (sleeping person/phone, doctor, RF/radiation explainer, SAR graphics, charging/heat warnings, bedtime tips and closing frame). It also reveals repeated/near-identical keyframes in at least scene-01/02 and scene-09/10; midpoint-only extraction is a review aid, not yet precise scene-boundary detection. Do not blindly render every midpoint as a unique shot.
- Some source graphics already have stylized 3D-like artwork, but this is not proof of real 3D scene reconstruction. The next implementation must add measurable depth/geometry/camera movement to selected shots and preserve original content; no claim of completed 3D yet.
- Review artifact remains available at https://github.com/sanskaroot/root-media-cloud/actions/runs/49119623747/artifacts/16678317323 (expires 2026-12-14 14:09 UTC).
- Status: SOURCE + FRAME INVENTORY GREEN; visual review preliminary; exact cuts, 3D scene work, GSAP animation, HyperFrames final assembly and final QC remain pending.


## User direction clarified — fast 2D/2.5D pipeline (supersedes full-3D interpretation) — 2026-12-13
- User clarified that “3D video” means use 2D + 2.5D techniques to improve visuals quickly; NOT full 3D modeling or full scene reconstruction.
- Primary target: fast, polished explainer using source-video scene timing and registered Hindi script. Use 2D source/keyframe layers, tasteful depth separation/parallax, subtle camera push/pan, shadows/light/glow, kinetic Hindi typography, clean transitions and occasional 2.5D dimensional accents.
- GSAP controls deterministic timing, typography and camera/parallax animation. Three.js is optional/lightweight for selected depth/camera scenes only; do not force a heavy WebGL scene into every shot. Blender only for a selected hero asset or still if it materially improves quality without slowing the pipeline. HyperFrames remains the composition/assembly path; FFmpeg handles fast encode, transitions and QC.
- Prefer reuse of existing scene-plan and source keyframes; do not rebuild all 24 scenes from scratch. Refine actual cut points and merge near-identical adjacent beats where script timing permits. Use a fast one-scene proof, then batch the remaining scenes.
- Quality target: clean, premium, readable, lively but restrained; preserve the source story and correct factual wording. Silent review render first; audio only after visual approval.
- This direction supersedes prior wording that implied genuine full-3D conversion. No need for true 3D geometry in every scene.
- Next implementation: inspect/fix existing HyperFrames integration from recorded lint failure; create a short 2.5D proof with source keyframe layers + GSAP camera/text movement; verify visual motion and render speed; then extend to full 85.8s.
- Status: source ingest + 24 keyframes GREEN; creative direction clarified; 2.5D implementation/render pending.


## Fast 2.5D composition + render workflow implemented — 2026-12-13
- Added `motion-film/phone-safety-2p5d/index.html`: source-frame-led portrait composition with 24 script captions, GSAP timeline, per-shot slow push/pan/scale, subtle layered depth treatment, animated text and progress accents. This is a fast 2D/2.5D approach, not full 3D.
- Added `.github/workflows/sleep-with-phone-2p5d-render.yml`: downloads and SHA-verifies source MP4; extracts 24 midpoint stills to composition media folder; generates local scene JSON; installs pinned GSAP 3.14.2 + HyperFrames 0.10.18; lints and renders 720x1280/30fps silent review; FFprobe QC and SHA-256; uploads MP4/evidence with 2-day retention. Source video and extracted frames are runner-local and not committed.
- Workflow commits: composition `55d8c2d199c98803f59119349562e74836ede9ac`; workflow `74252976be5084d2575dbd7613e9f1b1ecff9ed8`; path correction `1b20f1ac15a2822fae2dfcb0c8464941049f67e1`.
- Runs triggered automatically: `49120195150` (pre-path-fix version) and `49120210403` (path-corrected version, pending at registration time). Inspect the latest run before claiming render success.
- Implementation intentionally does not force Blender/Three.js into every shot; GSAP + HyperFrames + 2.5D image treatment is the speed-first core. Three.js/Blender remain optional for only those hero shots where value is clear.
- Status: 2.5D composition + workflow IMPLEMENTED; render result pending. Final visual QC is separate from technical QC.


## First 2.5D lint failure and correction — 2026-12-13
- Run `49120210403` failed at HyperFrames lint before rendering. Root causes from job logs: timeline registered as `root` while composition id was `sleep-phone-2p5d`; Noto Sans Devanagari lacked an explicit Google Fonts import. No render artifact was produced.
- Corrected composition in commit `42114706d52a07aac369d57312c43cc819d09382`: timeline registration now matches composition ID and explicit Google Fonts import added.
- Corrected HyperFrames info invocation to run from composition directory in workflow commit `4a848018498f2164c45f66f85f43afa92debf06f`.
- New automatic run observed: `49120484878` (pending at register update). Prior run `49120397615` was still in progress during polling; inspect latest runs to avoid stale-run confusion.
- Current state remains PARTIAL/BLOCKED pending lint + render. Do not claim completion until MP4 artifact and QC are verified.


## User correction — use moving source-video segments, not still frames (2026-12-13; REGISTER FIRST)
- User reviewed the first successful 2.5D render and corrected the core input: extracting 24 midpoint JPGs and animating them is NOT the requested video treatment. Do not use still-image slideshow/keyframe frames as the visual base.
- Required input is the actual moving source footage, cut into scene-aligned video segments. Segment duration must follow the action/beat (typically about 2–6 seconds; variable durations are correct). Preserve motion within each segment.
- Apply the existing enhancements to those moving clips: controlled crop/scale/pan, restrained 2.5D depth/parallax only where feasible, colour/light treatment, clean transitions, and timed Hindi typography. Keep the original moving footage visible behind the treatment; no midpoint JPG substitution.
- Implementation plan: FFmpeg/FFprobe trims exact video intervals from the verified source MP4 into temporary per-scene clips; verify each clip's duration/frame count and continuity; compose/sequence the clips with HyperFrames + GSAP and encode/QC with FFmpeg. Keep source MP4 and derived clips out of public Git history. No still-frame-only fallback.
- Existing scene-plan's 24 entries are timing/visual beats, not a requirement to create 24 image frames. Review actual motion at each boundary and adjust/merge/split cuts as needed; use variable 2–6 second segments based on content rather than fixed equal lengths.
- Run 49120484878 completed SUCCESS and produced artifact 16678817026 (23,649,208 bytes; archive digest sha256:91e6823fb68e608f4305d0d89e46de29f1be40f9ad42ecadef449379432467e3; expires 2026-12-15 14:21 UTC). This proves the still-frame-based 85s render and technical workflow only. It does NOT satisfy the moving-video-segment requirement and is NOT creative acceptance.
- Corrected status: prior still-frame render = technical pipeline evidence only; requested moving-clip edit = NOT IMPLEMENTED. Next: register/implement a clip-based workflow, render silent review, inspect actual moving video, and record technical + creative QC separately.
- User does not need to dispatch workflows manually; commits to the feature branch auto-trigger the render workflow.


## Moving source-video clip implementation committed — 2026-12-13
- Replaced the still-image-only composition with a video-led HyperFrames composition: each scene now contains a real `<video>` clip; HyperFrames owns clip timing/playback; GSAP animates the wrapper/camera treatment and Hindi overlays. No still-image fallback is intended.
- Replaced the old extraction step with FFmpeg segment cutting from the SHA-verified source MP4. The workflow cuts 24 variable-length clips using scene-plan intervals, clamps the final segment to the real 85.786s source duration, applies a restrained colour pass, normalizes to 720x1280/30fps H.264, and records per-clip duration, byte size and SHA-256 in an ephemeral manifest. The source MP4 and clips are not committed to Git.
- Composition commit: `33547f10e2003f7c7c4f6c207a7ec5ad8c624bed`.
- Moving-clip workflow commit: `d27a01ae1e438fea795d5f815861fd6f208be160`.
- Automatic push runs: `49121393735` was triggered by the composition commit before the workflow update landed, so it is an outdated mixed-revision run and is not valid acceptance evidence. Correct workflow run `49121397696` uses the complete workflow commit and is queued behind the earlier run due the concurrency group.
- At registration update time, no moving-clip render artifact/QC exists yet. Await run `49121397696`; do not claim the requested video edit is complete until its MP4 and clip manifest are verified and the output is visually inspected.
- Status: REGISTERED + IMPLEMENTATION COMMITTED; moving-video runtime verification pending; creative acceptance pending.


## First mixed-revision attempt closed; correct moving-clip run active — 2026-12-13
- Run `49121393735` (head `33547f10...`) used the composition commit before the workflow update had landed. It correctly failed closed at render because `scene-clips-data.js` was not generated by that older workflow revision; HyperFrames diagnostics confirmed local HTTP 404 and missing scene data. No valid MP4/artifact was accepted from this stale run.
- Correct complete-revision run `49121397696` (head `d27a01ae1e438fea795d5f815861fd6f208be160`) is now queued/running with the moving-clip extraction step. Await this run for valid evidence.
- Status remains PARTIAL: implementation committed; 24 actual moving MP4 cuts, render, clip-manifest verification and visual QC not yet confirmed.


## Moving-video review run passed — 2026-12-13
- Correct run `49121397696` completed SUCCESS on workflow commit `d27a01ae1e438fea795d5f815861fd6f208be160`.
- Verified all workflow steps: source SHA verification, 24 moving source-video segment cuts, HyperFrames lint, silent render, FFprobe QC and artifact upload all passed.
- Artifact: `sleep-with-phone-moving-clips-review`, ID `16679083733`, 28,301,429 bytes (ZIP), expires 2026-12-15 14:30 UTC. Archive SHA-256: `e2daa346d89bae8c0cb52cc7eeb8d031080de9e44004bdb6b309ee4daa490a80`.
- Render MP4: 85.800s, 720x1280 portrait, 30fps, H.264, yuv420p, 26,252,818 bytes. MP4 SHA-256: `5fba395d4390d4cc9915018fee504843ad48f744450b397f8e2bf0f046393cf9`.
- Scene clip manifest included in artifact; 24 source-video clips. The output is a silent review draft; narration/audio mix, final creative review and final export remain pending user-provided audio.
- Visual spot-check of sampled frames confirms source-video imagery is present; sampled overlays need final review for collisions with original embedded English graphics/text. Do not mark final creative acceptance yet.
- User asked for a link and intends to provide audio; request audio upload directly in chat, then align/mix and run final QC.
- Status: TECHNICAL RENDER GREEN; AUDIO/FINAL CREATIVE ACCEPTANCE PARTIAL.


## User production-direction update — audio handoff + smarter typography/motion (2026-12-13; REGISTER FIRST)
- User approved the current moving-video review direction and praised the improvement. This is positive user feedback, not yet final audio-mixed acceptance.
- For upcoming productions, make stronger, purposeful use of **Three.js + GSAP**: Three.js for genuine 3D depth, camera/object movement and layered spatial treatment where it improves the shot; GSAP for coordinated scene timelines, kinetic typography, reveals, transitions and motion. Avoid token usage; use the tools visibly and intelligently, while keeping render deterministic and efficient.
- Typography must be context-aware and composition-led, not locked to the bottom caption strip. Place text at the top, bottom, center or other safe in-frame positions according to the visual beat; use occasional in-scene callouts only when they clarify the message. Maintain safe margins, readable contrast, hierarchy and avoid collisions with source footage/text. Do not put text everywhere merely for decoration.
- Use FFmpeg's suitable filters/effects/motion treatments when they add value (e.g. controlled zoom/pan, fades, xfade, subtle colour/light treatment, audio fades/limiting); choose per scene and preserve clarity. Do not add effects gratuitously.
- User will upload the narration/audio as an asset on the repository's GitHub Releases page. Use the release asset as the audio source after upload; verify the downloaded file and probe it before editing. Keep private audio out of Git history.
- Audio duration may be slightly longer than the current 85.8s silent cut. Measure actual duration and speech boundaries; fit the video timing to the narration where sensible, or apply only a small, natural audio speed adjustment if needed. Preserve pitch and intelligibility; do not force a large speed-up or cut spoken words. If the mismatch is too large, report the measured difference and ask before a major editorial change.
- After audio ingest: register source asset name/release tag/size/SHA, probe metadata, chosen timing strategy, FFmpeg filter chain, final render SHA, A/V sync and loudness/peak QC. Inspect opening/ending and scene transitions; export final MP4 only after technical and visual review.
- Current silent draft remains: run 49121397696, artifact 16679083733, MP4 85.800s / 720x1280 / 30fps / H.264, SHA-256 5fba395d4390d4cc9915018fee504843ad48f744450b397f8e2bf0f046393cf9. It is a silent review draft, not the final audio-mixed video.
- Release upload destination for the user: https://github.com/sanskaroot/root-media-cloud/releases . Do not invent an asset URL/tag until the user has uploaded it and the release metadata is verified.
- Status: USER VISUAL DIRECTION REGISTERED; AUDIO ASSET AWAITING USER RELEASE UPLOAD; FINAL MIX/EXPORT PENDING.


## Audio asset discovered in GitHub Release — 2026-12-13 (REGISTER FIRST)
- User reported uploading the narration under the name “Sleep with phone.m4a”. The actual asset listed in the `Sleep-with-phone` Release is `sleepwithphone.m4a` (lowercase, no spaces), 2,861,745 bytes. Release page: https://github.com/sanskaroot/root-media-cloud/releases/tag/Sleep-with-phone . Direct asset URL: https://github.com/sanskaroot/root-media-cloud/releases/download/Sleep-with-phone/sleepwithphone.m4a .
- The Release currently lists this M4A and the verified source MP4. Do not claim the asset has been downloaded, probed, listened to or checksum-verified until those operations complete.
- Planned processing: download to ephemeral workspace; compute SHA-256; FFprobe audio codec/duration/sample rate/channels; compare speech duration to silent draft 85.800s. Preserve the full narration. If video needs extension/retiming, use scene-aware timing rather than truncating speech. If only a small audio speed adjustment is needed, use pitch-preserving atempo and document exact factor; avoid unintelligible speed-up.
- Mix with FFmpeg using suitable audio fades/level control/limiting and scene-appropriate video transitions/effects only where helpful. Check integrated loudness/true peak where tools allow, A/V start/end alignment, opening/closing, visual transitions and Hindi text collisions. Final export only after checks.
- User has explicitly authorized use of the Release audio and asks for final audio-video match. Audio is on a public Release; keep it out of Git source history.
- Status at registration: RELEASE ASSET LOCATED; binary download/probe/mix/render/QC pending.


## Audio-mix workflow plan — registered before implementation — 2026-12-13
- Implement the final narration render in the existing GitHub Actions moving-clip workflow; keep the Release M4A external to Git and download only from the fixed approved URL. Verify source-video SHA and calculate/log narration SHA at runtime.
- Probe actual M4A duration/codec/sample rate/channels before choosing timing. Render the 24 moving clips with existing HyperFrames/GSAP composition, then final-encode with FFmpeg: voice normalization/level control, short clean fades, AAC 192 kb/s/48 kHz, H.264 CRF18, yuv420p, 720x1280/30fps, faststart.
- Match complete narration to the video timeline. If narration is modestly longer, use pitch-preserving `atempo` to fit; if modestly shorter, gently retime video with `setpts`. Hard stop if required timing correction exceeds 12%; never truncate spoken content or apply an aggressive speed change. Record exact ratio and durations.
- Apply only restrained FFmpeg picture finishing (subtle contrast/saturation/sharpening and short opening/closing fades) on top of existing GSAP motion; do not stack gratuitous effects or introduce distracting motion.
- QC: verify full audio stream present, final duration, 720x1280, 30fps, H.264/AAC, audio 48kHz, A/V start/end alignment, loudness/true peak where measurable, non-empty output, SHA-256; extract opening/mid/end frames and listen/inspect if possible. Artifact includes final MP4 and reports, short retention.
- Workflow commit will auto-trigger the feature-branch render; user is not asked to dispatch manually. No public commit of audio or source media, no paid services, no main merge/publish.
- Status: PLAN REGISTERED; workflow implementation pending.


## Final narration workflow implementation committed — 2026-12-13
- Updated `.github/workflows/sleep-with-phone-2p5d-render.yml` to download the verified Release path `sleepwithphone.m4a`, compute audio SHA-256, FFprobe the narration, render the 24 moving-video clips through HyperFrames/GSAP, then master with FFmpeg using pitch-preserving `atempo` only when narration is longer, or video `setpts` when narration is shorter. The correction is limited to 12%; larger mismatch fails closed.
- FFmpeg master includes controlled picture finishing (contrast/saturation, restrained unsharp, short video fades), voice loudness normalization (`-16 LUFS` target / `-1.5 dBTP` ceiling), short audio fades, H.264 CRF18 and AAC 192k/48kHz. QC checks portrait resolution, 30fps, codecs, audio presence/sample rate, duration alignment and SHA; review frames and reports are artifacts. No source/audio committed to Git.
- Implementation commit `73e23bbe83274aab89eb5b39a1777d1150060b00`; timing correction + safe dynamic frame extraction commit `06ba6c77a0179019d1c495e0306aa2651c151902`.
- Automatic workflow run `49123193659` (commit `73e23bb`) started; corrected run `49123211802` (commit `06ba6c7`) queued behind it due single-run concurrency. Await corrected run as final evidence; first run is not final acceptance.
- Status: WORKFLOW IMPLEMENTED; runtime render/audio probe/final QC/visual inspection pending.

## User correction — reuse completed video; audio-only finalization (2026-12-13)
- User clarified that the silent moving-video MP4 is already the finished visual. Do NOT cut/rebuild 24 scenes, rerun HyperFrames, GSAP, Three.js, or recreate any visuals for this task.
- Reuse existing verified artifact from run 49121397696, artifact 16679083733: renders/sleep-with-phone-moving-clips-review.mp4 (85.800s, 720x1280, 30fps, H.264; MP4 SHA-256 5fba395d4390d4cc9915018fee504843ad48f744450b397f8e2bf0f046393cf9).
- Exact Release audio asset: sleepwithphone.m4a, tag Sleep-with-phone, 2,861,745 bytes. Run 49123193659 downloaded it successfully and recorded SHA-256 dfeb0b50747077e3853f29f5643cf723e54dbd1c39dbb4fad370e7381af2faf4.
- Measured audio/video ratio from FFprobe in run 49123193659: audio is 1.3785x the 85.786s visual duration (about 118.25s); this is not a small mismatch. The first audio-mix attempt correctly failed closed because speeding narration by 37.85% would violate the user's natural-voice preference. Do not cut narration or speed it up by that amount.
- New exact scope: download/reuse the prior artifact and Release audio, then use FFmpeg only to mux/encode the existing picture with the complete narration. No visual regeneration. Preserve full speech; align full runtime with a measured pitch-neutral video retime only if required, and document the resulting playback-speed change honestly. Do not introduce freeze-frame padding without recording it as a compromise.
- Run 49123211802 is an obsolete duplicate full visual render started before this correction; it is not the intended final workflow. Current corrected implementation must replace its scope with artifact reuse.
- Acceptance: final MP4 contains the existing visual and complete narration; FFprobe verifies video/audio streams, duration and codecs; SHA-256 recorded; no new scene render. Visual creative acceptance remains separate from technical QC.
- STATUS: PARTIAL — source video artifact and narration verified/downloaded by workflow; final audio-only assembly pending. BLOCKER: audio is ~38% longer than visual; choose/document a non-destructive timing treatment, never truncate speech.

## Final narration attachment completed — 2026-12-13
- Corrected workflow commit: 37e9d8f1b402773862a7fe296f5183841c1d92e2.
- Successful run: 49123883311 — https://github.com/sanskaroot/root-media-cloud/actions/runs/49123883311.
- Reused the exact existing silent video from run 49121397696 / artifact 16679083733; no HyperFrames, GSAP, Three.js, scene cutting or visual regeneration was run in this finalization.
- Downloaded Release narration asset sleepwithphone.m4a; audio SHA-256 dfeb0b50747077e3853f29f5643cf723e54dbd1c39dbb4fad370e7381af2faf4.
- FFprobe measured original video 85.800s and narration 118.272s. Entire narration preserved at normal speed (atempo 1.0); video was retimed by setpts factor 1.37846154 (video playback rate about 72.5% of original) so the full narration fits without cutting or speeding the voice. This is a substantial 27.5% slower visual playback; disclose it, do not call the mismatch minor.
- FFmpeg output: 118.272s, 720x1280 portrait, 30fps, H.264/yuv420p, AAC 192kbps/48kHz; volume detect mean -19.0dB, max -1.6dB.
- Final MP4 SHA-256: 45c35bb854667564e81ae0c2a5b7e3790e823c6ba41d6693a3cd0e478a0d5eeb.
- All final technical checks PASS: full narration duration, portrait profile, H.264, 30fps, AAC, 48kHz, audio starts at zero, visual reuse asserted. Artifact ID 16679934323, 42,932,095-byte ZIP, expires 2026-12-15 14:51 UTC.
- Final MP4 local delivery path: /mnt/data/phone_final_delivery/renders/sleep-with-phone-final.mp4.
- Visual sample frames were inspected; this task intentionally preserved the existing approved visual sequence. Creative acceptance of any source-text/overlay collisions is not newly claimed.
- STATUS: TECHNICAL FINALIZATION GREEN; CREATIVE REVIEW remains as previously recorded / user-directed existing cut. BLOCKERS: none for requested audio attachment.


## End-to-end production retrospective — user-approved process record (2026-12-13)

### 1) Brief, source assets and creative direction
- Project: Sanskaroot Kids — “Sleep With Phone” short-form educational video.
- User supplied the source video through GitHub Release Sleep-with-phone. Source asset: vidssave.com.Sleeping.With.Your.Phone.Under_Your_Pillow_.Here.s.What.Happens._.Science.Facts.720P.mp4; source SHA-256 2b3d1d72dd40554ea3d54ecd58f26ad148829fd99a1c97c12bda2a1675aa9f87; source duration ~85.7857s; portrait 720x1280; ~29.97fps.
- User supplied narration/audio separately through the same Release. Exact asset: sleepwithphone.m4a (2,861,745 bytes; tag Sleep-with-phone). Audio SHA-256 dfeb0b50747077e3853f29f5643cf723e54dbd1c39dbb4fad370e7381af2faf4.
- Preserve the original story and recognizable source scenes. User explicitly corrected the edit requirement: 24 actual moving video segments, not 24 still images; variable clip lengths approximately 2–6 seconds; retain motion and choose cuts according to scene duration.
- Creative direction: improve the existing footage in a tasteful 2D/2.5D style; use motion and transitions; make typography contextual rather than repetitive bottom-only captions (top/centre/bottom and within a scene when appropriate); use Three.js and GSAP more intelligently/strongly; apply restrained FFmpeg picture/audio finishing.
- User praised improvements to text/background handling and 3D feel in earlier review, and asked for better colour combinations and more realistic visual polish. This is recorded as creative feedback for future projects, not as a claim that every visual issue was eliminated in this delivery.

### 2) Moving-video edit and silent review master
- The edit was assembled as 24 moving clips from the source video, not a slideshow of still frames.
- Silent moving-video review master: sleep-with-phone-moving-clips-review.mp4.
- Verified metadata: 85.800s, 720x1280 portrait, 30fps, H.264, yuv420p; size 26,252,818 bytes.
- SHA-256: 5fba395d4390d4cc9915018fee504843ad48f744450b397f8e2bf0f046393cf9.
- Initial successful render run 49121397696; artifact 16679083733 (archive 28,301,429 bytes; archive SHA-256 e2daa346d89bae8c0cb52cc7eeb8d031080de9e44004bdb6b309ee4daa490a80).
- The silent review master was the completed visual version the user explicitly asked us to reuse for final audio attachment. Do not reinterpret the finalization request as permission to recreate the 24 scenes.

### 3) Audio discovery, timing diagnosis and corrected scope
- Release audio was located and downloaded by the workflow. FFprobe measured narration at 118.272s against the existing picture at 85.800s.
- First proposed approach attempted a small, capped pitch-preserving narration speed correction. The measured mismatch was far beyond the 12% guardrail; the attempt failed closed rather than damaging or truncating the voice.
- User then clarified the exact task: take the already-finished visual MP4, attach the Release audio, and render with FFmpeg. No second scene build, no 24-frame recreation, no unnecessary HyperFrames render.
- Final technical treatment: preserve the complete narration at natural speed (atempo=1.0); retime the existing video only with FFmpeg setpts factor 1.3784615385, so the complete 118.272s narration fits. This makes the picture play at about 72.5% of its original speed (approximately 27.5% slower). This substantial visual slowdown is an explicit trade-off, not a minor adjustment.
- The finalization workflow reused the prior artifact and Release audio; it did not regenerate visuals or run HyperFrames/GSAP/Three.js for the final audio-attachment pass.

### 4) FFmpeg mastering and final technical verification
- FFmpeg final picture chain: video-only setpts retime, 30fps output, restrained contrast/saturation adjustment, yuv420p.
- Audio chain: loudness normalization target -16 LUFS, -1.5 dBTP ceiling, LRA 11; short fade-in/fade-out; complete narration retained.
- Encode: H.264, CRF 18, AAC 192kbps, 48kHz, MP4 faststart.
- Final output: sleep-with-phone-final.mp4, duration 118.272s, 720x1280 portrait, 30fps, H.264/yuv420p + AAC 192kbps/48kHz.
- Audio volume evidence: measured mean -19.0dB, maximum -1.6dB.
- Final SHA-256: 45c35bb854667564e81ae0c2a5b7e3790e823c6ba41d6693a3cd0e478a0d5eeb.
- FFprobe/QC PASS: full narration duration retained; portrait dimensions correct; H.264; 30fps; AAC; 48kHz; audio begins at zero; existing visual source reused. Finalization run 49123883311; workflow commit 37e9d8f1b402773862a7fe296f5183841c1d92e2; artifact 16679934323 (42,932,095-byte ZIP; artifact SHA-256 dd417f05de52ec9886214c8bfbb0441b09592b70f07f44c4592cbc12b97f5c09; expires 2026-12-15 14:51 UTC).
- Final deliverable copied to /mnt/data/phone_final_delivery/renders/sleep-with-phone-final.mp4.
- User reviewed the final result and explicitly praised it: “बहुत बढ़िया… अच्छा वीडियो बनाया हो।”

### 5) Feedback, process corrections and reusable rules for next projects
- Keep the pipeline simple when the visual is already approved: reuse the finished MP4, attach user-provided audio with FFmpeg, render, probe, hash, deliver.
- Do not regenerate scene cuts or still frames after the user says the final visual already exists.
- Before choosing an A/V timing fix, measure both durations. Preserve all spoken content. Never silently accelerate narration by a large factor or truncate speech. If video retiming is substantial, state the playback-rate change plainly.
- User expects actual motion footage rather than a still-image sequence, purposeful scene-specific typography, better colour grading, meaningful 2D/2.5D/3D motion, and clean audio/video finishing.
- Register-first discipline remains mandatory: record brief, assets, decisions, changes, evidence and status in the task register and root REGISTER.md; then implement; verify; commit; report.
- Source video and audio were fetched from Release assets and were not added to Git history. No paid service was used. No main-branch merge or public publishing was performed.
- Scope boundary: technical QC is GREEN for the final render. The user's positive review confirms satisfaction with the delivered video. The final pass reused the already-produced visuals; it did not independently re-audit every scene's typography/creative details.
- STATUS: USER REVIEW POSITIVE; FINAL VIDEO DELIVERED; TECHNICAL QC PASS; PROCESS RETROSPECTIVE REGISTERED.
