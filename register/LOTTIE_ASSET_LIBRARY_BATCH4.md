# Batch 4 — Lottie Animation Asset Library Compatibility Pilot

**Status:** Clean-mainline refresh; historical isolated runtime pilot verified; new exact-head run pending.  
**Repository:** `sanskaroot/root-media-cloud`  
**Branch:** `feat/lottie-shape-runtime-clean-mainline-20261212`  
**Scope:** ROOT MEDIA CLOUD / Sanskaroot Production House only.

## Purpose
Evaluate Lottie JSON as an optional reusable vector-animation asset format that can be authored/validated independently and later consumed by the existing HyperFrames scene-authoring lane.

## Architecture decision
- HyperFrames remains the scene composition/runtime lane.
- Existing GSAP remains the timeline and camera/scene motion owner.
- FFmpeg remains final render owner.
- Lottie may supply bounded reusable vector assets only; it must not become a parallel renderer or job system.
- Do not add a Lottie player/runtime dependency in this pilot. First establish asset contract, licensing and compatibility evidence.

## Pilot deliverables
1. Original hand-authored shape-only Lottie JSON fixture; no third-party downloaded artwork.
2. Deterministic Node validator for dimensions, frame rate/duration, layer count, shape types, bounded geometry, and absence of external assets, fonts, expressions, scripts or embedded media.
3. Human-readable asset admission/licensing policy.
4. SVG reference preview generated from the same simple visual concept, clearly labelled as a reference preview rather than a Lottie render.
5. GitHub Actions CPU-only validation, one worker, pinned Node, no network installs or external services.
6. Register and PR evidence: test result, fixture SHA-256, dependency/security boundary, blockers.

## License and provenance gate
Lottie is a file format, not a blanket license for animations. Every future third-party asset needs its own source URL, creator, license text/version, commercial-use permission, attribution requirement, redistribution/modification rights and evidence date. Reject assets with unclear or non-commercial terms for production use. This pilot uses original geometry authored in-repository.

## Acceptance gates
- Fixture parses as JSON and conforms to the deliberately supported shape-only subset.
- Validator rejects unsupported/external content and out-of-bounds metadata.
- Node tests cover accepted and rejected cases.
- Reference SVG is legible and its provenance is original; do not claim it was rendered by Lottie.
- Hosted workflow passes when GitHub Actions actually runs.
- No Lottie runtime integration or production adoption until a later real compatibility/render benchmark.

## Boundaries
No paid assets/APIs, new credentials, new TTS, private scripts/audio, publishing, accepted-video replacement, laptop-heavy rendering, parallel renderer, duplicate worker/queue/daemon, ROOT Media Engine/Worker or BullRoot changes. No merge without explicit user approval.

## Reporting
Record IMPLEMENTED / REUSED / INTEGRATED, tests, Actions evidence, fixture hash, license/security review, commit SHA and blockers. Code-only is not GREEN.


## Implementation record — 2026-12-11
- Added original vector-only fixture: `motion-graphics/lottie-asset-library-batch4/original-shape-pilot.json` (two shape layers; 1280×720; 24 fps; 10 seconds; no external assets).
- Added `validate-lottie.js`: strict pilot subset checks dimensions, frame rate, duration, layer bounds/IDs, shape-only layers, supported primitives, no external assets/references and no expressions.
- Added `test-lottie.js`: 10 acceptance/rejection cases.
- Added `reference-preview.svg`, explicitly labelled as a static reference preview and not a Lottie render.
- Added CPU-only GitHub Actions workflow on Ubuntu 24.04, Node 22.19.0, no package installs/network dependencies, one worker; artifact retention 3 days.
- Reused existing HyperFrames/GSAP architecture conceptually; no Lottie runtime dependency was installed or introduced.
- Local verification using Node 22.16.0: validator source syntax PASS, test source syntax PASS, fixture contract PASS, **10/10 rejection/acceptance tests PASS**.
- Hosted Actions run 48786473305: SUCCESS on Ubuntu 24.04 / Node 22.19.0. Fixture validator PASS (1280×720, 24fps, 10s, two shape layers); contract tests 10/10 PASS; SHA-256 capture and evidence artifact upload PASS. Fixture SHA-256: `7b40e4866f9bfdb46107337d05e38c2651bb8ad64fb9df043b10d63206cc2b80`; preview SHA-256: `a25a484dca695a6688e442930769ef0cb69dccc074ccbc4a7c3b16617fbebef4`; artifact ID 16523258806, ZIP SHA-256 `9ec1af2df1ad823271535c079eb951b9ad1f380a92fab922953e9c1e26e0b80c`, expires 2026-12-14. Run: https://github.com/sanskaroot/root-media-cloud/actions/runs/48786473305. Actual Lottie player rendering, HyperFrames runtime integration and visual review remain pending; no production adoption claim.
- Security/license: original in-repository geometry only; empty assets array; no external fonts/images/audio/scripts/expressions, no downloaded asset, no paid API, secrets or private production media.
- Status: **PARTIAL** until hosted workflow and actual Lottie runtime compatibility are independently verified.

 
## Runtime acceptance extension — REGISTERED BEFORE IMPLEMENTATION — 2026-12-12
- Extend the original shape-only fixture pilot with a real browser runtime render using official `airbnb/lottie-web` (MIT) pinned to an exact package version and integrity hash.
- Use a disposable Ubuntu 24.04 hosted runner, one worker, browser-based SVG renderer, and a fixed frame capture at known timestamps; validate rendered SVG nodes/non-empty frame output and compare against known fixture geometry.
- Do not treat the existing hand-authored SVG reference as runtime evidence. Preserve its explicit reference-only label.
- No third-party animation asset; original authored JSON only. No external images/fonts/audio, expressions, scripts, paid API, secrets, or production video.
- Record package version/license, browser version, render logs, frame artifact and SHA-256. No production adoption until visual frame review and user approval.
- Architecture remains Lottie asset input only; HyperFrames + GSAP own scene composition/timeline, FFmpeg owns final encoding.
- **REGISTERED FIRST; runtime implementation verified on historical stacked branch and now reapplied to clean mainline.**


## Runtime harness failure diagnosis and corrective plan — 2026-12-12
- Hosted run `48901514149` failed only at the browser render step after Chromium installation passed. The wait for `window.__renderReady` timed out; evidence upload was skipped.
- Root cause: the harness script contains literal backslash-n characters between JavaScript statements when writing/navigating to `runtime-harness.html`; the browser harness therefore fails to execute correctly and never emits the ready event.
- Corrective implementation: replace those literal sequences with real source newlines, capture page errors, assert the Lottie global exists, and retain a bounded 15-second readiness timeout. Keep the existing pinned lottie-web and Playwright versions, original fixture, CPU-only hosted runner, no private media, no paid APIs and no production video.
- Re-run and inspect PNG/JSON/hash artifact. Actual runtime acceptance remains pending until successful render evidence and visual review.


## Runtime visual inspection — defect confirmed — 2026-12-12
- Latest hosted run `48905178092` completed successfully; artifact `16585266964` inspected locally.
- Runtime report confirms lottie-web `5.13.0`, Chromium SVG renderer, frame 120 / 5 seconds, SVG 1280×720, 8 DOM nodes, and no browser page errors.
- Actual PNG inspection **FAILS visual composition**: both expected objects render clipped/overlapped at the upper-left rather than at fixture coordinates (gold circle expected center [940,300], cream panel expected center [640,480]). This is a real runtime visual defect, not a pass.
- Registered remediation before implementation: instrument the browser harness to capture SVG root attributes, layer/group transform matrices, SVG element bounding boxes, and a serialized SVG snapshot; compare observed object bounds against expected geometry. Determine whether fixture layer transforms or renderer sizing are responsible; fix only the confirmed cause, add fail-closed geometry assertions, rerun hosted Chromium render, and inspect the resulting PNG. Keep original authored geometry, pinned runtime, CPU-only runner, and no production adoption.
- Current status: runtime execution PASS; visual acceptance FAIL/PARTIAL pending diagnosis and corrective rerun.


## SVG geometry diagnosis — evidence registered before correction — 2026-12-12
- Diagnostic hosted run `48906006969` completed SUCCESS on head `d2bd4f5e481210471202fef3d0c8920447c19e07`; artifact `16585529984`, ZIP digest `sha256:4690ba673748a863065f91cb164c8fddd568624ae8b6d8c157a37eafa2f5132f`.
- Browser diagnostic confirms root SVG geometry is correct (1280×720, viewBox `0 0 1280 720`, preserveAspectRatio `xMidYMid meet`, root bounds 1280×720, zero page errors). Therefore screenshot viewport/root scaling is not the cause.
- Both rendered layer groups have identity transform `matrix(1,0,0,1,0,0)`; their path bounds remain centered around origin (panel -260..260/-90..90; circle -90..90/-90..90). Fixture's intended layer positions [640,480] and [940,300] are not present in runtime SVG transforms. This narrows the defect to layer transform serialization/application, not SVG viewBox sizing.
- PNG confirms both objects clipped at upper-left. Runtime execution PASS; visual acceptance FAIL.
- Before fixture changes, inspect pinned lottie-web layer transform handling and compare the fixture's `ks` serialization with a known-valid minimal shape-layer JSON generated/accepted by the same pinned runtime. Then apply the smallest valid correction, add assertions for actual rendered object centers/bounds (not only root bounds), rerun Chromium and inspect PNG. Do not mask the defect by altering screenshot crop or changing only the reference SVG.
- Keep synthetic-only scope, original geometry, pinned runtime, no external assets, no paid services, no production video/adoption.


## Layer-transform root-cause follow-up — REGISTERED BEFORE IMPLEMENTATION — 2026-12-12
- Artifact inspection confirms the generated SVG has no layer translation at all: the two root shape groups have identity matrices despite fixture ks.p values. Root SVG sizing is correct, so changing viewport/crop is explicitly rejected.
- Next controlled correction: normalize the fixture's static Lottie transform properties to the standard exported property schema, including stable property indices (ix) for opacity, rotation, position, anchor and scale, while preserving the intended layer positions and original geometry. Add a fail-closed runtime assertion that detects expected object centers from actual rendered SVG bounds; a merely non-empty SVG is insufficient.
- Re-run the pinned Chromium runtime and inspect both machine-readable geometry and PNG. If transforms remain identity, keep the defect open and do not attempt visual acceptance through screenshot manipulation.
- This is registered before implementation. No production adoption, merge, publishing or unrelated workflow changes.


## Run #39 geometry assertion failure — evidence capture correction registered first — 2026-12-12
- Hosted run 48909110686 completed FAILURE. Chromium installation succeeded; runtime render step failed because the harness measured the golden-circle center as [0,0] instead of [940,300]. Hash/artifact steps were skipped.
- The current harness writes the SVG diagnostic, PNG screenshot and runtime JSON only after geometry assertions. Therefore a geometry failure destroys the very evidence needed to diagnose it.
- Next controlled correction: persist SVG diagnostic JSON, screenshot and compact runtime report immediately after DOMLoaded and before geometry assertions; include group transforms, path getBBox() values and getBoundingClientRect() values. Keep the assertions fail-closed and keep the run failed if geometry is wrong.
- Inspect both SVG-native getBBox and browser client rects before changing fixture indices again. Do not infer transform root cause from [0,0] alone. Preserve pinned lottie-web/Playwright, Chromium hosted runner, original shape geometry, no external assets and no production adoption.
- Current status remains PARTIAL; visual acceptance and actual PNG review pending.


## Current hosted failure — registered before corrective implementation — 2026-12-12
- Current PR #78 head `f15ec3b7f02c102e0ab6ba829dd8a32eb4a7ca3a`; hosted run `48911089485` (runtime job) fails at geometry validation: expected golden-circle center [940,300], observed [0,0]. The validator/10-case contract checks and PR preflight job pass; actual runtime render acceptance does not.
- Evidence artifact `16587713434` is uploaded even though the render step fails. Preserve it as failure evidence.
- Corrective implementation must first write the screenshot and full SVG diagnostics before geometry assertions; inspect group transforms, getBBox and client rects, then correct only the confirmed fixture/runtime cause. Keep assertions fail-closed and rerun on GitHub Actions.
- No reference-SVG substitution, screenshot crop manipulation, production adoption, merge or publish. Current status PARTIAL.


## Confirmed Lottie shape-layer structure defect — registered before implementation — 2026-12-12
- Inspection of the hosted failure artifact `16587713434` confirms the layer SVG transforms are identity and vector paths are centered at the origin; the rendered PNG shows the clipped objects. The failure is in the fixture structure, not viewport scaling or screenshot crop.
- Compared the fixture against the pinned upstream lottie-web test fixture `test/animations/lights.json` at commit `bede03d25d232826e0c9dca1733d542d8a7754fb`: standard shape layers place geometry inside a `ty:"gr"` group whose `it` array contains shape/style/terminal transform. Our fixture placed `el/rc`, fill and `tr` directly in the layer `shapes` array, omitting the group wrapper.
- Corrective change: wrap each original shape/fill/transform triplet in one standard Lottie shape group (`ty:"gr", it:[...]`), keep each layer's `ks` position unchanged, and strengthen the validator to reject malformed/unwrapped shape groups. Keep runtime center assertions fail-closed and persist screenshot/diagnostics before assertions.
- Re-run the same pinned lottie-web 5.13.0 + Playwright 1.52.0 + Chromium hosted render. Inspect the artifact PNG and report observed centers, runtime/fixture SHA and exact run. No reference-SVG substitution, production adoption, merge, publishing or paid services.


## Batch 4 validator regression-test correction — registered before fix — 2026-12-12
- Hosted run `48915080960` confirms the new standard shape-group fixture and validator reached the contract suite, but the suite failed because the pre-existing unsupported-shape test still mutated the old unwrapped layer-level path (`shapes[0]`) instead of the nested group path (`shapes[0].it[0]`). The validator correctly rejected that malformed layer structure first.
- Correct the test target to mutate the nested shape primitive, add a negative case for a group missing its terminal `tr` transform, and rerun the same hosted workflow. This is a test-fixture correction; runtime geometry remains unverified until the browser render step runs and the artifact is inspected.
- Preserve fail-closed behavior and all existing scope/security boundaries.


## Batch 4 runtime geometry correction — hosted acceptance passed — 2026-12-12
- Corrective PR #88: https://github.com/sanskaroot/root-media-cloud/pull/88; branch `fix/lottie-runtime-geometry-evidence-batch4`; head `98edd6a93ed91b3b928fa2842f37556043e9343d`.
- Register-first sequence: root and detailed registers were updated before the shape-group correction and before the subsequent test-fixture correction.
- IMPLEMENTED: wrapped original shape/style/terminal-transform triplets in standard Lottie `ty:"gr"` groups; validator now rejects unwrapped layer shapes and groups missing terminal transforms; regression suite expanded to **12/12 PASS**. Runtime harness captures PNG/SVG diagnostics before geometry assertions.
- Hosted Actions run **48915196076 — SUCCESS** on exact head above. Ubuntu 24.04, Node 22.19.0, lottie-web 5.13.0, Playwright 1.52.0, Chromium SVG renderer. Source validation PASS, 12/12 contracts PASS, browser render PASS, artifact upload PASS.
- Runtime geometry evidence: cream panel bounds x=380,y=390,w=520,h=180 → center [640,480]; gold circle bounds x=850,y=210,w=180,h=180 → center [940,300]; SVG 1280×720; 10 DOM nodes; zero page/console errors. PNG inspected and both original vector objects are correctly placed and visible.
- Artifact ID **16589793468**, ZIP SHA-256 `37d5d1aa50b47b3c94cdf15c903456c79eaeb8434c81247113792a704ad48eb4`; expires 2026-12-15. Fixture SHA-256 `b3c85f4a90313c6b539310caf8029eb37c5a7b0b5f7e22b7fad3821e114fd37a`; reference-preview SHA-256 `a25a484dca695a6688e442930769ef0cb69dccc074ccbc4a7c3b16617fbebef4`.
- REUSED: official lottie-web MIT runtime pinned at 5.13.0; original in-repository geometry only; no external animation assets.
- SECURITY / EXECUTION: one Ubuntu hosted job, contents:read, one worker, no credentials, paid APIs, external media, TTS, publish or deployment.
- Status: **GREEN for the isolated shape-only Lottie runtime compatibility pilot**. Not yet adopted in the Production Library; PR #88 is a draft stacked correction against the open Batch 4 branch and remains unmerged pending explicit approval. Third-party asset admission still requires per-asset license/provenance review.


## Latest Batch 4 exact-head rerun — 2026-12-12
- After the final register/PR description update, PR #88 head `c605523aa9153d4873377565660c0f8da558e83e` received a fresh exact-head hosted run **48915373780 — SUCCESS**.
- Artifact **16591055673**, ZIP SHA-256 `a3ed7aa30ca628b4f205272c827469c9deba1bd15a03c5d93b43859c7d7879f0`; the rerun's machine-readable SVG report again confirms the cream panel center [640,480], gold circle center [940,300], and zero browser errors. The earlier code-head artifact/PNG visual review remains applicable because the two commits after code head modify only `REGISTER.md` and this detailed register (no implementation files).


## Fresh independent PR #88 runtime verification — 2026-12-12
- PR #88 head `890060cadded6ba7e28715a84461b23bac4e608f`; hosted run `48915623857` SUCCESS. Job `validate-original-asset` completed all steps, including real lottie-web 5.13.0 SVG runtime render in Chromium.
- Runtime geometry: SVG 1280×720; cream panel bounds (380,390,520,180), center [640,480]; gold circle bounds (850,210,180,180), center [940,300]; expected layer translations observed; 10 DOM nodes. Fixture SHA-256 `b3c85f4a90313c6b539310caf8029eb37c5a7b0b5f7e22b7fad3821e114fd37a`.
- Artifact `16589663874`, 23,207 bytes; ZIP SHA-256 `5846de2e246cf22fe9b1950b5356a176a29efd48c599a6d5f55264bfd30c496e`.
- Scope of GREEN: isolated original shape-only Lottie runtime compatibility. This does not prove adoption into Production Library/HyperFrames, complex character animation, or a full film render. PR #88 is stacked on PR #78 and remains unmerged; do not merge it independently.

## GSAP motion render review — existing PR #82 evidence (2026-12-12)
- Run `48821762809` SUCCESS; 10-second synthetic HyperFrames/GSAP composition rendered and passed FFmpeg/ffprobe checks: H.264, 1280×720, yuv420p, 24fps, non-empty, visible motion, no black frames. MP4 SHA-256 `03112f03fd5a54d47bf4990f19b1f55495d121597533a0fb72d6c932a47f3fc3`; artifact `16543991249`, ZIP SHA-256 `82e3611e0dd4e7312a8fd664a2c25a6e418e5a82a4f3bdc8cad41c2bcd631c53`.
- This proves a synthetic 24fps motion/QC pilot, not the project target 30fps or a real story scene. PR #82 is non-mergeable/out-of-date; preserve as evidence only until a clean-mainline reapplication is registered.
