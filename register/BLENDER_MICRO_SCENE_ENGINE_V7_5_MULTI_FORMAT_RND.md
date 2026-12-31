# Blender Micro-Scene Engine v7.5 — Script-Strategic Multi-Format 3D Asset R&D

- **Task ID:** RME-V75-BLENDER-MICROSCENE-RD-20261231
- **Date:** 2026-12-31
- **Status:** REGISTERED — NOT IMPLEMENTED
- **Repository:** sanskaroot/root-media-cloud
- **Registration branch/base:** main; master-register commit ff961b2b7de89f86ac364f469f5ff0d448cc9952
- **Owner:** Root Media Cloud maintainers, subject to user approval at each execution gate
- **Decision protocol:** Register first → Work second → Result third

## 1. User decision and intended outcome

The user approved registering the combined strategy discussed in this conversation:
1. Blender creates reusable animated 3D micro-scenes.
2. The same scene can be rendered through genuinely different Blender camera setups.
3. A script/storyboard-led plan maps narration meaning to visual beats.
4. The rendered source can be exported to useful animation/video formats, rather than relying on GIF alone.
5. Existing HyperFrames + GSAP + FFmpeg remains the assembly, timing, transition, mux and QC backbone.

This is planning/registration only. It does not authorize implementation, a workflow run, paid compute, new credentials, or production adoption.

## 2. Existing work to reuse / duplicate-work guard

Read before implementation:
- REGISTER.md
- register/ROOT_MEDIA_ENGINE_PRODUCTION_BLUEPRINT.md
- register/MASTER_EXPLAINER_ENGINE_V7_4_SENTENCE_TO_SCENE_BENCHMARK.md
- Current Blender feasibility/benchmark records and relevant project-specific registers
- Existing HyperFrames/GSAP and FFmpeg workflow sources
- Existing voice-first / immutable voice-cache SOP and the selected project's voice register

Reuse the established v7.4 sentence-to-scene creative principle, HyperFrames/GSAP + FFmpeg backbone, existing voice cache, project-local assets and current pinned dependencies where compatible. Do not duplicate an existing Blender benchmark or create a parallel renderer without a measured gap.

Important distinction: v7.4 is the active sentence-to-scene benchmark. This v7.5 name identifies a proposed R&D lane only; it is not a new active flagship and must not be represented as implemented.

## 3. Creative and script architecture

The approved script and measured narration timeline are authoritative.

Before any render:
- Divide the script into story beats, sentences, semantic visual ideas and key nouns/verbs.
- Classify each beat by narrative purpose: hook, context, mechanism, evidence, consequence, contrast, solution or close.
- Do not create one asset per spoken word. Function words do not trigger a render. A key noun/phrase receives a distinct visual only when it communicates a meaningful idea.
- Create a beat-to-shot map with narration cue/time range, viewer takeaway, visual metaphor/factual subject, asset IDs, camera/framing, movement, duration, transition, on-screen text, sound cue and factual/rights source.
- Preserve v7.4's sentence-to-scene / zero-repeat intent: consecutive ideas should not lazily reuse one composition. Reuse an underlying 3D asset only when camera, lighting, staging, animation or editorial purpose makes the new shot meaningfully distinct.
- Storyboard approval precedes scene rendering. No unsupported or misleading visual claims.

## 4. Blender micro-scene and camera architecture

- Build compact, reusable 3D subjects/environments across infrastructure, science, medicine, finance, technology, nature and documentary props.
- A scene can have wide, medium, macro, top-down, low-angle, orbit and detail cameras. These should be genuine Blender camera renders, not merely a crop/zoom relabelled as a new angle.
- Render short, reusable motion beats. Use intentional camera motion, parallax or another rendered angle to extend a shot only when coherent; never hold a frozen frame to fill narration.
- Distinguish photorealistic CGI from actual live-action footage. Record realism, motion, geometry, engineering/anatomy accuracy and other quality limitations honestly.
- Blender remains an optional shot lane; it does not replace the default HyperFrames/FFmpeg renderer.

## 5. Multi-format source and export policy

The high-quality regenerable master is the PNG frame sequence. Derive only useful delivery formats from the same verified render.

| Format | Proposed role | Required checks |
|---|---|---|
| PNG sequence | Master frame source | Frame count/order, dimensions, bit depth, alpha, completeness, hashes and storage size |
| MP4 / H.264 | Primary opaque clip/intermediate | Codec, pixel format, fps, duration, decode, playback and edit compatibility |
| Animated WebP | Primary compact loop/animation option | Colour, alpha, loop behaviour, frame timing, decode and pipeline compatibility |
| WebM | Optional video/alpha lane | Exact codec/container alpha behaviour and target-editor compatibility |
| APNG | Optional lossless animation | Frame timing, alpha, fidelity, size and compatibility |
| AVIF sequence/animation | Experimental compact lane | Encoder/runtime support, fidelity, alpha, size and compatibility |
| GIF | Preview/legacy fallback | Palette limitations; never canonical quality master |

Do not export every format for every asset. Do not rerender Blender merely to change a container or codec if the existing master supports conversion. Container extension alone is not evidence of alpha support. Record dimensions, fps, duration, codec, alpha, bytes, encode time, decoder/editor compatibility and SHA-256 for each output.

## 6. Voice and edit integration

- Reuse the registered voice-first immutable-cache SOP.
- Voice generation and visual rendering remain separate. No TTS calls, voice credentials or fallback TTS in render-only workflows.
- Use approved narration and reliable word/phrase timestamps for shot timing. Do not regenerate TTS during visual retries.
- Render visual clips without narration, validate clips, then assemble through HyperFrames/GSAP + FFmpeg. FFmpeg handles trim, concat/xfade, scale/crop, appropriate editorial camera moves, audio mux and final encode.
- Narration remains the authoritative timeline unless the user explicitly approves a script/audio edit. Never stretch speech to fit arbitrary visuals.
- Maintain an Asset Ledger with asset ID, subject, project, camera, master/source path, derived formats, provenance/licence, version, dimensions, fps, duration, alpha, checksums, creation tool/version and reuse history.

## 7. Proposed isolated pilot

Initial subject candidate: a steel-bridge structural micro-scene. Confirm the actual subject and factual reference at pilot start.

Pilot scope:
1. Create one reusable 3D scene.
2. Render at least three genuinely distinct camera framings as short moving clips.
3. Keep PNG sequence as the master.
4. Initially derive MP4 and Animated WebP only.
5. Add WebM/APNG/AVIF only if an actual use case and compatibility test justify them.
6. Assemble a short script-led sample using already approved narration or synthetic test audio. No paid TTS.
7. Compare against a HyperFrames/FFmpeg-only equivalent.

Measure:
- Blender render duration and actual runner feasibility/resource constraints.
- Peak memory where available.
- Master and encoded file sizes.
- Visual fidelity, geometry accuracy, temporal smoothness and motion quality.
- Camera-angle distinction and whether each shot communicates its intended beat.
- Alpha correctness, codec compatibility and playback/editing support.
- Narration sync and FFmpeg assembly duration.
- Asset reuse cost and SHA-256 integrity.

Acceptance requires successful full decode/ffprobe, motion/static-frame QC, manual visual inspection, audio/sync review and documented comparison. A green workflow badge alone is insufficient.

## 8. Runtime, cost, security and provenance

- Free-first. No paid render farm, H100/Wan generation, commercial API, subscription, billing, external storage or new credential without separate explicit user approval.
- No heavy local rendering on the user's laptop.
- Verify actual GitHub-hosted runner capability and limits before committing to Blender render architecture; do not assume standard runners can handle a heavy scene.
- Initial test workflow, if later approved, is manual-dispatch only with least-privilege permissions and pinned tool versions.
- Keep large media out of Git history. Store only through an approved Release/cache with manifests and checksums.
- Use original, licensed or explicitly authorized models, textures, fonts, sound, scripts and other assets. Record source and commercial/redistribution/attribution conditions.
- No automatic publishing. Do not alter accepted benchmarks or unrelated production workflows during isolated R&D.
- Fail closed and preserve diagnostics. Never substitute old clips, stills or unverified media without explicit registration and user approval.

## 9. Implementation sequence and gates

1. **Registration:** master register entry committed; this detailed task register created.
2. **Audit:** inspect current branch/base SHA, workflows, assets, benchmarks, licenses and voice cache. Confirm no duplicate implementation.
3. **Script strategy:** user supplies/approves the target script; create the strategic beat map and storyboard before scene production.
4. **Design lock:** define asset schema, cameras, format matrix, resource budget and acceptance tests.
5. **Pilot implementation:** only on a dedicated feature branch after the pilot scope is approved and registered.
6. **Technical verification:** render/export/decode/ffprobe/compatibility/motion/sync/hash/resource tests.
7. **Creative review:** manual visual and audio review, plus factual accuracy.
8. **Decision:** record ADOPT / REVISE / REJECT separately for Blender and optional formats.
9. **Integration:** only after pilot acceptance and separate user approval; register a focused integration before changing production workflows.
10. **Report:** IMPLEMENTED / INTEGRATED / REUSED / TEST EVIDENCE / SECURITY & EXECUTION-BOUNDARY / SHA / BLOCKERS. Status must be GREEN / PARTIAL / BLOCKED and evidence-based.

## 10. Non-goals

- One GIF per word.
- GIF-only master assets.
- Treating a zoom/crop of a flat clip as a real new camera angle.
- Replacing v7.4 before pilot evidence.
- Calling CGI real-world camera footage.
- Regenerating narration on visual retries.
- Paid photorealistic generation without explicit approval.
- Starting production rendering before script-specific strategy and storyboard are locked.

## 11. Result record — intentionally pending

- **REGISTER:** master entry committed in REGISTER.md; detailed task register created by follow-up commit.
- **IMPLEMENTED:** none.
- **INTEGRATED:** none.
- **REUSED:** planning references only; no runtime components changed.
- **TEST EVIDENCE:** registration readback only; no render, export, workflow or playback test.
- **SECURITY & EXECUTION-BOUNDARY:** no workflow dispatched, no credentials accessed, no paid service used, no media generated, no publishing performed.
- **STATUS:** PARTIAL — planning registered; implementation and pilot not started.
- **SHA:** master-register commit ff961b2b7de89f86ac364f469f5ff0d448cc9952; detailed task-register commit pending.
- **BLOCKERS / NEXT ACTION:** select and approve the first script and its strategic beat map. No implementation starts until this gate is met.
