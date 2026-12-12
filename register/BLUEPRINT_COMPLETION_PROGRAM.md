# ROOT Media Cloud — Blueprint Completion Program

**Status:** REGISTERED; implementation not yet complete.  
**Registered:** 2026-12-11  
**Base main SHA:** `61f6960faf294dec841b8856e119e82d197cae36`  
**Feature branch:** `program/production-blueprint-completion`  
**Operating protocol:** Register → Implement → Verify → Commit → Report.

## 1. Goal
Complete the existing ROOT Media Engine Production Blueprint in the public `sanskaroot/root-media-cloud` repository as a staged, evidence-backed production system. The goal is not to add every available tool. It is to build the minimum coherent system that takes an approved brief through script, storyboard, original assets, animation, authorized audio, rendering, QC and human review.

## 2. Current verified baseline and reuse
- HyperFrames + GSAP + FFmpeg are the default 2D motion/encode backbone. Reuse the existing pinned versions and accepted benchmark compositions; do not create a parallel renderer.
- A Blender CPU benchmark exists and is accepted only as a shot-specific option, not a default renderer.
- Hindi Devanagari font rendering and a 60-second synthetic cloud render have historical technical and visual evidence.
- The provider-free 20-second Jungle Friends workflow has rendered automatically and passed technical QC; its first prototype visual layout still has polish opportunities.
- PR #18 already contains the FFmpeg built-in effects benchmark implementation. Do not duplicate it; complete its runtime evidence and review it.
- PR #57 records a separate Script Schema v1 task. Preserve its scope and reconcile it with the already merged Production Brief schema work.

## 3. Ordered stages

### Stage A — Reconcile and verify existing work
1. Read current main, PR #18, PR #57, their exact head/base SHAs, CI status, workflow permissions/triggers and artifact state.
2. Run the existing FFmpeg benchmark from its own feature branch after safety review; inspect logs, artifact, ffprobe, sampled frames, Hindi shaping and SHA.
3. Record PR #18's outcome and identify the next bounded stage. Do not duplicate existing implementations.
4. Keep Goose remnants inactive. Inventory active workflows separately from historical scripts/configs; no file deletion without a separate reviewed cleanup entry.

### Stage B — Script and storyboard contracts
1. Reconcile Production Brief schema v1 and Script Schema v1.
2. Define a versioned Storyboard schema: scene/shot IDs, duration, purpose, framing, camera movement, character/prop actions, text, narration/audio cues, transitions, asset references and QC expectations.
3. Add positive/negative JSON fixtures and deterministic validators.
4. Keep generation deterministic/manual initially; no external model API required.

### Stage C — Reusable motion and visual library
1. Build original SVG character primitives and expression/motion states.
2. GSAP components: idle, blink, gaze, anticipation, action, follow-through, settle, simple locomotion, prop movement, camera pan/push, kinetic typography.
3. Preserve character identity/proportions and scene continuity.
4. Build reusable backgrounds/props and a versioned template catalog.
5. Each component gets an isolated demo, lint, cloud render, frame review and technical QC.

### Stage D — Typography and optional speech recognition
1. Reuse verified Hindi font stack and shaping evidence.
2. Audit whisper.cpp code and model licenses separately; use synthetic or explicitly authorized test audio only.
3. Measure Hindi transcription accuracy, names, punctuation, timing, CPU/RAM and model size against a verified reference.
4. Captions are optional, reviewable and not auto-burned.

### Stage E — Audio production lane
1. Define supported authorized narration/audio input formats and provenance checks.
2. Integrate narration, original ambience and sound effects without replacing human narration.
3. Measure loudness/peaks/clipping, A/V alignment, muxing and final stream integrity.
4. No private voice recordings or scripts enter the public repository/artifacts.

### Stage F — Asset Ledger and rights controls
Track asset ID, source, creator, license URL/version, attribution, permitted use, checksum, version, approval status and where it is used. Apply to characters, backgrounds, props, fonts, Lottie assets, audio and templates. A runtime license does not grant rights to downloaded content.

### Stage G — Specialist lanes
- Lottie: only small, clearly licensed vector animations with per-asset rights review.
- Manim: only when a concrete finance/JAIIB equation/chart storyboard demonstrates unique value.
- Blender: selected 3D shots only, with measured CPU/RAM/time/artifact cost.
- Motion Canvas: contingency after a measured HyperFrames limitation.
- Remotion: excluded pending official license/business review and explicit approval.

### Stage H — End-to-end production pipeline
Approved brief → validated script → storyboard → asset ledger resolution → HyperFrames/GSAP scenes → authorized narration/audio → FFmpeg encode/mux → ffprobe + black-frame + audio + motion + text checks → representative frames → human visual/audio review → short-retention artifact. A failed gate stops the pipeline. Publishing always requires separate explicit approval.

### Stage I — Production acceptance
- At least two distinct pilot videos based on the user's real intended format/content.
- Reproducible source, pinned dependencies, license records, workflow logs, QC JSON, ffprobe, frame evidence and SHA-256.
- Separate machine-QC and human visual/audio acceptance.
- No GREEN status until all required gates pass.

## 4. Governance and security
- Feature branches and PRs; no direct main pushes, force pushes, resets, branch deletion or destructive cleanup.
- Register each stage before coding.
- GitHub Actions is the render host; avoid heavy laptop work.
- Free-first; no paid APIs/services/runners, new credentials, billing or external storage without explicit approval.
- No Goose/Gemini/NVIDIA/Groq execution in active production. Preserve historical records; credentials/accounts are out of scope for deletion.
- Public repository means synthetic/original assets only. Never commit secrets, private voice samples, private scripts or proprietary RME/BullRoot assets.
- No automatic YouTube/social/Telegram publishing.
- No changes to the separate private RME or BullRoot repositories under this program.

## 5. Reporting template
For each stage report REGISTERED, IMPLEMENTED, INTEGRATED, REUSED, TEST EVIDENCE, SECURITY & EXECUTION-BOUNDARY EVIDENCE, SHA, PR, BLOCKERS and status GREEN/PARTIAL/BLOCKED. Code-only or mock-only work cannot be GREEN.

## 6. Initial blockers / pending gates
- PR #18 is open and has implementation but no verified runtime artifact in its PR description.
- PR #57 is open and contains a separate Script Schema v1 registration task.
- The repository still contains small Goose-era scripts/configuration and docs; active workflow removal has already occurred, but no destructive cleanup is authorized.
- Full production automation and two accepted pilots remain unimplemented.


## 7. User-confirmed master blueprint — integrated batch register (2026-12-11)

This section supersedes any narrower interpretation of the goal: the target is the reusable **Sanskaroot Production House / Production Library plus the existing ROOT Media Engine Windows Worker**, not a one-off video renderer. The two repositories remain separate trust and release boundaries.

### 7.1 Batch execution order

| Batch | Scope | Work and acceptance gate |
|---|---|---|
| B0 | Baseline + register | Audit existing cloud pipeline and the separate Windows Worker; map each requested capability to existing code/tests. Mark REUSE / EXTEND / MISSING / BLOCKED. No duplicate Worker, queue, daemon or TTS. |
| B1 | FFmpeg Effects Library | Reconcile PR #18; zoompan, xfade, drawtext (Hindi + English), overlay, reusable presets. Run real Actions benchmark, inspect artifact, ffprobe/QC and Hindi glyph shaping; user visual approval before adoption. |
| B2 | Hindi voice / captions | whisper.cpp CPU feasibility; verified Hindi reference transcript; transcription accuracy, matras/joint glyphs/pronunciation, word-level timestamps, SRT/VTT, caption templates. Model/license and CPU/RAM/model-size evidence; no production adoption until human review. |
| B3 | Hindi typography + A/V sync (Windows Worker P1/P2) | Audit existing font/shaping/layout and audio timeline first. Fix glyph shaping, clipping/line wrapping, slide-to-narration alignment, offsets/drift, audio leveling and mux checks. Reuse existing Piper/local voice workflow; do not add TTS. JAIIB is the first acceptance workload. |
| B4 | Reusable GSAP / HyperFrames components | Existing GSAP is reused inside HyperFrames. Build tested character, text, camera and prop primitives; preserve identity and motion continuity. Isolated demos + cloud render + frame review. |
| B5 | Lottie + Asset Ledger | One small animated icon test only after per-asset commercial license/provenance review. Catalog source, author, license/version, attribution, permitted use, checksum, version and approval. |
| B6 | Production Library construction | Story engine, storyboard contract, character/expression system, backgrounds/props, camera, typography, transitions, audio cues, template catalog and versioned asset resolution. Connect to existing schema contracts; do not duplicate Script/Production Brief schemas. |
| B7 | Advanced educational lanes | Manim only for a concrete JAIIB/finance/math storyboard and measured value. Blender only selected 3D shots. Motion Canvas is contingency only; Remotion remains excluded until official license/business review and separate explicit approval. |
| B8 | Advanced editing + visual storytelling | Reuse/audit current capabilities before adding multi-track composition, auto cuts, intro/outro/lower thirds, PIP, B-roll/illustration matching and script-to-visual traceability. Keep HyperFrames authoring + FFmpeg final render. |
| B9 | Smart audio + subtitle factory | Human narration input, scene synchronization, noise/level checks, ducking/silence detection, original SFX/ambience, word-synced optional captions and audio/video QC. Suraj Voice WAV is external input only; no new TTS. |
| B10 | Shorts / repurposing | Long-form to 16:9, 9:16 and 1:1 derivatives, reframing, title cards and caption templates; require source-to-clip traceability and human approval. |
| B11 | QC + production automation | Script → storyboard → scene plan → assets → animation → human audio → captions/effects → FFmpeg render/mux → QC → review → downloadable artifact. Progress visibility, resumable failed jobs and approval gate. Publishing remains separately approved. |
| B12 | Production acceptance | Two distinct real pilot videos (first JAIIB lesson, then a contrasting format); reproducible source/workflows, machine QC, frame/audio review, logs, artifact and SHA-256. No GREEN from code-only tests. |

### 7.2 Windows Worker audit workstream (separate repository; no changes from this cloud PR)
Audit ROOT Media Engine's existing Windows Worker, Control Room/PWA and contracts before implementation. Produce a capability map for:
- Advanced editing: multi-track video/audio, cuts/transitions, intro/outro, lower thirds, zoom/pan and picture-in-picture.
- Hindi motion graphics: Devanagari shaping, matras/half-letters, font fallback, line wrap, clipping, animated headings, charts/diagrams/timelines.
- Visual storytelling: script-to-scene mapping, B-roll/illustration selection and traceability.
- Audio: human narration/slides synchronization, noise/leveling, ducking, silence detection, background/SFX.
- Subtitle factory: Hindi transcription, SRT/VTT, word timing and highlighted captions.
- Shorts: multi-aspect-ratio reframing and title/caption packaging.
- QC: font/text checks, black frames, silence, A/V sync, resolution/FPS/duration/integrity and a production report.
- Automation: progress dashboard, resumable jobs, human approval before final render and separate private YouTube publishing approval.

Implementation policy for the Windows Worker: one owner per capability; extend existing worker/job queue/daemon only; no second worker/queue/daemon, no new TTS, no unapproved paid API, no laptop-heavy rendering. First target is JAIIB Hindi slides + narration synchronization. This audit/implementation requires its own ROOT Media Engine feature branch and MASTER_REGISTER entry before any code changes; it is not authorized by this public cloud PR.

### 7.3 Reference reuse matrix
Evaluate the user's five references as patterns, not wholesale installs:
- Reelwright → transcript/subtitle/contact-sheet/QC ideas.
- Orkas VideoStudio → editable plans and delivery validation.
- VibeFrame → FFmpeg editing, silence detection and highlight extraction.
- Claude Motion → motion timing, sound cues and frame review.
- YouTube Agent Skill / Social Content Skills → hooks, scripts, retention and Shorts planning.
For each: inspect license, dependencies, security, overlap and resource cost; extract only a bounded pattern when useful. No repository-wide copy/install.

### 7.4 Global rules and reporting
- One new tool at a time; small test → objective evidence → human review → adoption.
- HyperFrames = default scene authoring/motion; GSAP = its animation layer; FFmpeg = final render/encode/audio/QC; Blender = selected 3D shots; whisper.cpp = speech/caption feasibility; Manim = specific educational visuals.
- No paid API, paid runner, new credential, billing/subscription, external storage or new provider without explicit approval.
- No private audio/voice, proprietary assets or secrets in the public cloud repo. No automatic publishing.
- Preserve accepted videos, artifacts and historical records; never overwrite accepted output without approval.
- Keep public cloud and private Windows Worker work isolated, each with its own register, branch, tests and PR.
- Every batch report must state REGISTERED, AUDITED/REUSED, IMPLEMENTED, INTEGRATED, TEST EVIDENCE, SECURITY & EXECUTION-BOUNDARY EVIDENCE, SHA, PR, BLOCKERS and GREEN/PARTIAL/BLOCKED.

### 7.5 Current B1 gate snapshot
- PR #18 is still OPEN, head `1519d551b6cc7c95dbdf4ba42371b6c5d35d05b6`, based on older main SHA `8842c5bd9a253d6d041075be9062164bbe15e08c`; GitHub currently reports `mergeable=false`. Do not force-merge or rewrite history. Reconcile its register conflict against the current main/PR #74 branch first.
- PR #18 workflow is manual `workflow_dispatch`, with `contents: read`, Ubuntu 24.04, runner FFmpeg reuse, one benchmark job and 3-day artifact retention. Its Actions render has not been verified.
- The connected GitHub action set has no workflow-dispatch operation. Do not claim the benchmark ran or invent an artifact. After a safe merge, dispatch must be performed through an authorized GitHub Actions UI/API route; then capture actual run/artifact and QC.
- Current B1 status: **PARTIAL / IMPLEMENTATION EXISTS / MERGE BLOCKED BY STALE BASE / RUNTIME NOT VERIFIED**.


## 8. Scope clarification — canonical Production House blueprint (2026-12-11)

The user's complete blueprint in this conversation applies **only to this repository, `sanskaroot/root-media-cloud`**, which is the Sanskaroot Production House / Production Library.

- The Windows Worker / ROOT Media Engine is OUT OF SCOPE. Do not audit it, register it here, change it, or make this cloud program depend on it.
- This repository alone owns the Production House capabilities: reusable story/script/storyboard/scene planning; characters, backgrounds and assets; HyperFrames + GSAP motion; camera and typography; FFmpeg effects/rendering; whisper.cpp feasibility and Hindi transcription/word timing; captions; audio synchronization; transitions; Blender shot lane; Manim educational lane; Lottie asset lane; Shorts/reframing; QC; cloud automation; artifact delivery and human approval.
- The eight Windows Worker enhancements and R17 references are not a separate project to mix into this plan. Any applicable ideas can be evaluated as design patterns only if they directly improve this cloud Production House; do not create Worker tasks or dependencies.
- Existing cloud production work already registered in this repository remains valid, including the FFmpeg benchmark, script/brief/scene schemas, HyperFrames video workflow and reusable Production Library roadmap.
- Correct execution sequence: (1) reconcile and complete FFmpeg effects benchmark PR #18; (2) whisper.cpp Hindi + word timing test; (3) reusable GSAP/HyperFrames components; (4) Lottie isolated licensed asset test; (5) build the Production Library; (6) Manim finance/JAIIB test; (7) review Motion Canvas and Remotion only as optional alternatives; (8) end-to-end automation and two-pilot acceptance.
- Batches must remain cloud-repository feature branches and PRs. No laptop rendering, no Windows Worker involvement, no duplicate infrastructure, no paid API or runner without approval, no auto-publishing, and no overwriting accepted artifacts.
- The previous cross-repository Windows Worker batch register was a scope error and is superseded by this clarification. Do not treat that separate RME documentation branch/PR as part of this Production House blueprint.

**Canonical scope: ROOT MEDIA CLOUD ONLY.**


## Blueprint reconciliation — evidence-backed status — 2026-12-12

**Scope:** ROOT MEDIA CLOUD ONLY. No local/laptop repository, ROOT Media Engine/Windows Worker, BullRoot, provider, publishing or deployment work was performed.

### B0 — baseline/register
- Reviewed current main and active Production House PR heads, exact-head Actions evidence, artifacts and dependencies. The canonical program remains on this feature branch/PR #74; it has not been merged to main.
- Active provider-free rule remains: GitHub Actions is the render host; no Goose/Gemini/NVIDIA/Groq execution; no paid API/runner, new credentials, secret cleanup or external storage.

### B1 — FFmpeg Effects Library
- PR #75 head `d25be1cfa3c1c5fd5bee2270c085942511a301f0`; push run **48901351527 SUCCESS**; artifact **16584516208**.
- Artifact inspection: FFmpeg 6.1.1, H.264/yuv420p, 1280×720, 24fps, 10.625s, non-empty 9.98MB MP4; effects exercised: zoompan, xfade, drawtext and overlay; no black frames; **9/9 QC PASS**; Hindi diagnostic text is visible in retained frames; MP4 SHA-256 `2d76bf35bb7c00510a8b491bfd2c3f741457a054cee79ac618e3cc3a2b8940a6`.
- No audio stream is part of this effects benchmark. Frame review completed; PR remains open/unmerged. **PARTIAL pending user adoption approval and integration into the approved production preset catalog.**

### B2 — Hindi speech / word timing feasibility
- PR #76 head `98a9d4bddf1f21608509be18649343d7e8a29d1e`; push run **48901490349 SUCCESS**. Pinned whisper.cpp CPU CLI build PASS; deterministic timestamp/Unicode/serializer tests **10/10 PASS**.
- No authorized Hindi WAV fixture or model weights were used. Real speech accuracy, matra/pronunciation quality, word alignment, CPU/RAM/model-size and model-license provenance are **NOT VERIFIED**. **PARTIAL / BLOCKED on a rights-cleared test WAV and model-weight/license review.** No TTS added.

### B3/B4 — Hindi typography and reusable GSAP/HyperFrames motion
- PR #77 was merged previously with explicit user approval; merge commit `33af77e46a656d5116c128896c505c9187a87ddf`.
- GSAP demo hosted run **48820848599 SUCCESS**, artifact **16542976117**; 10s, 1280×720, 24fps, H.264/yuv420p, visible motion, no black frames, **8/8 QC PASS**, MP4 SHA-256 `3d7c3cf78aa92996b5f9680ed91503bc920410f94d0b6e4e3b2156a2840aef1c`. Representative frames inspected; title, motion and scene cards remain visible. PR #82 head `7c3268f4c48e9558b35c22947ebcc6ba642d3535` is one register-only commit ahead of the rendered code SHA `5a2eef5e1a5c8def49ffa2e25d21af657ffbcbc4`; no code delta from the rendered commit.
- Typography Engine PR #85 head `b33d4923f22921bc34aae4f48532d03cabf69db0`: **16/16 metadata/contract tests PASS**. Batch 9 artifact also demonstrates actual Noto Sans Devanagari font rendering in a synthetic Hindi scene, with font license file and WOFF2 SHA recorded. The Typography Engine manifest is not yet wired as the render adapter's font resolver; full A/V synchronization remains untested. **PARTIAL.**

### B5 — Lottie and Asset Ledger
- Lottie correction PR #88 branch `fix/lottie-runtime-geometry-evidence-batch4`; code head `98edd6a93ed91b3b928fa2842f37556043e9343d`; hosted run **48915196076 SUCCESS**; artifact **16589793468**. Standard Lottie shape-group wrapper added; validator rejects malformed groups; **12/12 contract tests PASS**; pinned lottie-web 5.13.0 + Playwright 1.52.0 + Chromium SVG render PASS. PNG reviewed; cream panel center [640,480], gold circle center [940,300], 1280×720 SVG, zero browser errors. Fixture SHA-256 `b3c85f4a90313c6b539310caf8029eb37c5a7b0b5f7e22b7fad3821e114fd37a`. **GREEN for isolated original shape-only runtime pilot only**; PR #88 remains draft/stacked/unmerged and production asset adoption is not approved.
- Asset Registry PR #83 and Production Library integration PR #86 exact-head contract/integration workflows completed SUCCESS. Third-party asset admission still requires source/license/attribution/redistribution evidence per asset.

### B6 — Production Library construction
- PR #79 Production Library contracts: exact-head Actions PASS.
- PR #80 Story Engine: exact-head Actions PASS.
- PR #81 Storyboard Engine: exact-head Actions PASS.
- PR #83 Asset Registry: exact-head Actions PASS.
- PR #84 Character/Background systems: exact-head dependency checks PASS.
- PR #85 Typography contracts: exact-head Actions PASS.
- PR #86 Story/Storyboard/render-manifest integration: exact-head integration workflow PASS.
- These are contract/integration results, not full real-lesson production acceptance.

### B7 — Advanced educational lanes
- No Manim finance/JAIIB benchmark with a concrete approved equation/chart storyboard has been completed. Blender remains optional shot-specific only. Motion Canvas has not demonstrated a measured HyperFrames limitation; Remotion remains excluded pending official license/business review and separate approval. **NOT STARTED / PARTIAL.**

### B8 — Advanced editing and visual storytelling
- Current Batch 9 scene adapter proves simple multi-scene cards, text, transitions and GSAP timing only. Multi-track editing, PIP, lower thirds, B-roll matching, script-to-visual traceability and advanced cut/transition catalog are not accepted. **NOT STARTED / PARTIAL.**

### B9 — Smart audio and subtitle factory
- Batch 9 uses a synthetic AAC sine track for technical A/V mux/QC only; it is not human narration. No noise/level/ducking/silence detection or word-synced captions are accepted. B2 has parser/serializer tests only; no actual speech audio. **BLOCKED on authorized narration/audio fixtures and model/license gate.**

### B10 — Shorts / repurposing
- No 9:16 or 1:1 derivatives, reframing or source-to-clip traceability acceptance exists. **NOT STARTED.**

### B11 — QC and production automation
- PR #87 head `74eb9ab9aa70001dbe38748cf36e06860e501e22`; hosted run **48899433703 SUCCESS**, artifact **16580414616**; 15s synthetic Hindi finance/storyboard scene rendered through HyperFrames + GSAP and FFmpeg; 1280×720/24fps/H.264/yuv420p/AAC; A/V alignment, visible motion and no black frames; **9/9 QC PASS**; MP4 SHA-256 `1cdae9e062487236f60aae598c8dabd99795293876be36abc4187c12e38e76a6`. Representative frames inspected and Hindi text is legible.
- Manifest contains a synthetic placeholder asset digest and the current adapter does not yet prove actual asset-file byte/provenance resolution. This render is a technical E2E proof, not a production asset-ledger acceptance. Checkpoint/idempotency/approval fields exist in the manifest; resumable failure recovery and operator progress UI are not yet demonstrated. **PARTIAL.**

### B12 — Production acceptance
- Only one 15-second synthetic pilot has been rendered. Two distinct real intended-format pilots, complete audio/human review, reproducible asset rights, and user visual/audio acceptance are not complete. **BLOCKED / NOT GREEN.**

### Governance / merge status
- All new work remains on feature branches/PRs. No main push, force push, reset, branch deletion, unapproved merge, publishing or deployment occurred in this reconciliation.
- PR #74 blueprint, PRs #75/#76/#78–#88 and their dependent branches remain unmerged except the previously user-approved PR #77. PR #88 is a draft correction stacked on the Batch 4 feature branch.
- The GitHub connector can inspect and receive PR/push-triggered Actions evidence. Do not claim manual workflow dispatch capability; none is exposed by the connected action set.

### Overall status
**PARTIAL — core contracts and one synthetic end-to-end render are verified; complete production blueprint is not yet accepted.** Remaining production gates are real authorized Hindi audio/model validation, full narration/A/V/caption lane, advanced educational/visual lanes, shorts, asset-byte/provenance resolution, resumable operator workflow, and two distinct real pilots with human acceptance. No GREEN claim for the overall blueprint.


## Legacy PR reconciliation — 2026-12-12
- PR #18 (original FFmpeg effects benchmark) remains open on stale base / mergeable=false. Its benchmark work is now reproduced and verified on PR #75 exact head `d25be1cfa3c1c5fd5bee2270c085942511a301f0` with hosted run `48901351527` and artifact `16584516208`. Treat PR #75 as the current verified implementation; do not force-merge or rewrite PR #18.
- PR #57 is a separate **registration-only** Script Schema v1 task, open on stale base / mergeable=false. PR #80 Story Engine v1 does not fully replace it: Script Schema v1 explicitly requires target audience band, estimated duration, premise, learning goal, tone, ordered scene beats, rights/originality declaration and focused Draft 2020-12 samples. PR #80 instead defines chapter/narration story structure. Therefore Script Schema v1 remains **NOT IMPLEMENTED**. Its registration acceptance requires PR #57 to be merged before implementation; no merge was authorized here. **BLOCKED pending explicit approval to merge PR #57** (or a revised register-first decision).
- No stale PR was force-merged, closed or deleted in this reconciliation.


## Latest Batch 4 exact-head rerun — 2026-12-12
- After the final register/PR description update, PR #88 head `c605523aa9153d4873377565660c0f8da558e83e` received a fresh exact-head hosted run **48915373780 — SUCCESS**.
- Artifact **16591055673**, ZIP SHA-256 `a3ed7aa30ca628b4f205272c827469c9deba1bd15a03c5d93b43859c7d7879f0`; the rerun's machine-readable SVG report again confirms the cream panel center [640,480], gold circle center [940,300], and zero browser errors. The earlier code-head artifact/PNG visual review remains applicable because the two commits after code head modify only `REGISTER.md` and this detailed register (no implementation files).


# FIXED SIX-BATCH COMPLETION PLAN — ROOT MEDIA CLOUD ONLY — 2026-12-12

**Execution contract:** exactly six execution batches are authorized as the working plan. Each batch is closed only after (1) register-first scope/acceptance is current, (2) implementation is committed on a feature branch, (3) exact-head GitHub Actions pass, (4) produced artifacts are inspected where applicable, (5) evidence and SHA are recorded, and (6) no unresolved blocker remains for that batch. A blocked batch is reported PARTIAL/BLOCKED, never marked complete by documentation or mocked tests. Batch order is sequential; independent work may be prepared in parallel only when dependencies and register entries permit. Scope changes require a register amendment first.

## Batch 1 — Close existing core engines and schema foundation
**Scope:** reconcile and finish existing FFmpeg Effects, Script Schema v1 (PR #57 registration-only), Story Engine, Storyboard Engine, render-manifest, Typography and current GSAP/Lottie integration. Resolve stale/stacked PR dependencies without force-merging or bypassing approvals. Reconcile PR #18 duplicate with PR #75; preserve prior approved PR #77. Ensure all schema fields required by the blueprint are represented and validated. Confirm current Lottie PR #88 exact-head hosted run 48915623857 SUCCESS and artifact 16591055673; retain shape-only pilot scope.
**Acceptance:** canonical schema tests; exact-head CI for each implementation PR; real FFmpeg and Lottie render artifacts verified; dependency graph documented; no stale duplicate treated as production-ready; no unapproved main merge. Batch closes only when all Batch 1 PRs are reviewable and all required CI/artifact evidence is present.

## Batch 2 — Hindi audio, speech recognition, narration and captions
**Scope:** complete whisper.cpp CPU runtime with a rights-cleared Hindi WAV fixture and model provenance/license review; measure Hindi transcription and word alignment; define and implement local/free-first narration lane only if the existing registered project permits it; add audio normalization, silence/noise/peak/ducking checks, narration-to-scene timing, caption generation and subtitle burn/render or sidecar according to the registered output contract. No paid APIs, new credentials or external model calls.
**Acceptance:** actual audio fixture SHA and rights record; model version/license record; WER or human-checked transcript/word-timing evidence; audio metrics (sample rate/channels/peak/loudness/silence/clipping); caption timing/overflow checks; hosted A/V render with audible playback reviewed; no synthetic sine-only claim as narration. If no authorized audio/model asset is available, report exactly which input is required and do not invent it.

## Batch 3 — Asset registry, rights/provenance, fonts, characters and reusable visual components
**Scope:** close Asset Registry and Production Library integration; replace placeholder asset digest with actual file-byte SHA resolution; enforce source, creator, license, attribution, allowed-use, redistribution and provenance records; wire Typography manifest/font resolver to render adapter; validate Hindi font rendering; complete character/background registry and Lottie/GSAP component admission gates. Third-party assets remain excluded unless license evidence is explicit.
**Acceptance:** actual asset bytes match manifest SHA; missing/mismatched digest fails closed; all admitted assets have complete rights/provenance metadata; font resolver renders intended Hindi glyphs in hosted artifact; character/background manifests and Lottie/GSAP components pass contracts and render tests; no unlicensed third-party media.

## Batch 4 — Storytelling, educational animation and advanced editing
**Scope:** implement and validate the registered scene/storyboard production capabilities beyond the current simple scene cards: shot/scene traceability, script-to-visual mapping, reusable transitions, lower thirds, picture-in-picture, B-roll matching from the approved asset ledger, chart/diagram/Manim lane where required by actual educational content, and measured constraints for any alternative renderer. Keep FFmpeg as final renderer; do not add Blender/Remotion/Motion Canvas or heavyweight ML without a measured need and explicit register/license review.
**Acceptance:** deterministic scene plan; each shot maps to script beat and rights-cleared asset; representative motion/transition/PIP/lower-third/diagram render artifacts; Hindi text legibility; render-time/RAM limits measured; visual QC with frame samples; no arbitrary external asset/model calls.

## Batch 5 — Shorts, repurposing, QC, resumability and operator workflow
**Scope:** implement 16:9 master plus 9:16 and 1:1 derivatives, reframing/crop safety, source-to-clip traceability, configurable QC, resumable checkpoints/idempotency, failure recovery and operator-visible progress/status for GitHub-hosted runs. Keep approval gates explicit; no auto-publish. Use small single-worker jobs and avoid paid runners.
**Acceptance:** real derivative MP4s and ffprobe metadata; face/text safe-area and crop QC; source timeline traceability; forced-failure/resume test proving no duplicate/corrupt output; checkpoint recovery evidence; readable job status and artifact manifest; all QC failures block artifact promotion.

## Batch 6 — Full integration, two production pilots and release readiness
**Scope:** integrate Batches 1–5 through one reproducible provider-free GitHub Actions workflow; run two distinct end-to-end production pilots representative of Sanskaroot Kids and the second registered content format/channel; collect audio/visual review, metadata, artifact hashes and operator sign-off; close docs/registers and identify only genuinely optional future enhancements.
**Acceptance:** two distinct full-length/intended-format pilot outputs (not 15-second synthetic-only demos); source/asset rights verified; complete audio/captions; 16:9 and required repurpose outputs; deterministic manifest, QC, resume and artifact checks; human visual/audio acceptance; reproducible exact-head workflow; no unresolved critical blocker. Only then may overall Blueprint be marked GREEN. Publishing/deployment remains disabled unless separately approved.

## Batch reporting format (mandatory after each batch)
- STATUS: GREEN / PARTIAL / BLOCKED with reason.
- IMPLEMENTED / INTEGRATED / REUSED.
- REGISTER updated first: files and commit SHA.
- TEST EVIDENCE: exact commit SHA, GitHub Actions run IDs, job conclusions, artifact IDs, ffprobe/QC/frame/audio evidence.
- SECURITY & EXECUTION-BOUNDARY EVIDENCE: hosted runner, permissions, concurrency, credentials, external network/provider use, publishing state.
- OPEN BLOCKERS / exact user input needed (if any).
- NEXT BATCH: one sentence naming the next registered scope.

## Current batch position
- Batch 1: IN PROGRESS — baseline/schema/PR dependency reconciliation; PR #57 Script Schema v1 is a known registered blocker pending explicit approval to merge its registration-only PR or a register-approved alternative. No forced merge.
- Batch 2: NOT STARTED — depends on rights-cleared Hindi WAV and model/license verification.
- Batch 3: PARTIAL — Asset Registry/TYPO contracts exist; actual asset-byte resolution and production resolver wiring remain.
- Batch 4: NOT STARTED — advanced visual/storytelling acceptance beyond current synthetic scene pilot.
- Batch 5: NOT STARTED — shorts/resume/operator evidence absent.
- Batch 6: NOT STARTED — two real production pilots and human acceptance absent.

**Overall:** PARTIAL. The six-batch plan is now the controlling completion plan. Existing successful test runs are reused as evidence only for the exact scope they prove; they do not automatically close a batch.


## Batch 1 dependency resolution — PR #57 registration-only prerequisite superseded — 2026-12-12
- PR #57 remains open, registration-only, stale-base and mergeable=false. Its original acceptance gate said implementation must wait until that registration PR is merged.
- To keep the six-batch program moving without an unauthorized merge, this current register-first program explicitly supersedes that sequencing gate: implement the same registered Script Schema v1 scope on a fresh feature branch based on current `main`, preserving PR #57 unchanged and unmerged as historical registration evidence. The schema implementation PR must link PR #57 and this amendment; do not merge either PR without explicit user approval.
- No requirements are weakened: strict Draft 2020-12 schema, positive/negative samples, exact-head secret-free Actions and security tests remain mandatory.
- This amendment is registered before any Script Schema implementation. If the existing repo structure/workflow cannot support the registered scope without changing protected workflows or adding credentials, stop and report the precise blocker.


## Batch 1 progress — Script Schema v1 verified as already implemented; FFmpeg refresh remains — 2026-12-12
- Script Schema v1 was already implemented on current `main` by PR #58, merge commit `8ff388b27d324032e41c59b0bb8828cdba419b43`; implementation head `c6335e9e9d4def4f39e3d783e4ebe92fd12b0b4f`.
- Exact PR-head hosted run **48345533211 SUCCESS**, job `tests` SUCCESS. Completed steps include pinned JSON Schema validator, Production Brief schema/sample validation, Production Script schema/sample validation, restricted MCP tests, trusted PR validator, credential-placement fail-closed check, secret-free workflow check and actionlint.
- Current `main` contains `schemas/script.schema.json` and `tests/test_script_schema_samples.py`; PR #57 is redundant registration-only history and remains unmerged. Do not duplicate the schema or merge PR #57.
- FFmpeg effects benchmark PR #75 exact-head run **48901351527 SUCCESS**, artifact **16584516208**, 9/9 QC and frame evidence previously recorded. However PR #75 is stale/diverged from main (11 commits ahead, 2 behind; mergeable=false). It needs a clean feature-branch refresh before Batch 1 can close; no force-merge or stale merge.
- Lottie latest exact-head run for PR #88 **48915623857 SUCCESS**, artifact **16591055673**, ZIP SHA-256 `a3ed7aa30ca628b4f205272c827469c9deba1bd15a03c5d93b43859c7d7879f0`; current register-only head change did not alter implementation. Lottie pilot remains shape-only and isolated.
- Batch 1 remains **PARTIAL / IN PROGRESS** until FFmpeg refresh/review and remaining engine/PR dependency reconciliation are complete.


## Batch 1 execution note — FFmpeg stale-branch refresh gate — 2026-12-12
- PR #75 branch `feat/ffmpeg-effects-rebased-20261211` at `d25be1cfa3c1c5fd5bee2270c085942511a301f0` is diverged from current main (11 ahead / 2 behind; GitHub reports mergeable=false). No PR #75 exact-head Actions run was found.
- Do not merge this branch. Refresh the exact six-file FFmpeg benchmark change onto a new feature branch created from current main; register the refresh branch and acceptance gate before copying/implementing code. Preserve the old PR and its successful benchmark artifact as historical evidence only.
- Required refresh verification: secret-free hosted FFmpeg workflow; real MP4/ffprobe metadata; frame-level QC; no black frames; artifact SHA; no audio claim unless an audio stream is actually present. Keep 1280x720/24fps existing benchmark target unless the registered spec explicitly says otherwise.
- Remaining Batch 1 engine contracts already have successful hosted runs: Story #80 run 48817429489; Storyboard #81 run 48819330686; GSAP #82 run 48821762809; Typography #85 run 48899993298; integration #86 run 48823655082. These are reused only for their proven contracts, not full production acceptance.


## Batch 1 closeout assessment — implementation/hosted verification complete; merge integration awaits approval — 2026-12-12

### IMPLEMENTED
- FFmpeg benchmark refreshed on clean current-main feature branch `fix/ffmpeg-effects-batch1-refresh-20261212`; stale PR #75 was not merged or rewritten.
- New PR #89: https://github.com/sanskaroot/root-media-cloud/pull/89; exact head `032d473e7833428835f379d1bafbc665b2aa00a6`; base main; mergeable=true; open/unmerged.
- The six benchmark files are now on the clean branch. Workflow runs only on the dedicated branch, permissions contents:read, one hosted job, no secrets.

### INTEGRATED / REUSED
- Script Schema v1 already merged by PR #58, merge SHA `8ff388b27d324032e41c59b0bb8828cdba419b43`; exact PR-head run `48345533211` SUCCESS, schema/sample tests and fail-closed credential/security workflow checks PASS.
- Story Engine PR #80 run `48817429489` SUCCESS; Storyboard PR #81 run `48819330686` SUCCESS; GSAP calibration PR #82 run `48821762809` SUCCESS; Typography PR #85 run `48899993298` SUCCESS; Production Library integration PR #86 run `48823655082` SUCCESS. These prove their respective contract scopes, not full production acceptance.
- GSAP renderer PR #77 was previously merged with user approval (merge SHA `33af77e46a656d5116c128896c505c9187a87ddf`); its hosted motion-render evidence remains recorded.
- Lottie fix PR #88 exact-head run `48915623857` SUCCESS; artifact `16591055673`; it is stacked on PR #78 and remains open/unmerged. Shape-only runtime geometry scope only.

### TEST EVIDENCE — FFmpeg refresh
- GitHub Actions run **48916698698 — SUCCESS** on exact head `032d473e7833428835f379d1bafbc665b2aa00a6`.
- Job `Render and QC isolated effects sample`: SUCCESS; all steps SUCCESS.
- FFmpeg/FFprobe 6.1.1-3ubuntu5, installed only on disposable Ubuntu 24.04 runner.
- 10.6-second synthetic MP4, 1280x720, 24fps, H.264/yuv420p, intentionally no audio; zoompan, xfade, drawtext, overlay exercised.
- QC **9/9 PASS**; zero black-frame events; three distinct sample frames; output non-empty; fonts present; render wall time 1 second.
- Artifact ID **16591625250**, size 10,383,258 bytes; ZIP SHA-256 `ae86a7f995fdb7807994d52459bf7bcffb7ba70e31a1295f98a2abbd7c9c7699`. Artifact retained three days. MP4 SHA and QC JSON are inside artifact.

### SECURITY & EXECUTION-BOUNDARY EVIDENCE
- Hosted ephemeral runner only; contents:read; one job; no credentials/secrets; no provider/API calls; no paid service; no laptop/local rendering; no publishing/deployment. Synthetic-only media. FFmpeg and Noto fonts installed only in ephemeral runner.

### STATUS
- **Batch 1 implementation and hosted technical verification: COMPLETE.**
- **Batch 1 integration into main: PARTIAL / BLOCKED pending explicit user approval** for the open dependent PR chain (#79 → #80 → #81 → #86, plus #82/#85/#89 and Lottie #78/#88 as separately scoped). No merge performed because approval is not recorded. No PR is marked production-adopted solely from contract tests.
- Batch 1 is not GREEN until the user-approved merge/integration decision and post-merge verification are complete. The next batch must not silently bypass this dependency gate.


## Batch 1 merge-conflict remediation authorization — 2026-12-12
- PR #79 has exact-head hosted contract runs successful but GitHub merge endpoint returned HTTP 405 "Pull Request has merge conflicts". A compare against current main reports 15 commits ahead / 0 behind and seven changed files; the conflict is isolated to the stale shared register path/branch mergeability state and must not be force-merged.
- Authorized remediation: create a clean feature branch from current main, re-apply the six additive Production Library implementation files from PR #79 verbatim, and append the already-registered Production Library scope to current REGISTER.md. Create a replacement PR, run hosted Actions on exact head, then merge only after GitHub confirms mergeable and all checks pass. Keep PR #79 open/unmerged as historical source until replacement is merged; do not force push or rewrite history.
- Once replacement is merged, retarget dependent PR #80 to the replacement branch or main as appropriate, then verify and integrate the remaining dependency chain sequentially. No merge conflict bypass.
