# Film Studio v1.0 — Batch 2 Detailed Work Register
**Status:** REGISTERED — implementation not started  
**Base main:** `d6e5073edd7bc6d1cd2ccd65843a41db95262977`  
**Scope:** Research source adapters, claim/source trace, Hindi outline/script generation, GATE 1 and GATE 2 approval transport.

## 1. Batch 2 objective
From a topic, create a source-backed research ledger, chapter outline and Hindi narration/scene script. The stage must never invent citations or proceed past GATE 1 / GATE 2 without a verifiable human approval bound to the current film revision.

## 2. Registered provider/tool evaluation

### Research metadata adapters (no API key by default)
- **OpenAlex public API:** keyless basic queries are available; rate limits and daily budget apply. Use metadata, work titles, DOI, publisher and landing-page URL; avoid copying abstracts into narration. Official docs: https://help.openalex.org/api/ and https://help.openalex.org/api/authentication/
- **Crossref public REST API:** no signup/API key required for public access; use one request at a time for query endpoints, respect published rate limits, timeouts and backoff. Do not use the paid Metadata Plus pool. Official docs: https://www.crossref.org/documentation/retrieve-metadata/rest-api/ and https://www.crossref.org/documentation/retrieve-metadata/rest-api/access-and-authentication/
- **Wikipedia/Wikimedia:** reference/discovery only, not the sole authority for a material claim. Extract references and prefer the cited primary/academic/reference sources. Do not treat repeated derivative pages as independent corroboration.
- Dedupe by DOI and normalized canonical URL; keep original publisher landing URLs and metadata. Five records from two metadata APIs that point to the same underlying paper count as one source, not five.

### LLM adapter candidates
- **GitHub Models:** rejected as a current option. GitHub's official docs say GitHub Models was fully retired on 2026-07-30; no playground, model catalog or inference API remains. Official notice: https://docs.github.com/en/github-models
- **Local CPU inference pilot:** evaluate `llama.cpp` with `Qwen2.5-0.5B-Instruct-GGUF` Q4_K_M as a no-key, Apache-2.0 candidate. Official model card states Apache-2.0 and provides the GGUF/llama.cpp route; the official Q4_K_M artifact is approximately 491 MB. Hindi is not explicitly named in the model card's example language list, so Hindi quality is UNKNOWN until measured. Sources: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF and https://github.com/ggml-org/llama.cpp
- The 0.5B model is a **candidate for structured extraction/outline drafting**, not assumed to be good enough for final Hindi narration. Benchmark five Hindi tasks (source-grounded summary, outline, spoken Hindi narration, strict JSON output, refusal to invent unsupported facts). Record model revision, file SHA-256, license, RAM, CPU time and output quality. Use one thread and CPU only.
- If 0.5B quality fails, evaluate a larger quantized Qwen2.5-1.5B-Instruct candidate or a user-approved model adapter. Do not download multiple weights without first recording size, exact revision, checksum and resource impact.
- **Manual ChatGPT-assisted import adapter** is the no-install fallback: structured reviewed JSON can be imported into the same canonical film.json schema. It does not pretend GitHub Actions can invoke this chat model automatically.
- No API key, PAT, cloud LLM credential or paid provider is assumed. Do not request/store new credentials without a separate explicit user decision.

## 3. Research stage contract
Input: `film.json` containing topic/title/language/target duration and optional search hints.  
Output: update canonical `sources[]` and `researchClaims[]`; `sources.json` is a derived export only.

Rules:
- Search at least two independent provider families where useful (e.g. OpenAlex + Crossref; Wikipedia is discovery).
- Collect at least five credible distinct sources when the topic supports them; otherwise mark research PARTIAL and explain why.
- Each source stores URL, title, publisher, author/date when available, access time, sourceKind, claim IDs, short quote (max 15 words), reliability notes and cross-check refs.
- Each material claim has one or more sourceRefs; high-impact or disputed claims require independent corroboration and a confidence label.
- Do not copy abstracts or publisher text into narration. Use short quotations only when necessary and within the 15-word limit.
- Keep query URLs, provider name/version, response metadata, retrieval timestamp and source dedupe key in a research receipt. Raw provider responses are optional diagnostics and never become a second canonical truth.
- Network access only in the research adapter workflow; fixed provider host allowlist, HTTPS only, timeout, response-size bound, JSON content-type check, retry/backoff and maximum request count. No arbitrary user-supplied URL fetch in this batch.
- Fail closed on malformed URLs, redirects to non-allowlisted hosts, response size overflow, invalid JSON, unsupported scheme or unresolved source IDs.

## 4. Outline stage and GATE 1
- Generate ordered chapters with stable IDs, title, one-line goal, key claims, sourceRefs and estimated duration.
- Produce `outline.md` from canonical film.json, not as a separate editable source.
- Review packet includes source ledger, claim cross-check table, unresolved claims, chapter goals and estimated runtime.
- GATE 1 is an explicit user decision. No script generation before approval.
- Approval receipt records gate, decision, reviewer identity, UTC time, exact film revision and canonical content SHA-256.

## 5. Script stage and GATE 2
- Generate Hindi-first spoken narration, short conversational sentences, scene order, allowed scene type, props, visual direction, on-screen text, audio cues and sourceRefs.
- Use only the eight Batch 1 scene types; every factual scene must resolve sourceRefs.
- Script stage leaves durationSec null; actual duration comes from measured voice audio in Batch 3.
- Each chapter has a clear narrative purpose; no unsupported dates, statistics, quotes or claims.
- Script review packet includes narration, scene breakdown, claim-to-source trace, quote-length audit, allowed-scene-type audit and approximate runtime.
- GATE 2 is an explicit user decision. Voice and still generation cannot begin before approval.
- Approval receipt is revision/hash-bound; script changes invalidate the prior GATE 2 receipt and all downstream state.

## 6. Approval transport decision (must be enforceable)
- Preferred v1 transport: create a review pull request containing the derived outline/script review packet and the corresponding canonical film revision. The user approves by merging the gate PR from their authenticated GitHub account; the merge actor and merge commit are recorded in the approval receipt.
- A workflow must verify that the PR is merged, the merge actor is an authorized human (not the automation bot), the reviewed content hash equals the current film gate hash, and the PR contains no unrelated code changes.
- If repository permissions cannot enforce the intended reviewer identity, stop and mark gate transport BLOCKED; do not accept a free-form workflow_dispatch string as proof of identity.
- Gate PRs are review artifacts, not a second canonical data store. After merge, the single-writer aggregator updates film.json with the approval receipt and increments revision only for content edits, not for a gate decision.

## 7. Batch 2 implementation files (target)
- `src/research/providers/openalex.js`
- `src/research/providers/crossref.js`
- `src/research/providers/wikimedia.js`
- `src/research/source-normalize.js`, `source-dedupe.js`, `claim-audit.js`
- `src/research/run-research.js`
- `src/llm/adapter.js`, `src/llm/manual-import.js`, optional `src/llm/llama-cpp.js`
- `src/stages/outline/generate-outline.js`, `src/stages/script/generate-script.js`
- `src/film/gate-review-packet.js`, `src/film/gate-pr.js` or an equivalent safe GitHub approval integration
- `schema/research-receipt.schema.json`, `schema/outline.schema.json`, `schema/script-stage.schema.json` only where Batch 1 canonical schema does not already express the fields; avoid duplicate truth.
- Fixtures and tests for source dedupe, minimum source count, source cross-check, quote limits, unsupported claims, deterministic outline/script structure, gate ordering, approval actor/hash validation, stale gate rejection and resume behavior.
- Pinned CPU-only GitHub Actions workflows for research/outline/script; no broad push trigger and no secret permission unless separately justified.

## 8. Test and acceptance matrix
- Provider adapter tests use committed synthetic fixtures; no test depends on live API uptime.
- A separately controlled manual research smoke test verifies OpenAlex/Crossref responses with low request count and records response time/headers; no rate-limit bypass.
- LLM bakeoff runs five Hindi prompts; check JSON validity, source faithfulness, no fabricated source IDs, spoken Hindi quality, hallucination rate, CPU/RAM/time. A model is not selected on model-card claims alone.
- Research fixture has at least five unique sources; duplicate DOI/URL records collapse; source/claim cross-refs resolve; unsupported claims are rejected or marked disputed.
- Outline export is deterministic and contains chapter goals and claim links.
- Script fixture contains only allowed scene types; every factual scene has sourceRefs; quote text <=15 words; durationSec remains null.
- GATE 1 and GATE 2: cannot skip, cannot approve stale hashes/revisions, cannot approve through bot identity, and downstream stage is blocked until the merge-backed receipt is present.
- Exact-head hosted Actions success, tests, artifact upload/download/inspection, SHA-256, ahead-only PR, mergeability and post-merge main verification.
- No production-ready claim from fixture-only provider mocks or a single model sample.

## 9. Security/cost and limitations
- Research APIs are public and unauthenticated in v1; no API key or email address is required. Respect provider rate limits and terms; no paid tier.
- LLM model weights downloaded only to ephemeral runner storage for the benchmark; do not commit or upload model weights to GitHub artifacts/cache. Pin exact model file revision and SHA before any later production use.
- One CPU worker/thread; no CUDA, GPU, PyTorch or CLIP.
- Source URLs are untrusted data. Provider host allowlist and redirect validation prevent SSRF; never fetch arbitrary source URLs in a workflow.
- No secrets, private scripts, personal voice, private media, paid APIs, public upload or deployment.
- Research quality cannot be guaranteed for every topic using only scholarly metadata APIs. If five independent credible sources are unavailable, report PARTIAL instead of padding.
- A 0.5B model may be inadequate for polished Hindi documentary narration. If it fails the bakeoff, use the manual ChatGPT-assisted import adapter temporarily and register a stronger free model candidate; do not quietly lower quality standards.

## 10. Exit criteria
Batch 2 is GREEN only when:
1. Research adapter produces a deduplicated source ledger with five or more distinct credible sources on an appropriate test topic and a fully linked claim ledger.
2. Hindi outline and script generation pass schema, source and quality checks.
3. GATE 1 and GATE 2 are demonstrably enforceable through authenticated merge-backed approvals and stale approval rejection.
4. Model/provider path is identified honestly as local CPU, manual fallback or BLOCKED; no fictional cloud LLM capability.
5. Exact-head Actions, test logs, artifact inspection, SHA-256, security evidence and post-merge main verification are recorded.

**Batch 2 status: REGISTERED; implementation pending.**


## Pre-outline schema correction — 2026-12-12 (registered before schema change)
- Batch 1's current chapter schema requires at least one scene. That prevents a legitimate Outline-only revision from passing validation before GATE 1, even though scenes are not created until after outline approval.
- Batch 2 will amend the canonical chapter schema to allow `scenes: []` during research/outline draft states. Cross-field invariants will require at least one scene in every chapter once script enters `pending_review` or `approved`.
- This preserves one canonical film.json and does not create a second outline source. The outline PR can contain chapter IDs/titles/goals with empty scene arrays; the script PR fills them.
- Add positive tests for outline draft with empty scenes and negative tests for script review with empty scenes. This is a compatibility correction, not a relaxation of script acceptance.


## Approval revision semantics correction — 2026-12-12 (registered before implementation)
- A single global film revision increments when downstream script/voice/stills data is added. Requiring every approval receipt's revision to equal the latest global revision would incorrectly invalidate an unchanged GATE 1 outline approval as soon as script generation updates the film.
- New rule: a receipt is valid when its recorded revision is not newer than the current film revision **and** its gate-specific content SHA-256 still matches. Any mutation to the gate's own content must use the revision/invalidation helper, which removes that gate's receipt and all downstream receipts.
- Invalidation map: research change removes all approvals; outline change removes all; script change retains outline only; stills change retains outline + script; voice/render/mix/QC/publish-pack changes retain all three content approvals.
- Add tests proving GATE 1 remains valid after script content is added, but is invalidated when outline content changes; GATE 2 remains valid after stills/voice stages only where its script hash is unchanged.


## Implementation snapshot — 2026-12-12 (offline hosted verification pending)

**IMPLEMENTED**
- OpenAlex, Crossref and Wikimedia discovery adapters with fixed HTTPS host allowlist, redirect rejection, timeout, bounded retry, response-size/content-type/JSON checks and no arbitrary URL fetching.
- Stable source IDs, canonical URL normalization (tracking-only parameters removed; meaningful query retained), DOI/URL dedupe and source provenance.
- Research runner updates canonical film.json with source candidates and deliberately leaves research PARTIAL until claim extraction/cross-check is complete.
- Claim audit requires five unique source records, validates reciprocal claim/source links, records cross-check refs, requires two distinct publishers for high-confidence claims and explanatory notes for disputed claims.
- LLM adapter interface, in-memory manual-import fallback and optional llama.cpp CPU adapter that verifies model SHA-256 and schema-validates structured output. No model weights are downloaded or selected.
- Outline/script JSON schemas, prompt builders and stage generators. Outline supports chapter-only records with empty scenes before GATE 1; script generation fills the same chapters with allowed scene types and leaves durationSec null.
- Gate review packet, merge-backed PR metadata verifier and approval receipt recorder. Human identity, exact branch, exact content hash, merge SHA and changed-file allowlist are checked by the helper.
- Batch 1 schema extension: chapter claimRefs/sourceRefs; empty scenes allowed before script review; script review requires scenes.
- Gate revision semantics corrected: downstream additions preserve unchanged upstream approvals by content hash; editing a gate's own content invalidates its receipt.

**LIVE PROVIDER SMOKE**
- Temporary feature-branch-only push trigger was used for one bounded smoke and then removed; workflow restored to manual-only for future live smoke.
- Run `48932012364` SUCCESS on commit `436a7e599af0b50d25945eb2941c439d6d24583a`.
- Topic: history of ancient pyramids. OpenAlex returned 3 metadata candidates; Crossref returned 3; Wikimedia returned 3 reference/discovery candidates. All three provider requests completed without credentials.
- This is connectivity/metadata evidence only; not five-source research acceptance or factual claim validation.

**PENDING**
- Exact-head PR offline Actions for all Film Studio, research, LLM adapter and gate tests; artifact download/inspection; PR merge and post-merge verification.
- Real Hindi LLM quality/resource bakeoff. Qwen2.5-0.5B + llama.cpp remains candidate only; no claim of production Hindi narration.
- Automated GitHub workflow that creates gate PRs and records actual GitHub merge events is not yet wired. The verifier/receipt helper is contract-tested only; until the event integration is proven, GATE 1/2 transport remains PARTIAL.
- No complete research claims, outline/script generated for a real topic, or end-to-end production film is claimed.

**SECURITY:** CPU-only; no API keys, PATs, paid providers, secrets, arbitrary URL fetch, private production media, model weights in repository/artifacts, GPU, deployment or publishing.


## Batch 2 hosted verification and merge record — 2026-12-12

**IMPLEMENTED / INTEGRATED**
- OpenAlex, Crossref and Wikimedia metadata candidate adapters; fixed HTTPS provider allowlist; redirect, timeout, response-size, content-type and JSON checks; bounded retries; source normalization/DOI dedupe.
- Claim audit, source reciprocity, five-source minimum, high-confidence independent-publisher requirement and disputed-claim notes.
- LLM interface, manual import fallback and optional llama.cpp CPU adapter with exact model SHA verification; no model chosen or downloaded.
- Outline/script schemas and generators; outline-only chapter records supported; script requires scenes and uses only the eight scene contracts; scene durations remain null pre-voice.
- Gate review packets and merge-backed approval verification/receipt helper; global revision semantics preserve unchanged upstream gate hashes.
- Canonical film schema extension for chapter claimRefs/sourceRefs and outline-to-script transition.

**TEST EVIDENCE**
- PR #115 merged; merge SHA: `b729dc67d6890a630dc87bd0ed3948a37e097081`.
- Exact PR head: `2e7108e730d0ead2a58c8821ff38ae190aa3b886`.
- Hosted Actions run `48932247855`: SUCCESS; all JSON schemas/fixtures parsed; canonical fixture validator passed; deterministic export diff passed; **57/57 tests PASS, 0 FAIL**.
- Artifact `16597584996`, 49,722 bytes; SHA-256 `fb9c25f229dd28b58de4235e9d018144d0b191e2c6bdbafb753c0d9bc3da0051`; downloaded and inspected: 50 files, all JSON parse, all expected adapters/schemas/tests present, fixture covers all eight scene types.
- Live public-provider smoke run `48932012364`: SUCCESS on `436a7e599af0b50d25945eb2941c439d6d24583a`; OpenAlex 3, Crossref 3, Wikimedia 3 candidates for the ancient-pyramids test topic. This is API connectivity/metadata evidence only.
- Post-merge main verified at `b729dc67d6890a630dc87bd0ed3948a37e097081`; expected research, LLM, outline/script and gate helper files present.
- Compare before merge: ahead-only 78 / behind 0; PR mergeable true.

**SECURITY & EXECUTION-BOUNDARY EVIDENCE**
- CPU-only Ubuntu 24.04, Node 22.19.0; immutable action SHAs; contents:read; public metadata APIs only; no API keys/PATs/secrets; no npm dependencies or model weight download.
- No private scripts/voice/media, paid services, GPU, deployment, publishing, local-device, ROOT Media Engine or BullRoot changes.

**REMAINING BLOCKERS — BATCH 2 NOT GREEN**
1. The 0.5B Hindi LLM quality/resource/license bakeoff has not run. llama.cpp adapter is contract-tested with a synthetic CLI fixture only; no production model selected.
2. Merge-backed approval helper is implemented and contract-tested, but a GitHub Actions event workflow that creates/recognizes real gate PRs, verifies actual merged_by/changed files/body hash and writes the receipt is not yet wired end-to-end.
3. Research API smoke tested metadata discovery only. No real five-source claim ledger, cross-check audit, Hindi outline or script for a real documentary topic has been accepted.

**STATUS:** **PARTIAL — research adapter foundation and outline/script/gate contracts merged; actual LLM selection and live gate workflow remain pending.** Do not claim Batch 2 complete or Film Studio end-to-end ready.
