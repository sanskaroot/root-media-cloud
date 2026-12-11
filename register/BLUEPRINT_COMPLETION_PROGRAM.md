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
