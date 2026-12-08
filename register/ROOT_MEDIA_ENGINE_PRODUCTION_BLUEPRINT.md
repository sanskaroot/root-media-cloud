# ROOT Media Engine — Production System Blueprint (Cloud Register)

**Status:** REGISTERED — master implementation blueprint; staged work only  
**Date:** 2026-12-08  
**Repository of record:** `sanskaroot/root-media-cloud`  
**Register file:** `REGISTER.md`  
**Blueprint:** `register/ROOT_MEDIA_ENGINE_PRODUCTION_BLUEPRINT.md`  
**Branch:** `register/rme-production-engine-blueprint`  
**Operating rule:** **REGISTER FIRST → WORK SECOND → RESULT THIRD** (Register → Implement → Verify → Commit → Report)

> Repository-boundary clarification: this blueprint is intentionally recorded in the requested `root-media-cloud` Git register. It is a production strategy and cloud-side test plan for the ROOT Media Engine ecosystem. It does not authorize edits to the separate private `root-media-engine` repository or its renderer, workers, assets, credentials, or production manifests. Any private RME implementation must first be separately registered in that repository's own Master Register and explicitly approved.

---

## 1. Product objective and target outcome

Build a reusable Sanskaroot Production House / Production Library that can take an approved story or lesson brief through a repeatable, inspectable production pipeline:

1. Approved brief / script / source recording.
2. Story structure and scene breakdown.
3. Storyboard and shot plan.
4. Reusable characters, backgrounds, props and scene components.
5. Motion graphics, character animation, camera movement and transitions.
6. Human narration / original audio integration when authorized.
7. Optional Hindi speech recognition and caption generation, subject to accuracy acceptance.
8. Sound effects and audio mix.
9. Standardized final encode, mux, probe and technical QC.
10. Human visual/audio review.
11. Deliver a short-retention GitHub Actions artifact for user review; no automatic public publishing.

The system must favor visual storytelling and meaningful motion—not a static slideshow with voice laid over still images. Character poses, facial expression, body movement, camera language, scene transitions, kinetic typography and visual continuity should serve the story.

## 2. Canonical production architecture

### 2.1 Default backbone

- **HyperFrames:** default scene authoring, composition structure, timeline and motion-graphics lane.
- **GSAP:** timeline animation, easing, stagger, text movement and character/prop motion inside HyperFrames. Reuse the already-pinned dependency; do not create a parallel renderer or reinstall unnecessarily.
- **FFmpeg / FFprobe:** mandatory final output backbone for encoding, audio handling/muxing, format probing, black-frame checks, stream/duration checks, frame extraction and technical QC.
- **Blender:** optional, shot-specific 3D lane only when a scene has a concrete 3D requirement that HyperFrames/2D cannot adequately deliver. Render only the selected shot(s), then composite those shots into the normal HyperFrames + FFmpeg flow.
- **whisper.cpp:** candidate Hindi speech-to-text/caption lane; not yet adopted. Test separately before use.
- **Lottie:** optional small vector/icon animation asset format; each runtime and each asset needs a license audit.
- **Manim Community:** later specialist lane for finance/JAIIB equations, charts, ratios, EMI/interest explanations; not a general renderer.
- **Motion Canvas:** contingency only if measured HyperFrames limitations remain after targeted improvements.
- **Remotion:** excluded until current official license, commercial terms and pricing/business classification are reviewed and the user explicitly approves.

### 2.2 Shot selection policy

For each storyboard shot, record:
- Shot ID, story purpose, duration, aspect/resolution and intended viewer focus.
- 2D / HyperFrames decision and why it is sufficient.
- If Blender is proposed: the specific 3D requirement, why HyperFrames cannot meet it, expected visual gain, runner time/RAM/artifact impact, and compositing handoff.
- Narration/audio cue, text/caption cue, transition in/out, and QC evidence needed.

Do not use Blender by default or render an entire project in 3D merely because it is available. A mixed 2D/3D film is allowed; the 3D lane is limited to justified shots.

## 3. Accepted benchmarks and evidence baseline

The following are historical evidence and user-reviewed baselines. They are not to be deleted, overwritten, or silently treated as production-wide proof.

### 3.1 HyperFrames Benchmark v1 — accepted baseline
- Workflow run #47835881618 succeeded.
- HyperFrames CLI 0.10.18; GSAP 3.14.2; Node 22.19; 12 seconds; 1280×720; 24 fps; H.264.
- Render elapsed 7.4 seconds; MP4 SHA-256: `d40f7a20bd8fbd0424644594438cf0c4234333404c0cd80fb3f299e6b0aa0204`.
- User accepted it as a good benchmark. The run's technical motion sample is not a complete artistic-quality certification.

### 3.2 HyperFrames Benchmark v2 — accepted by user
- Workflow run #47968758473 succeeded.
- 15 seconds; 1280×720; 24 fps; H.264/yuv420p; 8/8 automated QC checks; no detected black frames; motion sample passed.
- MP4 SHA-256: `d69007274963fc3833aa6d7083bbffe81b9c44ba8261b07f55fe84617d2f67a1`.
- User reviewed the output and said it was good. It is an accepted synthetic 2D motion-graphics benchmark, not a voice-enabled or long-form production proof.

### 3.3 Blender 3D benchmark — accepted by user
- Workflow run #47852953401 succeeded.
- Blender 5.2.5; 240 frames; 1280×720; 24 fps; 10-second H.264/yuv420p output.
- CPU render took about 17m18s; peak RAM about 433 MB; artifact was about 370.6 MB, mostly extracted PNG frames.
- MP4 SHA-256: `f32a359bb5e3657de55fea218c24c033bd79626ef781c52ec63db6ddbac74ac2`.
- User reviewed and accepted the benchmark. It demonstrates one small cloud CPU 3D shot, not an efficient default for all content.

### 3.4 Existing story production — accepted, artifact cleanup completed
- “काला भालू और हाथी अंकल” was rendered and user reviewed it as acceptable.
- It was a 2D SVG/vector scene video, not a HyperFrames or Blender production.
- The old Actions artifact and the named audio release asset were deleted at the user's explicit request. Do not imply they remain downloadable and do not delete future assets/artifacts without fresh approval.
- This historical result is not a reason to re-render or alter the accepted story.

### 3.5 Artifact inventory policy
- All previously existing Actions artifacts were deleted as explicitly requested; current inventory at cleanup verification was zero.
- Future test artifacts are short-lived and should normally use three-day retention unless a task-specific register entry justifies another duration.
- Do not store generated MP4s or bulky frame dumps in Git history. Keep source, scripts, QC reports and compact evidence in Git; put large render outputs in Actions artifacts.
- Never delete a future artifact, release asset, source recording, accepted video or benchmark without explicit user approval.

## 4. Ordered implementation roadmap

Only one new tool or capability is tested at a time. Each task gets its own register entry, isolated branch, manual test, artifact, QC and review gate.

### Stage 0 — Preserve and reconcile current state
**Purpose:** prevent duplicate or contradictory work.
- Preserve accepted HyperFrames v1/v2 and Blender benchmark source/workflows.
- Inspect the current `main`, open PRs, existing workflow runs and artifact inventory before starting each new task.
- Do not duplicate an already implemented benchmark. Existing PR #18 is the FFmpeg effects benchmark; its merge/run/review state must be checked before any replacement work.
- Open PR #14 records the default HyperFrames + FFmpeg policy; reconcile it during review rather than creating duplicate policy documents.
- Do not assume a previous run's artifact still exists after the user's cleanup.

**Exit gate:** current branch, PR, workflow and artifact states are recorded with URLs and SHAs.

### Stage 1 — FFmpeg built-in effects benchmark (next active test)
**Purpose:** measure useful effects using the runner-provided FFmpeg, with no new package installation.
- Exercise `zoompan` for purposeful camera movement; `xfade` for transitions; `drawtext` and overlays for titles/labels; and controlled layering/compositing.
- Use only synthetic/original test assets; 8–12 seconds; 1280×720; 24 fps; one worker.
- Record exact FFmpeg/FFprobe versions, build configuration/license flags, available filters, command lines, render time, output size, ffprobe JSON, black-frame scan, sample frames, motion/frame-difference evidence, Hindi text-shaping capability and MP4 SHA-256.
- Treat Hindi Devanagari visual correctness as a separate inspection gate; the presence of a shaping option alone is not proof of correct glyph rendering.
- Compare the result with the HyperFrames authoring lane. FFmpeg effects are reusable finishing/compositing tools, not a replacement for HyperFrames as the default scene authoring tool.

**Current linked work:** PR #18 `Add isolated FFmpeg built-in effects benchmark` is open on `feat/ffmpeg-built-in-effects-benchmark`. The code is committed, but runtime is NOT VERIFIED. Review/merge approval and manual workflow dispatch are required before claiming a runtime result. Do not merge it without the user's explicit approval.

**Exit gate:** manual workflow completes; artifact and logs are inspected; QC and Hindi text review are reported separately; user reviews the MP4; only then decide which effects/presets enter the reusable library.

### Stage 2 — Hindi speech recognition and caption feasibility (whisper.cpp)
**Purpose:** evaluate whether locally executable open-source speech recognition can create usable Hindi transcripts and caption timings.
- Read official upstream documentation and current code license; pin exact release/commit and build procedure.
- Audit the speech model/weights license, attribution and redistribution terms independently of the code license.
- Use synthetic speech or a recording explicitly authorized for this isolated test. Do not upload private recordings or user voice assets to the public repository.
- Run CPU-only on a GitHub-hosted runner; no laptop install or heavy laptop inference.
- Compare output against a manually verified reference transcript. Measure word/character accuracy, Hindi punctuation and names, timestamps/word alignment, CPU time, peak RAM, model size, output size and inference duration.
- Inspect caption line length, reading speed, segmentation, safe margins, font shaping and sync.
- Captions remain optional downstream assets. No automatic subtitle burn-in or production adoption until accuracy and visual review pass and the user approves.

**Exit gate:** an accuracy report, sample caption file, timing report, resource report, licenses and user review support an explicit ADOPT / REVISE / REJECT decision.

### Stage 3 — GSAP motion system inside HyperFrames
**Purpose:** turn the accepted benchmark into reusable animation behaviors.
- Reuse the pinned GSAP 3.14.2 dependency unless compatibility evidence requires a reviewed change.
- Build reusable timeline patterns: anticipation, action, settle, idle loops, blink/eye direction, head/torso/limb offsets, foot contact, squash/stretch sparingly, prop movement, camera pan/push and kinetic text.
- Avoid a parallel renderer or duplicate animation runtime.
- Create small isolated compositions for each component and record source, timing, motion evidence and visual review.
- Maintain consistent character identity, proportions, palette and movement across shots.

**Exit gate:** components are reusable, deterministic, visually reviewed and covered by composition lint/render/QC.

### Stage 4 — Lottie asset lane
**Purpose:** test small vector icon/illustration animations for the shared library.
- Verify official runtime/library license.
- Audit each individual animation asset for commercial use, redistribution, attribution and source requirements; runtime license does not grant rights to every animation.
- Prefer newly authored assets or clearly permitted assets.
- Test one small icon animation at a time; measure file size, visual fidelity, compatibility and CPU cost.
- Record asset source, author, license URL/version, attribution and approval with the asset.

**Exit gate:** a tiny sample renders correctly and the exact asset's rights are recorded before it enters the shared library.

### Stage 5 — Manim finance/JAIIB specialist lane
**Purpose:** create clear animated equations, financial charts, ratios, EMI/interest and concept explanations when a real storyboard requires them.
- Defer until a concrete finance/JAIIB scene is selected.
- Audit current official docs/license, pinned version, dependencies, install size and runner compatibility.
- Test one short synthetic equation/chart clip with Hindi labels.
- Measure CPU/RAM, build time, artifact size, text rendering, output quality and SHA.
- Export only selected shots/assets to the HyperFrames + FFmpeg backbone.

**Exit gate:** user-approved sample and evidence demonstrate a unique benefit that HyperFrames alone does not provide.

### Stage 6 — Contingency tools and exclusions
- Motion Canvas: revisit only after a documented HyperFrames limitation remains despite targeted fixes; first audit license, install requirements, TypeScript/Node compatibility and runner cost.
- Remotion: excluded until official current license and commercial/business terms are reviewed and user explicitly approves. Do not install or use before that.
- Do not add parallel tools simply because they are available. Every addition must solve a measured gap.

### Stage 7 — Production Library construction
Build the reusable library incrementally from accepted components, not as one giant untested integration.

Required modules:
1. **Story Engine:** story beats, audience, age/knowledge level, hook, conflict/problem, resolution, moral/learning objective.
2. **Storyboard Engine:** shot list, shot duration, camera framing, transition, narration cue, visual action and on-screen text.
3. **Character System:** canonical SVG/vector/rig assets, identity sheets, expression states, reusable motion primitives and continuity checks.
4. **Background & Prop System:** layered forest/room/classroom/market/finance-chart environments, props, parallax depth and safe reuse/license metadata.
5. **Animation System:** GSAP timelines, idle/action/reaction cycles, anticipation, follow-through, camera motion and scene timing.
6. **Typography System:** Hindi/Devanagari font stack, shaping verification, hierarchy, line breaks, contrast, safe margins and kinetic text.
7. **Caption System:** optional transcript-derived captions, timing, line segmentation, readability and sync; only after Stage 2 approval.
8. **Transition Library:** cuts, fades, wipes, xfade and motivated transitions with duration/preset metadata.
9. **Audio System:** original/authorized human narration, dialogue, ambience, effects, loudness/peak checks, A/V alignment and mux policy.
10. **3D Shot Lane:** Blender-only selected shots with explicit shot justification and render-resource budget.
11. **Final Render Engine:** HyperFrames composition render followed by FFmpeg final encode, mux, probe and QC.
12. **Asset Ledger:** source, creator, license, version, attribution, permitted use, checksum and approval status.
13. **QC & Evidence:** machine-readable report, ffprobe, black-frame scan, audio checks, motion samples, representative frames, SHA and user review record.
14. **Template Catalog:** versioned reusable story/lesson layouts and visual styles with change history.

Every library component must have a small demo, reproducible command/workflow, pinned dependency, license record, technical test, visual review and a documented owner. Do not mark a component production-ready based only on source code or mock tests.

### Stage 8 — End-to-end automation
After the component lanes are proven, connect them through an auditable sequence:

1. Receive approved content brief and identify source rights.
2. Validate script/story structure and duration.
3. Generate scene/shot plan and storyboard.
4. Resolve approved characters, backgrounds, props and fonts from the Asset Ledger.
5. Select 2D HyperFrames by default; justify any Blender 3D shots individually.
6. Build and lint each composition.
7. Render scenes with one worker by default on hosted runner.
8. Integrate authorized human narration and original/authorized sound.
9. Optionally transcribe with whisper.cpp only if Stage 2 is approved.
10. Generate/inspect captions if requested; do not force subtitle burn-in.
11. Assemble and encode with FFmpeg; probe streams, duration, fps, dimensions and A/V sync.
12. Run black-frame, audio peak/clipping, motion, text/font and file-integrity checks.
13. Extract representative frames and preserve compact QC evidence.
14. Upload a short-retention Actions artifact for user review.
15. Wait for user visual/audio approval; record feedback and version.
16. Publish only after a separate explicit publishing authorization. Default is NO AUTO-PUBLISH.

**Automation rule:** a failed gate stops the pipeline; preserve diagnostic logs/artifacts and report the blocker. Never silently fall back to historical, synthetic or substitute user media when the requested source is missing.

## 5. Production output and resource defaults

These are defaults for isolated cloud tests and must be overridden only by a task-specific registered decision:
- Canvas: 1280×720.
- Frame rate: 24 fps for current benchmark continuity.
- Video: H.264, yuv420p; final bitrate/CRF recorded per workflow.
- Audio: AAC where audio is included; preserve original/authorized human narration without changing its meaning or replacing it with synthetic speech unless explicitly approved.
- Worker/concurrency: 1 by default.
- Runner: standard GitHub-hosted Ubuntu; record actual image/tool versions and resource measurements.
- Trigger: manual `workflow_dispatch` only.
- Permissions: least privilege, normally `contents: read`.
- Artifact retention: normally 3 days; do not commit large MP4s/frame sequences to Git.
- Laptop: no heavy render, no Blender render, no new installs or model inference on the user's low-resource laptop.
- Cost: free-first. No paid APIs, services, runners, billing, external storage or new credentials without explicit approval. GitHub free allowance is quota-limited, not unlimited.

## 6. Required register-first task template

Before each implementation, add a dated entry to `REGISTER.md` and a detailed task document under `register/` containing:

1. Task ID/title, date, status, owner/branch and base commit.
2. User request/decision and exact intended outcome.
3. Existing implementation/evidence reused; duplicate-work check.
4. Scope, non-goals and repository boundary.
5. Tool/runtime/version and official documentation/license URLs.
6. Asset/model/font/plugin license review and commercial/redistribution/attribution conditions.
7. Design/architecture and data flow.
8. Exact implementation steps and files/workflows expected to change.
9. Test plan, manual trigger, expected artifact contents and retention.
10. Acceptance criteria with separate code, runtime, visual/audio and user-approval gates.
11. Security and execution boundaries: secrets, permissions, network, uploads, private assets, external services and publishing.
12. Rollback/recovery plan that does not delete or rewrite accepted work.
13. Dependencies/blockers and explicit approvals required.
14. Result section left PENDING until actual evidence exists.

Never start implementation before the register update is committed to the feature branch.

## 7. Implementation and verification protocol

### Before work
- Read `REGISTER.md`, this blueprint, relevant task registers, current workflow source and open PRs.
- Check branch/base SHA, latest commits, changed files, workflow state and existing artifacts.
- Confirm the user-authorized scope; do not infer approval to merge, dispatch, publish, install or delete.
- Verify official docs, version and license for any new tool/model/asset.
- Create a feature branch; do not work directly on `main`.

### During work
- Implement only the registered task; keep PRs small and focused.
- Keep source and evidence reproducible; pin dependencies and avoid unnecessary installs.
- Use synthetic/original assets for public-repository tests.
- Do not place private recordings, scripts, credentials, customer data or proprietary RME/BullRoot assets in this public repository.
- Do not alter accepted benchmarks, finished videos, releases or unrelated workflows.
- No destructive Git operations, force push, reset, branch deletion or main push without explicit approval.

### Verification
- Code review and static checks are necessary but not sufficient.
- Execute the actual manual workflow after the user authorizes the run.
- Inspect logs, artifact contents, ffprobe, QC JSON, SHA, representative frames and media playback where available.
- Keep machine QC separate from human visual/audio review.
- A green GitHub Actions badge alone is not proof of creative quality or production acceptance.
- If no real runtime or user review exists, report PARTIAL/PENDING, not GREEN.

### Commit, merge and report
- Commit only on the feature branch; provide exact commit SHA.
- Open a PR and summarize scope, evidence, exclusions and blockers.
- Merge only with explicit user approval.
- After merge, verify the merge commit and default-branch file/workflow presence.
- Report using the mandatory template below.

## 8. Mandatory result report

Every task report must contain:
- **REGISTER:** file path, branch, register commit and PR.
- **IMPLEMENTED:** exact files and behavior changed.
- **INTEGRATED:** what was connected to the standard pipeline; distinguish from isolated pilot.
- **REUSED:** existing versions, tools, assets or components reused.
- **TEST EVIDENCE:** workflow run URL, job result, logs, artifact name/ID/size/expiry, ffprobe/QC, visual/audio inspection and SHA-256.
- **SECURITY & EXECUTION-BOUNDARY EVIDENCE:** runner, permissions, trigger, secrets/network policy, asset provenance, no private data, no paid services, no publishing.
- **STATUS:** GREEN only when implementation + runtime evidence + required user review pass; PARTIAL when some gates remain; BLOCKED when a required dependency/approval prevents progress.
- **SHA:** feature commit and merge commit, where applicable.
- **BLOCKERS / NEXT ACTION:** exact unresolved item and the single next authorized step.

## 9. Non-negotiable safety and change-control rules

- Chat communication remains text-only; visual/video assets belong in the repository's GitHub workflows/artifacts, not embedded in chat.
- No public release of user recordings, private scripts or proprietary assets.
- No paid APIs/services/runners, billing, external storage, new credentials or secrets without explicit approval.
- No automatic YouTube, social, Telegram or other publishing.
- No destructive cleanup of artifacts, releases, source recordings, accepted videos, branches or repository files without fresh explicit approval.
- No direct changes to the separate private `root-media-engine` or BullRoot repositories under this cloud-register task.
- Preserve HyperFrames + FFmpeg as the default backbone; Blender is optional and shot-specific.
- One tool/capability at a time; each gets official-source/license review and its own isolated test.
- Never call a feature GREEN based only on code, docs, a mock, a lint pass or a successful workflow badge without artifact inspection and required user review.

## 10. Current execution queue and status snapshot — 2026-12-08

| Order | Work item | Current evidence/status | Next gate |
|---|---|---|---|
| 0 | Preserve accepted benchmarks and inspect repo state | HyperFrames v1/v2 and Blender benchmark accepted by user; old Actions artifacts intentionally cleaned | Recheck current inventory before new runs |
| 1 | FFmpeg built-in effects | PR #18 open; code committed; runtime not verified | User review/merge approval, then manual run and artifact review |
| 2 | whisper.cpp Hindi feasibility | Registered in Production Library roadmap; not implemented | Official docs/license/model audit and separate test registration |
| 3 | GSAP reusable motion components | GSAP 3.14.2 already used in HyperFrames; reuse planned | Component-level isolated demos after FFmpeg gate |
| 4 | Lottie icon animation | Planned only | Runtime + individual asset license audit |
| 5 | Manim finance/JAIIB | Deferred | Concrete storyboard need + license/resource audit |
| 6 | Motion Canvas | Contingency only | Measured HyperFrames gap |
| 7 | Remotion | Excluded | Official business/license review + explicit user approval |
| 8 | Production Library modules | Blueprint only | Build incrementally from accepted components |
| 9 | End-to-end automation | Future target | All preceding gates and separate integration registration |

**Current overall status:** **PARTIAL / ROADMAP REGISTERED.** The benchmarks have been tested and user-reviewed, but this blueprint itself does not implement the full Production Library or end-to-end automation. PR #18 remains unmerged/unverified at runtime. No new tool is authorized for adoption merely by this registration.

## 11. Change log

- 2026-12-08: Consolidated the full production strategy, accepted benchmark evidence, tool adoption order, architecture, production library modules, automation flow, resource defaults, licensing, security boundaries, implementation protocol and reporting standard into this master blueprint.
- 2026-12-08: Registered this blueprint in the requested `root-media-cloud` repository. No production workflow, renderer, private RME repository or BullRoot implementation was changed by this registration.
