# Root Media Cloud — Film Studio Blueprint v1.0

**Status:** REGISTERED — implementation not started  
**Date:** 2026-12-12  
**Repository:** `sanskaroot/root-media-cloud`  
**Register-first base:** `6da5c88c19923d14d6dfff49fbcd083215257020`  
**Feature branch:** `feat/film-studio-blueprint-v1-register-first-20261212`

## 1. Product goal

Turn one documentary topic into a researched, source-traceable, Hindi-first finished 720p film and a complete publish pack through a resumable GitHub Actions cloud pipeline. Human approval is required at exactly three content gates:

1. **GATE 1 — Outline:** approve chapter structure and factual direction.
2. **GATE 2 — Script:** approve complete narration, scene plan and source links.
3. **GATE 3 — Stills:** approve one visual still per scene (or approve only explicitly revised stills before the final set is frozen).

After GATE 3, render, mix, QC and publish-pack generation proceed automatically when all validations pass. "Publish" means prepare a pack; no automatic YouTube/public upload is included.

## 2. Locked v1 scope and non-goals

- Canvas: **1280×720, 30 fps**, H.264/yuv420p MP4; 48 kHz AAC audio; target runtime set per film (default acceptance film: 3 minutes).
- Language: Hindi-first (hi-IN); narration should sound natural when spoken, use short conversational sentences and preserve Devanagari Unicode.
- Exactly two style packs: `paper-stage` and `scroll-stone`.
- Exactly eight v1 scene types: `title-card`, `narration-still`, `map-pan`, `timeline`, `quote-card`, `stat-counter`, `compare-split`, `outro-card`.
- Chapter-wise chunk render and chapter-level retry; no full-film rerender when one chapter fails.
- Cloud-first on GitHub Actions; local Windows Worker remains a later optional adapter, not a dependency.
- Out of scope: photoreal AI video, lip-sync characters, 18-style catalogue, 1080p, automatic public publishing, paid APIs/services, paid runners, new credentials without approval, GPU-heavy workloads, BullRoot integration and Goose integration (Goose remains a separate trial).
- No accepted final media is overwritten/deleted by retries; outputs are immutable and content-addressed.

## 3. Core invariants

1. **Canonical state:** `films/<film-id>/film.json` is the single canonical project state. `sources.json`, `outline.md`, scripts, chapter manifests, status pages and publish metadata are deterministic exports/projections, not competing sources of truth.
2. **Schema at every boundary:** validate film.json before and after every stage. Fail closed on invalid schema, unknown stage, unresolved reference or illegal state transition.
3. **Determinism:** identical canonical film revision + pinned style pack + pinned renderer/toolchain + identical input asset bytes must produce identical stage manifests and reproducible media to the degree supported by the pinned encoders. Research/LLM/TTS outputs are frozen as content in film.json and are not silently regenerated during a render retry.
4. **Single writer:** parallel chapter jobs never edit film.json. They consume one immutable film revision and emit isolated chapter result manifests; a serial aggregator validates results and writes the next canonical revision. Use optimistic revision/hash checks to reject stale writes.
5. **Three explicit human gates:** downstream stage cannot run until the corresponding approval record is present and bound to the exact content revision/hash. Any upstream content change invalidates affected approvals.
6. **Chapter resumability:** stable chapter IDs, input hashes, stage receipts and output hashes; retry only missing/failed/stale chapters. Never silently reuse a chunk whose inputs differ.
7. **Rights-aware assets:** every source, still, font, music/SFX and voice model has provenance, license/attribution, commercial-use and redistribution fields, rights-review status and byte SHA-256. Pending/rejected rights fail closed for production use.
8. **QC controls release:** failed/partial QC never produces a release-ready publish pack.
9. **Adapter boundaries:** research/LLM, TTS, still-generation, rendering and storage use replaceable interfaces; core schema and stage orchestration do not depend on one vendor.
10. **No hidden state/secrets:** no credentials in source or film.json. Only approved Actions secrets may hold tokens; no new secret is assumed available.

## 4. Repository target structure

```text
CLAUDE.md
.claude/skills/film-studio/SKILL.md
schema/film.schema.json
schema/scene-types/
  title-card.schema.json
  narration-still.schema.json
  map-pan.schema.json
  timeline.schema.json
  quote-card.schema.json
  stat-counter.schema.json
  compare-split.schema.json
  outro-card.schema.json
styles/
  paper-stage/style.json
  paper-stage/scenes/
  paper-stage/cast/
  scroll-stone/style.json
  scroll-stone/scenes/
  scroll-stone/cast/
src/
  cli/
  stages/{research,outline,script,voice,stills,render,mix,qc,publish}/
  adapters/{research,llm,tts,stills,render,storage}/
  orchestration/{state-machine,approvals,receipts,resume}/
films/<film-id>/
  film.json
  sources.json              # derived export only
  outline.md                # derived export only
  audio/
  stills/
  chunks/
  out/
  evidence/
.github/workflows/
  film-pipeline.yml
  film-stage.yml
  render-chapter.yml
  qc.yml
```

**Repository audit note:** the current mainline is contract-first and does not yet contain this runtime layout, root package.json, root README or a working end-to-end film orchestrator. Existing schemas and production-library components are reused through explicit adapters; do not claim the pipeline already exists.

## 5. Canonical film.json contract

Create `schema/film.schema.json` (JSON Schema 2020-12) with strict `additionalProperties:false`, stable IDs and explicit versioning. The canonical document must contain:

- `schemaVersion`, `id`, `revision`, `title`, `language`, `style`, `resolution`, `targetMinutes`.
- `status`: lifecycle state for research, outline, script, voice, stills, render, mix, QC and publish-pack; explicit gate states `pending_review|approved|rejected`.
- `approvals[]`: gate ID, approved/rejected decision, reviewer identity, UTC timestamp, exact film revision and SHA-256, optional comments. Approval cannot float across revisions.
- `sources[]`: stable source ID, canonical URL, title, publisher/author, publication date when available, accessed timestamp, claim(s), source type, reliability notes, cross-check links and short quote (maximum 15 words per source quote).
- `researchClaims[]`: claim ID, claim text, sourceRefs, confidence/review note; material factual claims require at least one source and significant claims require independent corroboration.
- `outline.chapters[]`: stable chapter ID, title, one-line purpose, ordered key claims and estimated duration.
- `script.chapters[].scenes[]`: stable scene ID, one of the eight allowed types, narration lines, props, sourceRefs (at least one for every factual scene), text, visual direction, audio cues and scene/chapter order.
- `voice`: adapter ID/version, voice/model ID, rate, output format, rights declaration and per-line audio asset refs, audio hashes and word-level timing records. Scene duration is null until voice timing is finalized.
- `stills`: one approved candidate still per scene, asset ref, exact SHA-256, prompt/creation provenance, style ID, rights state, revision and gate status.
- `render`: immutable render profile (1280x720/30fps/H.264/yuv420p), pinned renderer/tool versions, chapter jobs, input hashes, retries, chunk refs and final concat ref.
- `mix`: music/SFX refs, gain/ducking, loudness target, captions and word-timing references.
- `qc`: checks, measurements, issue list, media probe, final media SHA-256 and status.
- `publishPack`: title options, description, chapter timestamps, tags, thumbnail concepts/asset, three Shorts edit decisions and output hashes.
- `rights`: project-level rights declaration and unresolved rights blockers.

Separate files such as sources.json and outline.md are generated from these fields and must be reproducible from film.json.

## 6. Source and research policy

- Research returns at least five credible sources unless the topic genuinely has fewer; if fewer, mark PARTIAL and explain.
- Cross-check material claims against independent sources; do not treat multiple pages repeating one source as independent corroboration.
- Store URL, title, publisher/author, date and access time. Quotes are optional and strictly limited to 15 words from each source; prefer paraphrase.
- Each scene must reference source IDs for its factual content. Unsupported claims are removed or clearly marked as uncertainty, not invented.
- Preserve a claim-to-source trace through outline → script → scene → final film.
- User-provided documents and licensed references retain provenance; copyrighted passages are not copied into narration.

## 7. Three approval gates and state machine

**GATE 1 — Outline approval**
- Research stage writes sources and claims into a draft film revision.
- Outline stage proposes chapters, chapter goals, factual spine and estimated runtime.
- Create a readable outline.md projection and a review artifact.
- Wait. No script generation until approval is recorded against the exact outline hash.

**GATE 2 — Script approval**
- Generate Hindi narration and the complete scene plan from the approved outline.
- Validate all eight scene types, sourceRefs, scene limits, spoken-language style and runtime estimate.
- Present script + scene breakdown + source trace report.
- Wait. No voice or still production until approval is recorded against the exact script/scene hash.

**GATE 3 — Stills approval**
- Produce exactly one candidate still for every scene, using the selected style and rights-cleared assets.
- Produce a contact sheet and per-still review metadata.
- User may approve all or request targeted corrections; only corrected stills are regenerated. Freeze the complete approved still set by asset SHA and approval revision.
- No full chapter render until all required stills are approved.

**After GATE 3**
- Voice audio/timings, chapter render, mix, QC and publish-pack are automated, with fail-closed machine checks. Any human decision outside these three gates must be an explicitly documented exception, not an undocumented hidden gate.

## 8. Stage contracts

| Stage | Input | Output / state change | Fail-closed rules |
|---|---|---|---|
| Research | topic, language, target, research adapter | sources + claims in film.json; sources.json export | source count/corroboration/provenance; no fabricated sources |
| Outline | approved research | chapters + outline.md export; gate 1 request | all key claims traceable; chapter goals and target runtime |
| Script | GATE 1 approval | narration + scene plan; gate 2 request | sourceRefs, allowed types, Hindi readability, no unsupported facts |
| Voice | GATE 2 approval | per-line audio + word timings + measured duration | adapter/version/voice rights, audio integrity, duration bounds |
| Stills | approved script + style/assets | one still per scene + contact sheet; gate 3 request | exact scene coverage, asset hashes and rights |
| Render | GATE 3 approval + voice + stills | one chapter MP4 per job + chunk manifest | pinned toolchain, deterministic inputs, retry isolated chapter |
| Mix | all chapter chunks + audio + captions | final assembled/mixed MP4 | audio ducking, A/V sync, captions and font checks |
| QC | final MP4 + canonical manifest | qc report + hashes | all mandatory checks pass; otherwise stop |
| Publish pack | QC PASS | metadata, chapters, tags, thumbnail, 3 Shorts plans/assets | no publish pack on QC fail; no public upload |

## 9. Scene component contracts (v1 exactly eight)

Each type has a JSON props schema, renderer-neutral manifest and reusable visual component/template:
- `title-card`: film/chapter title, subtitle, background and motion.
- `narration-still`: one still, narration-aligned Ken Burns movement, optional safe text.
- `map-pan`: licensed/original map base, explicit route/markers and camera bounds; no unlicensed map tiles.
- `timeline`: ordered dated events, labels and source references.
- `quote-card`: short quote, speaker/source attribution and rights-safe length.
- `stat-counter`: numeric value, unit, label, sourceRef and deterministic count animation.
- `compare-split`: two comparable sides, labels, facts and source refs.
- `outro-card`: closing message, next-topic teaser and brand mark.

Unknown scene types are rejected. Adding a type later requires a new component + props schema + tests, not a pipeline rewrite.

## 10. Style packs

Both style packs must provide `style.json`: ID/name, palette, display/body fonts, font licenses, motion/easing, default Ken Burns, music mood, allowed scene types, safe areas, text sizes, component mappings and asset rights policy.

- **paper-stage:** low-cost clean explainer, paper/card composition, readable Hindi typography, restrained motion.
- **scroll-stone:** ancient-history / mythology documentary, illustrated parchment/stone textures, restrained gold/saffron accents, readable Hindi type and slow camera movement.

Style selection is data-only in film.json. No green-first palette; Sanskaroot brand colors use saffron/cream/gold where brand identity is shown.

## 11. Voice, captions and audio policy

- Build a replaceable TTS adapter. Before selecting production voice, test five representative Hindi lines across three viable engines; compare pronunciation, matras, conjuncts, pacing, naturalness, CPU/RAM/time, model license and redistribution/commercial rights.
- Candidate to include in evaluation: local Piper Hindi `hi_IN-rohan-medium`; this is a candidate, not a production approval. No cloud TTS or paid API by default.
- Every narration line maps to an audio file, exact file SHA-256 and word-level timing. Derive scene duration from audio, not word-count estimates.
- Captions render through browser/Chromium-based HTML/SVG with Noto Sans Devanagari or a rights-cleared embedded font; do not use FFmpeg drawtext as the Devanagari caption renderer. FFmpeg remains the final media encoder/mixer.
- Caption word timing target ±200 ms. Measure loudness near -16 LUFS (configurable by platform), check true peak/clipping and A/V sync. Music ducking default -14 dB is a starting profile, not a substitute for measured mix QC.
- Music and SFX must be original or license-cleared with asset SHA, license ID and attribution.

## 12. Renderer and licensing decision

- Reuse current GSAP/HyperFrames visual foundation and Chromium/SVG for scene graphics/captions; FFmpeg owns final encoding and audio mux.
- Remotion is **not** a mandatory dependency in v1. Official Remotion terms currently describe a free license for individuals and organizations with up to three people, but the separate "Remotion for Automators" paid plan is listed for entities that do not qualify; confirm the exact project-owner eligibility and applicable terms before adopting it. Do not incur a paid plan.
- If later selected under a verified free license, Remotion may be an optional adapter; it must not displace FFmpeg as final encoder or duplicate the existing renderer ownership.
- Pinned dependencies/actions and browser versions; no unbounded `latest` dependencies.

## 13. Cloud orchestration, storage and cost

- GitHub Actions orchestrates stages; each stage has a manual/reusable workflow with explicit inputs and bounded permissions. Workflows are not all push-triggered.
- Render one chapter per job using a matrix, `fail-fast:false`, and initial `max-parallel:1` to respect low resource/quota constraints. Raise parallelism only after measured quota and memory evidence.
- Chapter jobs consume immutable film revision and emit separate artifacts; serial aggregator validates and records results. Retry only failed/stale chapter IDs.
- Use artifact retention deliberately and clean only disposable workflow artifacts; never delete accepted final videos without approval.
- The repository is public. Do not put private voice, personal data, confidential scripts, API keys, or unreleased production media into public repository files or publicly accessible artifacts. Synthetic-only tests remain in public Actions until an approved private storage boundary exists.
- For real private production assets, storage adapter must target an approved private repository/storage location with least-privilege, short-lived credentials. Do not invent a bucket, secret or paid storage; mark production blocked until an approved safe storage route is available.
- GitHub standard hosted runner usage is free for public repositories per current GitHub documentation; verify current usage limits, artifact retention and applicable account policy before long/parallel production runs. No paid runner assumption.
- Goose and local Windows Worker are optional later adapters; neither is required for v1 acceptance.

## 14. Automatic QC checklist

Mandatory checks include:
- every scene has narration audio, exact duration and at least one sourceRef for factual content;
- each scene duration >0 and ≤25 seconds (split long scenes; chapter can contain many scenes);
- all chapter chunks exist, decode and match expected dimensions/FPS/codecs;
- final duration within target ±10%;
- no black/empty/frozen frames beyond configured threshold;
- all text/captions inside safe area, no clipping, Hindi glyph/matra/conjunct visual checks;
- word captions within ±200 ms of audio timing;
- audio loudness near -16 LUFS (configurable), no clipping/true-peak violation, music ducking and A/V sync within tolerance;
- all sourceRefs and asset refs resolve; exact byte SHA-256 matches; no pending/rejected rights;
- no missing/duplicate chapter or scene IDs, no gap/overlap in timeline, no stale chunk;
- final MP4 and every release asset has SHA-256; QC report itself validates against existing QC schema or a versioned extension;
- publish pack generation is blocked unless all mandatory checks PASS.

## 15. Batch implementation plan and acceptance

### Batch 0 — Blueprint and repo governance (this batch)
- Register this full blueprint, decision log, exact scope, risks, acceptance and branch.
- Audit existing schemas, story/storyboard, assets, GSAP, typography, whisper.cpp and QC; map REUSE / ADAPT / NEW.
- No application runtime changes in Batch 0.
- Acceptance: blueprint and master register committed on feature branch; PR cleanly based on main; exact register diff and SHA recorded.

### Batch 1 — Film contract and deterministic core
- Add film.schema.json; scene-type schemas; film.json sample fixture; strict validator; canonical state machine; revision/hash/approval contracts; derived export CLI.
- Reuse existing Story, Storyboard, Asset Registry, Visual Editing, QC contracts through versioned adapters; do not fork duplicate schemas.
- Tests: valid/invalid manifests, missing sourceRef, unknown scene type, illegal state transition, stale approval, concurrent/stale write rejection, deterministic exports, chapter ID and duration bounds.
- Acceptance: CLI validates and exports a sample film; all deterministic tests pass in local and exact-head hosted workflow; artifact inspected.

### Batch 2 — Research, outline and script gates
- Implement research and LLM adapters, source ledger, minimum-five-source/cross-check policy, quote length enforcement, claim traceability, Hindi outline and narration/script generation.
- Implement GATE 1 and GATE 2 approval workflow, revision-bound approvals, review artifacts and resume behavior.
- If no eligible free model/API/credential exists, use an explicit manual/ChatGPT-assisted adapter that accepts reviewed structured output; do not pretend Actions can call this chat or invent a free cloud model. Record automation limitation and keep adapter replaceable.
- Acceptance: a sample topic produces sources, outline and script with sourceRefs and exactly two working approval stops.

### Batch 3 — Voice/TTS and word timing
- TTS adapter interface; five Hindi sample lines × three candidate engines; license/provenance/cost/resource comparison; select only a verified free/local-compatible engine.
- Generate line audio, audio hashes, word timing, scene durations and audio QC; add retry/cache by line hash.
- Reuse whisper.cpp only for ASR/diagnostic tasks; it is not TTS. Piper is an evaluation candidate, not assumed cloud-ready.
- Acceptance: five-line voice bakeoff report and a real rights-cleared Hindi sample render with timing/QC. If no acceptable engine/model can be legally and reliably used, Batch 3 is BLOCKED rather than mocked.

### Batch 4 — Styles, scene components, stills and GATE 3
- Build both style packs and all eight scene components/props schemas; use current GSAP/HyperFrames/Chromium and asset/character/background registries.
- Produce one still per scene, contact sheet, per-still SHA/provenance and selective regeneration; implement GATE 3.
- Verify fonts, safe areas, Hindi shaping, asset rights and reproducibility.
- Acceptance: fixture film covers all eight scene types across both styles; all scenes have one still; visual review confirms Hindi legibility and gate blocks rendering until approved.

### Batch 5 — Chapter cloud renderer and resumability
- GitHub Actions stage orchestration; chapter matrix job; per-chapter FFmpeg render; concat; artifact manifest; input/output hashes; isolated retries and stale-result protection.
- One chapter per job, max parallel 1 initially. No public real media artifacts; synthetic fixtures only until private storage adapter is approved.
- Acceptance: at least two chapters render to separate chunks; intentionally fail one chapter, retry only that chapter, then concat; ffprobe and SHA evidence inspected.

### Batch 6 — Mix, captions, QC and fail-closed release
- Audio mixing, music ducking, SFX, Chromium captions, final FFmpeg mux; extend QC for loudness, clipping, captions, black/frozen frames, A/V sync, source and rights coverage, final duration and checksums.
- QC fail blocks publish pack; successful result is immutable.
- Acceptance: exact-head hosted 3-minute synthetic Hindi film passes all machine checks and visual/audio inspection; a negative test proves QC fail blocks release.

### Batch 7 — Publish pack, second style and end-to-end acceptance
- Produce 5 title options, description, chapter timestamps, tags, thumbnail concept/output and 3 Shorts cut plans/exports.
- Run the full topic → research → GATE 1 → script → GATE 2 → voice → stills → GATE 3 → chapter render → mix → QC → publish-pack flow on a 3-minute Hindi documentary.
- Verify both style packs, resumability, all artifact hashes and rights ledger; no automatic upload.
- Acceptance: one complete 3-minute Hindi film built in cloud with exactly three human approval gates, QC PASS, inspected MP4, inspected publish pack and repeatable rerun evidence.

## 16. Cross-batch test and evidence rules

For every batch record:
- IMPLEMENTED / INTEGRATED / REUSED;
- exact commit and PR;
- exact-head GitHub Actions run, jobs, tests and artifact;
- downloaded/inspected artifact inventory and SHA-256;
- visual/audio evidence where relevant (not just code tests);
- security/execution-boundary evidence;
- blockers, deferred dependencies and remaining acceptance.
Never report GREEN from code changes, documentation, mocked adapters or unit tests alone. Use GREEN only for the batch's full stated acceptance; otherwise PARTIAL or BLOCKED.

## 17. Risks and open decisions

| Risk / decision | Registered treatment |
|---|---|
| No existing root runtime package/film orchestrator | Batch 1 builds minimal pinned runtime/CLI; do not assume one exists. |
| Research/LLM requires model access | Adapter-first; manual structured fallback if no free, authorized runtime exists; no paid API or new secret. |
| Hindi TTS cloud compatibility and model rights | 5-line × 3-engine bakeoff; no real inference claim until model and license verified. |
| Public repo/artifact confidentiality | Synthetic fixtures only; private production assets need approved private storage. |
| GitHub quota and matrix limits | max-parallel 1; measure before increasing; no paid runners. |
| Remotion licensing | optional only; verify eligibility/terms; GSAP/Chromium + FFmpeg default. |
| Map imagery rights | original/public-domain/licensed map source only; no unlicensed tiles. |
| Font/music/voice/image licensing | rights ledger and fail-closed approval for each asset. |
| Determinism vs generative stages | freeze generation outputs and model/prompt versions; render retries do not regenerate inputs. |
| Chapter job concurrency/state races | immutable film revision, isolated job outputs, single-writer aggregator. |
| Three approvals vs fixes | revision-bound approvals; upstream change invalidates affected approval. |
| Publish request ambiguity | generate pack only; actual upload is out of v1 scope and requires separate authorization. |

## 18. Security, cost and execution boundary

- Public repository; no secrets, personal/private audio, confidential research or private production footage in repo/Actions artifacts.
- GitHub-hosted CPU runner only; start with one worker/concurrency; no GPU/CLIP/PyTorch.
- No paid APIs, paid runner, paid storage, paid model, new credentials, public upload, deployment or auto-publish.
- No changes to `root-media-engine`, BullRoot, broker/trading systems, local laptop, EXZA/Desktop Alsalibi or Goose.
- No destructive cleanup of accepted output.
- Least privilege Actions permissions; pinned actions/dependencies; input validation; path traversal rejection; bounded time/size; artifact retention and cleanup only for disposable runs.
- If a requirement cannot safely run without an unavailable capability, first try an approved no-cost fallback; otherwise mark the exact blocker and ask only for the missing authorization/resource.

## 19. Initial register decision

**Batch 0 status: REGISTERED.** No implementation is claimed by this document.  
**Next action:** implement Batch 0 documentation/register commit and verify it; only then begin Batch 1 on its own feature branch or a separately registered batch branch.  
**Program completion:** only after Batch 7 end-to-end acceptance, not after schemas or workflow green checks alone.
