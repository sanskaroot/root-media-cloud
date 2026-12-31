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
