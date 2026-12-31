# Sanskaroot Thematic Footage Library — Asset Catalog & Reuse System

- **Task ID:** RME-THEMATIC-FOOTAGE-LIBRARY-20261231
- **Date:** 2026-12-31
- **Status:** REGISTERED — NOT IMPLEMENTED
- **Repository:** sanskaroot/root-media-cloud
- **Protocol:** Register first → Work second → Result third
- **Storage concept:** Themed GitHub Releases for approved raw/master footage, with a searchable catalog/manifest in the repository. This is a proposed first implementation, not yet tested or deployed.

## 1. Vision

Build a growing, reusable Sanskaroot Cinematic Footage Library. Every production can contribute newly created, cleared footage to a well-organized thematic collection. Future videos search the library first; reuse a suitable existing clip or segment when it meets the visual, editorial, technical and rights requirements; generate new footage only when the library has no suitable match.

The library is a compounding production asset: each video can enrich the collection, reducing repeated creation effort and improving consistency over time.

## 2. Core principles

- **Search before generate:** every new storyboard shot triggers a library search before new footage creation.
- **Reuse only when suitable:** topical similarity alone is insufficient. The shot must match the intended meaning, factual context, camera/framing, motion, quality, aspect ratio, duration and rights.
- **Preserve originals:** raw/master footage is immutable. Edits, transcodes, crops, colour grades, captions and final exports are derivatives linked to the source asset.
- **Theme + metadata:** use a shallow thematic collection structure; metadata and tags provide cross-theme discovery. One asset may belong to multiple thematic collections without duplicating the binary.
- **Correct names and stable IDs:** filenames are descriptive and predictable, but the asset ID and catalog record are the durable identity.
- **Rights before reuse:** no asset may be used unless its owner/source, licence/permission, attribution, restrictions, territory/channel, expiry and allowed modifications are recorded and checked.
- **No waste:** if a suitable asset exists, reuse it; do not regenerate merely for convenience. If no suitable cleared asset exists, create a new one and add it to the library after QC.
- **Evidence-based growth:** only quality-checked, rights-cleared, checksum-verified assets enter the reusable/approved catalog.

## 3. Thematic taxonomy (initial proposal)

Start with a controlled, expandable vocabulary; do not create an unlimited folder tree.

- Infrastructure & Engineering: bridges, roads, railways, buildings, power, factories, machines.
- Science & Physics: atoms, energy, space, chemistry, experiments, materials.
- Health & Human Biology: anatomy, organs, cells, public health, medical mechanisms.
- Nature & Environment: forests, rivers, oceans, wildlife, climate, agriculture.
- Technology & Computing: devices, networks, AI, data centres, cybersecurity, software.
- Finance & Economy: banking, payments, markets, trade, manufacturing, logistics.
- History & Culture: historical places, heritage, archaeology, cultural processes.
- Society & Daily Life: education, homes, transport, work, public services.
- Food & Agriculture: ingredients, cooking processes, farms, nutrition, supply chains.
- Abstract & Motion Graphics: particles, transitions, maps, diagrams, generic loops.

Each asset can have one primary theme and multiple secondary tags. Add a new theme only when repeated assets justify it. Use subthemes/tags for narrower concepts rather than deep folders.

## 4. Storage, releases and catalog architecture

Proposed separation of responsibilities:
1. **Binary storage:** GitHub Releases hold versioned, immutable footage packs or thematic collections and their original master files. Large media must not be committed to normal Git history.
2. **Catalog/index:** repository-tracked JSON or JSONL manifest records stable asset IDs, descriptive metadata, Release tag/asset filename, download location, checksums and rights.
3. **Previews/proxies:** small preview files or proxy clips may be generated for fast review. They are derivatives, never substitutes for the preserved master.
4. **Search layer:** an index/search utility reads catalog metadata and returns candidate assets with preview, source link, time range and reuse status.
5. **Asset ledger:** every generated, ingested, reused or derived clip has traceable lineage.

Do not assume GitHub Releases alone provide semantic search. The catalog is mandatory. Do not put huge raw binaries into Git commits. Before implementation, verify current GitHub Release asset constraints, repository policy, storage/retention suitability and whether a later object-storage backend is needed. Keep storage backend abstract so the catalog is not locked to Releases forever.

## 5. Naming convention and stable identity

Suggested file naming:
`THEME_SUBTHEME_SUBJECT_SHOTTYPE_CAMERA_VARIANT_YYYYMMDD_v001.ext`

Examples:
- `INFRA_BRIDGE_HOWRAH_WIDE_AERIAL_20261231_v001.mp4`
- `SCIENCE_ATOM_ELECTRON_ORBIT_MACRO_20261231_v001.webm`
- `NATURE_RIVER_FLOWING_LOWANGLE_20261231_v001.mp4`

Rules:
- lowercase or uppercase consistently; ASCII-safe; underscores; no ambiguous names like final-final-new.
- Asset ID is stable and independent of filename, for example `RME-FOOTAGE-INFRA-BRIDGE-000001`.
- New edit = new version/derivative record, not silent overwrite.
- Keep the original filename in provenance metadata if ingested from elsewhere.

## 6. Required catalog metadata

Minimum required fields before an asset becomes searchable for reuse:
- asset_id; canonical_title; filename; primary_theme; subtheme; descriptive_tags.
- visual_description; subject/entities; action/motion; environment; shot_type; camera_angle/movement.
- duration; width; height; aspect_ratio; fps; codec/container; audio_present; alpha/transparency.
- language and transcript/spoken keywords when applicable.
- source_type (original Blender render, original camera footage, licensed stock, public-domain, user-provided, etc.).
- creator/owner; source URL or project/source reference; created_at/ingested_at.
- rights_status; licence/permission evidence; attribution text/link; allowed commercial use; allowed modification; allowed channels/territories; expiry/review date; talent/property releases if applicable.
- lifecycle_status (RAW, QC_PENDING, APPROVED_REUSABLE, RESTRICTED, EXPIRED, ARCHIVED, REJECTED).
- quality/QC result; factual validation reference if the footage depicts a real-world factual subject.
- master file location; Release tag; Release asset name; SHA-256; file size.
- preview/proxy location; source-to-derivative relationship; in/out timecodes for reusable subclips.
- usage history (projects, videos, scenes, reuse count) and notes.

Keep the mandatory upload form short enough to use; enrich optional visual tags and transcript data automatically where feasible. Controlled vocabularies should be used for theme, status, source type, licence type and shot type.

## 7. Search-before-generate workflow

For each storyboard shot:
1. Convert the shot brief into search terms: subject, action, environment, visual concept, theme, synonyms and Hindi/English variants.
2. Search structured metadata first (theme, tags, shot type, duration, aspect ratio, camera, rights and status).
3. Search descriptive text/transcripts and, when available, visual embeddings or AI-generated scene/object tags.
4. Return candidate clips with preview, asset ID, source, duration, resolution, camera, exact in/out ranges, rights and QC status.
5. Rank candidates by: semantic/visual match, narrative correctness, factual suitability, camera/composition, motion, quality/resolution, aspect ratio/duration, reuse rights and technical compatibility.
6. Require an explicit threshold and review for uncertain matches. Do not select an asset solely because its filename contains a keyword.
7. If a suitable APPROVED_REUSABLE asset exists, reuse its exact approved source or an approved subclip; record the project and in/out points in usage history.
8. If no suitable asset exists, mark a documented search miss and create a new shot using the approved production lane (Blender, existing 2D/2.5D engine or another explicitly approved source).
9. QC the new clip, verify rights/provenance and SHA-256, then add it to the appropriate theme collection and catalog.
10. Update the catalog and search index, then verify the new asset can be found by its canonical name, theme, tags and natural-language description.

The library search must happen after storyboard shot planning and before deciding that a shot needs fresh creation. A failed search should be logged to improve taxonomy and reveal collection gaps.

## 8. Reuse decision and safety gates

An asset is reusable only when all applicable checks pass:
- Meaning and factual context are correct; no misleading visual analogy.
- Rights status allows the intended commercial use, edits, platform, territory and duration.
- No expired licence, restricted music, un-cleared talent, visible third-party marks or conflicting brand rights.
- Adequate resolution, frame rate, motion, camera, duration and orientation for the target scene.
- No watermarks, corruption, unwanted text or quality defects.
- Hash matches the catalog; master has not been silently replaced.
- The source is not an unlicensed download from YouTube or another creator's work. Publicly viewable does not mean reusable.
- Creative Commons conditions are checked individually; for example CC BY requires appropriate attribution and notice of changes, while NC/ND/SA terms need a separate compatibility review for the intended use.

If any required rights or provenance field is unknown, classify the asset RESTRICTED / NOT FOR REUSE until resolved.

## 9. Ingest, QC, versioning and archive

- New footage enters RAW or QC_PENDING, never directly into APPROVED_REUSABLE.
- Verify full media decode, ffprobe metadata, expected duration/frame count, resolution/fps, audio/alpha properties, visual defects and SHA-256.
- Preserve the original/master; create proxies and formats as derivatives with explicit parent IDs.
- Detect exact duplicates by SHA-256. Perceptual/video similarity may identify near-duplicates for human review, but must not auto-delete.
- Keep old versions and source lineage. Do not overwrite a master or approved derivative silently.
- Expired/restricted assets disappear from default reuse search but remain visible to authorized library maintainers.
- Archive rather than delete assets that retain historical, legal or reuse value. Deletion requires explicit retention policy and approval.
- Recheck rights expiry and outdated factual/branding content before reuse.

## 10. Growth loop and operating metrics

Every production follows:
**Storyboard shot → Search library → Reuse approved match OR document miss → Create new footage → QC + rights check → Release + catalog → Re-index → Available to future videos.**

Track:
- Search hit rate and empty-search rate.
- Reuse rate: shots served by existing approved assets vs newly generated shots.
- Time/cost avoided through reuse (measured, not guessed).
- New assets accepted/rejected per production.
- Duplicate/near-duplicate rate.
- Percentage of reusable assets with complete rights/provenance and verified hashes.
- Search-to-preview and search-to-selection time.
- Assets by theme, age, quality status and usage count.
- Rights-expiry violations and blocked reuse attempts (target zero).

Do not optimize for raw library size. A smaller, searchable, high-quality, rights-cleared library is more valuable than a large untrusted dump.

## 11. Initial implementation stages (not yet authorized)

1. Audit existing Releases and current media assets; inventory only, no deletion or reorganization.
2. Design the theme vocabulary, JSON/JSONL catalog schema, stable ID and filename validator.
3. Define Release pack strategy and test GitHub storage constraints; do not commit raw videos into Git history.
4. Build a read-only search proof-of-concept over catalog metadata.
5. Build an ingest validator that checks required metadata, rights fields, media properties and checksums.
6. Pilot with a small, manually approved set from one or two themes.
7. Test search-before-generate using a real storyboard and measure match quality.
8. Add new footage only after QC and rights verification.
9. Evaluate whether GitHub Releases remain suitable as the binary store; retain an abstraction for a future storage backend.
10. Only after evidence and separate user approval, integrate library search and ingest into the RME production workflow.

## 12. Security, rights and cost boundaries

- Free-first; no paid DAM, cloud storage, AI vision API, commercial stock subscription or new credentials without explicit approval.
- No unlicensed scraping or downloading from YouTube/social platforms.
- Store licence proof, source URL and attribution requirements with the asset; never infer rights from a “free download” label.
- Use least-privilege GitHub permissions. Avoid public exposure of private, unreleased, personal or licensed-restricted assets.
- Never log secrets or publish restricted media in a public Release.
- Do not delete old releases or assets as part of initial library work. Inventory and verify first; destructive cleanup needs separate explicit approval.
- Keep a backup/restore plan and checksum verification for every move.
- No production auto-reuse until rights, quality and matching gates are implemented and tested.

## 13. Result record — pending implementation

- **REGISTERED:** concept, taxonomy, storage/catalog split, metadata schema, search-before-generate, reuse gate, ingest/QC, rights governance and growth metrics.
- **IMPLEMENTED:** none.
- **INTEGRATED:** none.
- **TEST EVIDENCE:** research and registration only; no live Release inventory, catalog, search index, upload, or retrieval test has been run.
- **SECURITY & EXECUTION-BOUNDARY:** no asset uploaded/downloaded, no Release changed, no licence inferred, no workflow dispatched, no paid service used, no existing asset deleted.
- **STATUS:** REGISTERED / NOT IMPLEMENTED.
- **BLOCKERS / NEXT GATE:** after the current v7.5 R&D and script-specific planning gates, approve a small theme pilot and verify GitHub Release storage suitability before implementation.


## 14. Render-time asset resolver — catalog path / asset ID to automatic footage retrieval

**User-requested design decision (2026-12-31):** The library must not be a separate manual browsing step that slows production. During a render request, the production manifest/storyboard will identify the required library asset (preferably by stable `asset_id`, with an optional catalog/manifest path). The render workflow will resolve that reference, retrieve the exact approved footage from its registered storage location, verify it, stage it for the renderer and use it at the specified shot/time range. This is intended to reduce repeated generation and shorten render preparation.

### 14.1 Authoritative catalog and proposed repository layout

- Proposed catalog path: `assets/catalog/footage.jsonl` (one JSON object per line) or a versioned JSON file if a single-file schema is more practical.
- Proposed supporting files:
  - `assets/catalog/schema/footage-asset.schema.json` — machine validation schema.
  - `assets/catalog/taxonomy.json` — approved theme, subtheme, shot-type and lifecycle vocabularies.
  - `assets/catalog/README.md` — contributor and maintenance rules.
  - `tools/footage-library/search.py` — deterministic metadata search.
  - `tools/footage-library/resolve.py` — asset reference resolver and verified download/staging.
  - `tools/footage-library/validate.py` — manifest, metadata and media validation.
  - `assets/catalog/usage/…` — project/shot usage records, subject to a later schema decision.
- These are proposed paths, not claims that files or tools already exist. Do not create them until the implementation gate is approved.
- GitHub Releases remain a proposed binary store only until size, per-file limits, retention, download reliability, rate limits and repository suitability are tested. Keep the resolver storage-provider-neutral.

### 14.2 JSON catalog record contract

Every record must have a stable ID and enough data to locate, authenticate, authorize and use the master. Minimum machine-readable shape (illustrative; final schema must be versioned and validated):

```json
{
  "schema_version": "1.0",
  "asset_id": "RME-FOOTAGE-INFRA-BRIDGE-000001",
  "canonical_title": "Howrah Bridge wide establishing shot",
  "filename": "INFRA_BRIDGE_HOWRAH_WIDE_AERIAL_20261231_v001.mp4",
  "theme": "infrastructure_engineering",
  "subthemes": ["bridges", "transport"],
  "tags": ["howrah bridge", "steel bridge", "river", "kolkata"],
  "visual_description": "Wide moving aerial-style CGI establishing shot of a steel bridge over a river",
  "source": {
    "type": "original_cgi",
    "project_id": "RME-PROJECT-EXAMPLE",
    "creator": "Sanskaroot",
    "source_url": null
  },
  "rights": {
    "status": "original_owned",
    "commercial_use": true,
    "modification_allowed": true,
    "attribution_required": false,
    "evidence_ref": "project-source-record",
    "expires_at": null
  },
  "technical": {
    "duration_seconds": 15.0,
    "width": 1920,
    "height": 1080,
    "fps": 30,
    "codec": "h264",
    "container": "mp4",
    "audio_present": false,
    "alpha": false
  },
  "storage": {
    "provider": "github_release",
    "release_tag": "thematic-footage-infra-v001",
    "asset_name": "INFRA_BRIDGE_HOWRAH_WIDE_AERIAL_20261231_v001.mp4",
    "download_url": "https://github.com/sanskaroot/root-media-cloud/releases/download/thematic-footage-infra-v001/INFRA_BRIDGE_HOWRAH_WIDE_AERIAL_20261231_v001.mp4",
    "size_bytes": 12345678,
    "sha256": "REPLACE_WITH_VERIFIED_64_HEX_SHA256"
  },
  "qc": {
    "lifecycle_status": "APPROVED_REUSABLE",
    "decode_pass": true,
    "visual_review": "approved",
    "rights_review": "approved",
    "reviewed_at": "2026-12-31"
  },
  "usable_ranges": [
    {
      "range_id": "RANGE-001",
      "in_seconds": 1.0,
      "out_seconds": 8.5,
      "description": "Bridge wide establishing movement"
    }
  ],
  "lineage": {
    "parent_asset_id": null,
    "derivative_type": "master"
  },
  "usage": {
    "project_ids": [],
    "reuse_count": 0
  }
}
```

- Placeholder values in this example are not real asset evidence. A record cannot enter `APPROVED_REUSABLE` until real file size, SHA-256, technical data, rights evidence and QC results are verified.
- JSON Schema must reject missing identity, storage, checksum, rights or QC fields; invalid enum values; malformed hashes; negative durations; invalid time ranges; and inconsistent in/out points.
- Keep credentials and private tokens out of catalog records. A public download URL is permitted only for a public, rights-cleared Release asset.

### 14.3 Render request / storyboard shot reference contract

- Each storyboard shot may specify `asset_id` plus an optional approved `range_id` or in/out timecodes. Stable ID is preferred over hard-coded URL or filename.
- A human may supply a catalog path or a direct asset reference in the render request. The resolver must still look up the record and enforce the same status, rights, checksum and technical gates.
- Example shot reference:

```json
{
  "shot_id": "SCENE-03-SHOT-02",
  "asset_ref": {
    "catalog": "assets/catalog/footage.jsonl",
    "asset_id": "RME-FOOTAGE-INFRA-BRIDGE-000001",
    "range_id": "RANGE-001"
  },
  "fit_mode": "contain_or_crop_after_review",
  "fallback": "search_library_then_generate"
}
```

- Do not treat a user-supplied filesystem path as trusted merely because it exists. Resolve paths inside the checked-out workspace or an explicitly allowed staging directory; reject traversal, symlinks escaping the workspace, unknown hosts and arbitrary shell/URL input.
- If no asset ID is supplied, the pre-render planner can run catalog search from the storyboard brief and propose candidates. The production manifest must record the selected asset ID and exact range before render begins.

### 14.4 Render-time resolution sequence

1. Read and validate the production manifest and the exact catalog version/commit it references.
2. For each shot, resolve `asset_id` to exactly one catalog record; reject ambiguous or missing IDs.
3. Confirm lifecycle is `APPROVED_REUSABLE`; confirm rights, intended platform/commercial use, territory, attribution and expiry.
4. Confirm requested range exists and is within the media duration; validate aspect ratio, resolution, frame rate, codec and audio expectations against the shot.
5. Retrieve the exact Release asset (or configured storage-provider object) using a least-privilege, read-only mechanism. Never download by fuzzy filename or “latest release” guess.
6. Stage the file in a job-scoped temporary directory, not Git history or a public artifact by default.
7. Verify byte size and SHA-256 against the catalog before use; run ffprobe and a decode check. Fail closed on mismatch, unavailable asset, invalid rights, expired licence or corrupt media.
8. Expose only the verified staged path to the renderer (for example, a job-local resolved path recorded in a generated resolution manifest). The renderer consumes that path and the approved in/out range.
9. Use FFmpeg/HyperFrames/GSAP or the approved rendering lane to trim, conform, composite and assemble the shot. Preserve the source master; all generated trims/encodes remain derivatives.
10. Write a render report mapping each storyboard shot to asset ID, catalog version, Release tag/name, SHA-256, in/out points, output derivative and QC status.
11. Append usage history only after a successful render and verify that the usage record is committed without changing the immutable master.
12. If resolution fails, stop that shot or the full job according to an explicit failure policy. Do not silently substitute a similar clip or call a paid generation service. A documented search miss may route to the already-approved new-footage lane.

### 14.5 Performance and caching rules

- Download only assets selected for the current production; never pull the entire library into every render job.
- Resolve all shot references in a preflight stage and download unique assets once per job, even if several shots reuse the same source.
- Use a job-local cache keyed by `asset_id + sha256`; reuse the staged file within that job. Cache hits must still validate the expected checksum.
- Cross-run persistent caching is optional and must be evaluated against GitHub Actions cache limits, eviction behavior and security. It must never become the source of truth; catalog + SHA-256 remain authoritative.
- Prefer small proxy/preview files for human selection and preserve high-quality masters for final render. Do not download a master merely to show a preview.
- Parallel downloads may be added only with bounded concurrency, retry/backoff and API rate-limit handling. Avoid repeated downloads on workflow retries where a verified cache is available.
- Record download time, cache hit/miss, bytes transferred and asset-resolution time to prove whether the system actually speeds production.
- If the same approved asset is already staged and verified in the job, later shots should reference the staged copy rather than download it again.

### 14.6 Failure policy and security boundaries

- Missing catalog record, duplicate ID, unapproved/restricted/expired asset, missing rights evidence, checksum mismatch, unsafe path, unsupported media or out-of-bounds timecode = hard failure for that asset; no silent bypass.
- No arbitrary URL fetch, shell interpolation, path traversal or untrusted redirect. Allow only the configured storage provider and validated Release asset identifiers.
- Prefer GitHub's release metadata/API to resolve exact asset IDs and names. Do not rely on an unverified URL copied into a manifest; compare repository, release tag, asset name, size and checksum.
- Use read-only GitHub permissions for retrieval. Never expose tokens in command lines, logs, workflow summaries or render reports.
- Private Releases require a secure authenticated download path; never make them public to simplify retrieval.
- Rights status and QC are independent gates: a technically good clip with unknown rights is not reusable; a licensed clip with failed QC is not reusable.
- New footage created because of a search miss remains RAW/QC_PENDING until validated; it must not be automatically reused in the same or later production before approval.
- Never silently replace a referenced asset version. A changed master receives a new version/asset record and checksum.

### 14.7 Acceptance tests for the resolver and renderer integration

Before production integration, demonstrate:
1. A known approved asset resolves by stable ID from the pinned catalog version.
2. A storyboard shot resolves a valid range and produces the expected local staged path.
3. Two shots referencing the same asset download it once per job and reuse the verified staged copy.
4. SHA-256 and file-size match; deliberate checksum mismatch fails closed.
5. Unknown ID, duplicate ID, expired/restricted rights, missing rights evidence and QC_PENDING status all fail closed.
6. Unsafe path, arbitrary URL, wrong repository/release, missing asset and HTTP/API error fail closed.
7. Invalid/negative/out-of-bounds timecodes are rejected.
8. A valid resolved asset is consumed by a render-only test without invoking TTS or any new footage-generation step.
9. Render report maps shot → asset ID → exact source/range → derivative and records cache/download metrics.
10. A documented search miss is distinguishable from a download or rights failure; only a genuine no-match may route to approved new-footage creation.
11. Re-running a render job does not regenerate footage or TTS and does not re-download an already verified job-local asset.
12. End-to-end benchmark compares the same storyboard with and without reuse, reporting render-preparation time, download time, generation steps avoided, bytes transferred and final QC.

### 14.8 Implementation phases and gates

- **Phase A — Catalog foundation:** finalize schema, taxonomy and validator; audit existing Releases read-only; confirm storage limits and exact asset inventory.
- **Phase B — Search CLI:** deterministic search by theme, tags, description, technical filters and bilingual synonyms; output machine-readable JSON with candidate IDs and reasons.
- **Phase C — Resolver CLI:** resolve one approved ID, retrieve exact binary, verify SHA-256/size/rights/QC and produce a local resolution manifest.
- **Phase D — Render-manifest integration:** allow shot-level asset references and pinned catalog revision; preflight all assets; expose verified local paths to existing render workflows.
- **Phase E — Reuse pilot:** use a small approved theme collection and one real storyboard; prove reuse, one-download-per-job caching, render-only operation and fail-closed cases.
- **Phase F — Production integration:** only after test evidence and separate approval, integrate search/resolver into Root Media Cloud render workflows. Preserve existing TTS cache and never regenerate voice/footage on render retry.
- Register-first remains mandatory for each phase. No phase is implied to be authorized merely because this design is registered.

## 15. Updated result record — design extension only

- **REGISTERED:** render-time JSON catalog contract; stable asset-ID references in storyboard/render manifests; catalog-path resolution; exact Release asset retrieval; SHA-256/size verification; job-local staging and deduplicated caching; shot-level in/out range support; render report and usage lineage; fail-closed security and rights gates; acceptance tests and phased integration.
- **IMPLEMENTED:** none. No JSON catalog, JSON Schema, search CLI, resolver, workflow, render integration or cache has been created by this update.
- **INTEGRATED:** none. Existing render workflows remain unchanged.
- **REUSED:** none. No footage was retrieved or rendered.
- **TEST EVIDENCE:** GitHub register text update/readback only; no runtime, download, cache, render or benchmark test.
- **SECURITY & EXECUTION-BOUNDARY:** no Release asset downloaded/uploaded/deleted; no credentials or paid services; no workflow dispatched; no path or URL trusted without validation; rights and checksum checks are mandatory design gates.
- **STATUS:** REGISTERED / NOT IMPLEMENTED / NOT INTEGRATED.
- **BLOCKERS / NEXT GATE:** finalize the schema and audit current Releases read-only; verify Release storage suitability; then seek approval for a small one-theme resolver + render-only pilot. Do not begin production integration until the pilot passes.


## 16. Revised execution priority — produce the current video first; build JSON library second

**User sequencing decision (2026-12-31):** The JSON catalog, semantic search engine and render-time asset resolver are explicitly deferred to the SECOND stage. Do not start JSON/library implementation now. The immediate priority is to produce the current video using the registered sentence-to-scene visual production approach. Only after the video-specific visual assets have been generated, rendered and QC-approved will we use those actual assets to seed and design the reusable thematic library and its JSON catalog.

### 16.1 Stage 1 — current video: sentence-to-visual asset production

- Treat the approved narration/script and its sentence/semantic-beat breakdown as the source of truth. Do not generate arbitrary images unrelated to the narration.
- For each sentence or meaningful semantic beat, plan a distinct, relevant visual scene/shot. A sentence may require one visual or multiple shots when the meaning changes; avoid creating one image for every spoken word.
- Prepare a shot/asset manifest before generation: scene ID, sentence/narration cue, viewer takeaway, subject, action, environment, composition, camera/framing, visual style, target aspect ratio, expected duration, transition and output format.
- Generate/render the visual asset in the fastest suitable approved lane. Prefer lightweight 2D/2.5D, SVG/CSS/Canvas or other efficient scene methods when they meet the visual brief; use Blender only where a genuine 3D scene or camera view adds value. Do not make every sentence a heavy 3D render.
- Choose output format per asset requirement:
  - **PNG** as a lossless still/master where quality, transparency, compositing or downstream editing requires it.
  - **WebP** for compact still-image delivery/previews where supported and visually sufficient.
  - Animated WebP or a video clip only when actual motion is needed and the render/edit pipeline supports it reliably.
  - Keep source/project files where practical so an asset can be revised without regenerating unrelated assets.
- Do not blindly create PNG and WebP duplicates for every shot. Generate the minimum formats needed for the scene and pipeline; derive optimized variants from the approved master when appropriate.
- Maintain consistent visual continuity across the video: subject identity, scene geography, lighting, palette, scale and style. Reuse a visual within the same video only when the storyboard calls for continuity, not as a shortcut that creates repetitive scenes.
- Assemble stills/scene assets into moving shots using the existing approved render lane (FFmpeg, HyperFrames/GSAP and other registered components). Use camera moves, parallax, transitions and other motion only where they support the narration; do not present a static slideshow as a finished cinematic video.
- Keep voice/TTS generation separate from visual render. Reuse any already approved/cached voice; a visual render retry must not regenerate TTS.
- Run per-asset and final-video QC: file integrity, dimensions, aspect ratio, format decode, visual defects, sentence-to-scene relevance, continuity, timing/sync and final playback review.

### 16.2 Stage 1 deliverables and evidence

- Approved script/storyboard and sentence/semantic-beat shot manifest.
- Generated/rendered image or scene assets with descriptive filenames and scene IDs.
- Format decision recorded per asset (PNG/WebP/other) with reason.
- Source/master and derivative relationships preserved where applicable.
- Final assembled video and QC report.
- Inventory of the actual assets produced, including filenames, dimensions, format, size, checksum, scene association and reuse/rights provenance.
- No JSON catalog or search engine is required to complete Stage 1.

### 16.3 Stage 2 — after Stage 1: create the reusable thematic library

- Start only after Stage 1 assets exist and have passed QC; do not block current video production on library engineering.
- Review the actual generated assets and classify only suitable reusable masters/derivatives into themes and subthemes.
- Use the produced assets to validate the catalog schema against real files rather than designing an overlarge abstract schema first.
- Then implement the JSON/JSONL catalog, schema validator, deterministic search engine and stable asset IDs.
- Record actual file metadata, SHA-256, scene descriptions, tags, formats, source/rights, QC, storage location and lineage.
- Build the render-time resolver in the subsequent integration stage: a future render manifest points to catalog path + asset ID + optional approved range; resolver fetches the exact asset, verifies it and passes the local verified path to the renderer.
- Run the one-theme pilot and acceptance tests before integrating the resolver into production render workflows.
- Do not assume every generated image automatically qualifies as a reusable library asset; rights, quality, provenance and general reuse suitability must be checked.

### 16.4 Priority and scope lock

- **NOW:** current video script/storyboard → sentence/semantic-beat visual planning → fast suitable PNG/WebP/scene generation → motion assembly → QC.
- **LATER / SECOND STAGE:** thematic asset inventory → JSON/JSONL library → search engine → asset resolver → render integration.
- No JSON implementation, library migration, search CLI or resolver work should interrupt or delay the current video unless the user changes this priority.
- Existing register sections describing JSON architecture remain the target Stage 2 design, but this sequencing addendum takes precedence wherever earlier wording could be read as requiring JSON implementation before current-video production.

**Updated status:** SEQUENCING REGISTERED. Stage 1 visual production is the immediate priority; Stage 2 JSON library is deferred. This registration itself does not claim that any new image, scene, video, catalog or workflow has been generated or implemented.
