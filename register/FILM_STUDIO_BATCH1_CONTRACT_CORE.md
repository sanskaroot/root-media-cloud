# Film Studio v1.0 — Batch 1 Detailed Work Register
**Status:** REGISTERED — no implementation yet  
**Base main:** `ef37ba5a8e9bea56167fb3bf6a11c7271705002e`  
**Scope:** Canonical film.json contract, eight scene props schemas, strict validation, state transitions, approval receipts, deterministic exports.

## Files to add
- `schema/film.schema.json` — JSON Schema 2020-12, strict object model.
- `schema/scene-types/{title-card,narration-still,map-pan,timeline,quote-card,stat-counter,compare-split,outro-card}.schema.json` — props contracts for exactly eight types.
- `src/film/validate-film.js` — Ajv-based structural validation with deterministic machine-readable errors.
- `src/film/validate-invariants.js` — cross-field and stage invariants not expressible in JSON Schema.
- `src/film/state-machine.js` — legal lifecycle transitions and gate enforcement.
- `src/film/approval-receipts.js` — revision/hash-bound approval validation and invalidation rules.
- `src/film/export-derived.js` — deterministic sources.json and outline.md projections from film.json.
- `films/fixtures/film.valid.json` plus invalid fixtures under `films/fixtures/invalid/`.
- `tests/film-contract.test.js`, `tests/film-invariants.test.js`, `tests/film-state-machine.test.js`.
- Root `package.json` + lockfile only if needed for pinned Ajv/test tooling; pin Node 22 and every dependency; no unbounded versions.
- `.github/workflows/film-studio-batch1.yml` — pull_request + workflow_dispatch only, ubuntu-24.04, least privilege `contents:read`, no secrets/network APIs, upload test/evidence artifact.

## Canonical document requirements
- Versioned `schemaVersion`, stable `id`, monotonically increasing `revision`, project title/language/style, render profile and target duration.
- Stage states for research, outline, script, voice, stills, render, mix, QC and publishPack; each has explicit status and receipt metadata.
- Gate status for outline/script/stills is pending_review/approved/rejected and approval receipt binds gate, reviewer, timestamp, film revision, content hash and decision.
- Source ledger with stable IDs, URL/title/publisher/date/accessedAt, claims, short quote (max 15 words), reliability and cross-check refs.
- Research claims with sourceRefs; factual claims cannot be promoted without source provenance.
- Chapters and scenes with stable ordered IDs, allowed scene type, narration, props, sourceRefs, visual direction, on-screen text and audio cues.
- Scene props are validated against the exact scene-type schema; unknown types fail.
- Voice output refs and word timing are optional in draft, required before voice stage completes; durationSec stays null until measured audio exists.
- Stills array has one record per scene when stills stage is complete; each includes asset ID, SHA-256, style, provenance, rights and review state.
- Render profile fixed to 1280x720, 30fps, H.264, yuv420p, with initial workerCount=1; chapters hold immutable input hashes and output receipts.
- Mix, QC and publishPack records carry references/hashes and status; publishPack cannot become ready unless QC is passed.
- Rights fields default pending and fail closed for production promotion.

## Invariants and state transitions
1. film.json is the sole canonical state; exports are generated from it and are deterministic.
2. Stage jobs read one immutable film revision. Chapter workers do not write film.json; a serial aggregator will be the only writer in later batches.
3. Any stage mutation increments revision and recomputes canonical content SHA-256.
4. Approval receipt must match current revision and the relevant gate content hash; stale/missing/rejected approvals block downstream stages.
5. Changing research invalidates outline/script/voice/stills/render/mix/QC/publish approvals and receipts. Changing script invalidates script gate and downstream. Changing stills invalidates stills gate and downstream render/mix/QC/publish. Voice changes invalidate render/mix/QC/publish.
6. Outline approval required before script; script approval required before voice/stills; stills approval required before render.
7. A completed research stage requires >=5 sources when the topic supports them; otherwise explicit PARTIAL status with reason.
8. Every factual scene has >=1 sourceRef and every sourceRef resolves.
9. Scene IDs and chapter IDs are unique; order is contiguous; scene type is one of exactly eight.
10. Scene duration is null before voice; after voice it is >0 and <=25 seconds. Audio-derived duration, not word-count guess, is authoritative.
11. Stills complete requires exactly one still for every scene and no unresolved asset reference.
12. Chapter render result is tied to exact film revision + chapter input hash; stale result cannot be accepted.
13. publishPack.ready=true only when QC status=passed and no critical/high rights blocker exists.
14. JSON exports have stable key ordering/format and no timestamps/random values unless they are canonical data.

## Test matrix
- Schema: valid film accepted; missing required key, extra key, invalid render profile, invalid status, malformed hash, bad source URL rejected.
- Scene types: all eight valid props accepted; each invalid props payload rejected; unknown scene type rejected.
- Source integrity: missing sourceRef, dangling sourceRef, duplicate source ID, quote >15 words, claim with no source rejected at applicable stage.
- Gate integrity: missing approval, wrong reviewer fields, wrong revision, wrong hash, rejected gate and stale approval all block transition.
- Lifecycle: legal transitions accepted; skipping a gate, rendering before GATE 3, publishing after failed QC rejected.
- Voice/stills: null duration before voice accepted; completed voice with missing audio/timing rejected; completed stills with missing/extra scene still rejected.
- Resume model: same chapter input hash is reusable; changed input hash invalidates prior result; no cross-chapter state mutation.
- Determinism: identical film fixture produces byte-identical sources.json and outline.md exports.
- Security: path traversal and external filesystem references rejected; no secrets or network calls in validators.

## Acceptance
- Exact-head hosted workflow PASS on PR head.
- Structural and invariant tests all pass; invalid fixtures fail for expected reasons.
- CLI validates the sample film and generates deterministic exports; re-run yields identical hashes.
- Artifact includes schemas, fixtures, test output, validator output and SHA-256 manifest; downloaded and inspected.
- PR based directly on current main, ahead-only compare, mergeable, post-merge main ref and files verified.
- No claim of real research/LLM/TTS/render or end-to-end film production in Batch 1.

## Boundaries
Documentation/schema/CPU-only validation only. No TTS model downloads, image generation, real user assets, paid APIs, credentials, public media uploads, GPU, deployment, auto-publish, local device, root-media-engine, BullRoot, Goose or external storage.


## Pre-implementation dependency decision — 2026-12-12
- Mainline audit confirms there is no existing root Node package manifest or lockfile.
- To preserve the free-first and reproducible-build boundary, Batch 1 will use Node 22 built-in `node:test` and a small, dependency-free validator implementing only the JSON Schema 2020-12 keywords actually used by the committed Film Studio schemas (`$ref` local, `$defs`, `type`, `properties`, `required`, `additionalProperties`, `enum`, `const`, `pattern`, string/number/array bounds and `uniqueItems`).
- This validator will be named and documented as a bounded Film Studio schema-profile validator, **not** as a complete JSON Schema implementation. Unsupported schema keywords fail closed. The schemas remain standards-shaped JSON Schema and can later be validated by Ajv or another full implementation when a pinned dependency/lockfile is introduced.
- No runtime network fetch, npm install, external package, or unpinned dependency is introduced in Batch 1.
- This is a scope adaptation, not a weakening: test fixtures cover every keyword used by our schemas, unsupported keywords reject, and invariant tests remain separate.


## Implementation status — 2026-12-12 (hosted verification pending)
**IMPLEMENTED:** canonical film schema; eight scene props schemas; bounded dependency-free schema validator; scene-type registry; cross-document source/quote/scene/stills/voice/QC invariants; stage state machine; revision/hash-bound approval receipts; deterministic sources.json and outline.md exporters; valid Hindi fixture; Node built-in test suites; Batch 1 Actions workflow and usage README.

**REUSED:** existing repository source/asset/shot/QC contracts were referenced and mapped in the architecture; no old production contract was deleted or rewritten.

**JSON SYNTAX TEST EVIDENCE:** all nine new JSON documents fetched from the feature branch and parsed successfully: film schema, eight scene schemas and canonical fixture. This is syntax evidence only, not yet runtime test evidence.

**PENDING:** exact-head GitHub Actions execution, all Node tests, validator CLI, deterministic export diff, artifact download/inspection, PR mergeability and post-merge main verification.

**Security boundary:** Node 22 CPU-only, no external packages, no network calls in runtime validator, no secrets, TTS/model downloads, media render, private assets, paid services, deployment or publishing.


## Final Batch 1 closure — 2026-12-12

**IMPLEMENTED / INTEGRATED**
- Canonical Film Studio v1 film.schema.json and eight scene-type props schemas.
- Bounded dependency-free schema-profile validator; unsupported keywords fail closed and it is explicitly not a full general-purpose JSON Schema engine.
- Cross-document invariants for source/claim references, 15-word quote limit, unique/ordered chapter and scene IDs, voice/audio line and word timing, exact one-still coverage and rights/review state, approval receipts, chapter render input hashes/stale receipts, and QC-gated publish readiness.
- Three revision/hash-bound approval receipts and stage state machine; deterministic sources.json and outline.md projections.
- Chapter input hash helper; changes to chapter/voice/still inputs invalidate a prior completed chunk.
- Valid Hindi fixture exercises all eight scene types; Node built-in test suites; Batch 1 GitHub Actions workflow and CLI README.

**REUSED**
- Existing Story Engine, Storyboard Engine, Asset Registry, Visual Editing, Typography, QC and word-timing contracts remain in place; Batch 1 does not fork or delete them. Their runtime adapters are future batches.

**TEST EVIDENCE**
- PR #112 merged; merge SHA: `78fbd63139c6b867a76a91e8397848062da75f56`.
- Exact final PR-head SHA: `b08d3754f33f4f5b28f0b2c59543216d1eca763a`.
- Hosted Actions run `48930562614`: SUCCESS; Node 22.19.0; JSON syntax, canonical fixture validator, deterministic Node tests and export diff all PASS.
- Test summary: **25/25 PASS, 0 FAIL**.
- Artifact `16597678416`, 23,852 bytes; SHA-256 `edbdcc4c47d8d056c91480a816ceaeef25fb068ed372c4a55e81045d34dca781`; downloaded and inspected: 24 files, all JSON parse, valid fixture contains eight scenes covering all eight allowed types; all expected implementation/test files present.
- Post-merge main verified at `78fbd63139c6b867a76a91e8397848062da75f56`; schema, validator, chapter receipt helper, tests, workflow and register files present.
- Compare before merge: ahead-only (35 commits / 0 behind); PR mergeable true.

**SECURITY & EXECUTION-BOUNDARY EVIDENCE**
- Ubuntu 24.04 GitHub-hosted CPU runner; Node 22.19.0; Actions pinned to immutable SHAs; `contents: read`; no npm packages or runtime network calls.
- Synthetic fixture only; no TTS model download, real source research, generated stills, private voice/media, paid APIs, new credentials, publishing, deployment, local-device, RME or BullRoot changes.
- Artifact is a public synthetic test fixture; no production/private media was included.

**LIMITATIONS / FOLLOW-UP**
- Schema validator intentionally supports only the registered keyword subset; it is not a complete JSON Schema implementation.
- Research/LLM, real TTS, still generation, chapter render, mix and publish-pack runtime are not part of Batch 1.
- Current GitHub Actions emitted a Node 20 deprecation warning for the pinned third-party action releases (GitHub forced Node 24); run succeeded. Track Node 24-native action updates before long-term workflow maintenance.
- Batch 1 status: **GREEN for its stated contract-core acceptance only**; not an end-to-end Film Studio or production film GREEN.
