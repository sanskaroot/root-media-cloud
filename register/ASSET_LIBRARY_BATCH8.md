# Batch 8 — Asset Library Registry v1

**Status:** Registered before implementation.  
**Repository:** `sanskaroot/root-media-cloud`  
**Base:** Storyboard Engine Batch 7 head `9fc839a2eaa350b67d78a773e80ad448fadac54b`.

## Goal
Provide a versioned, provenance-first registry for assets consumed by later production engines. The registry validates metadata and rights; it does not create, download or render assets.

## Planned files
- `production-library/asset-library/asset-manifest.v1.schema.json`
- `production-library/asset-library/validate-manifest.js`
- `production-library/asset-library/test-manifest.js`
- `production-library/asset-library/fixtures/synthetic-circle.svg`
- `production-library/asset-library/fixtures/manifest.v1.json`
- `production-library/asset-library/README.md`
- `.github/workflows/asset-library-batch8.yml`

## Contract
Manifest has schema version, manifest ID and bounded asset list. Each asset has stable ID, role, media type, SHA-256, source kind/reference, license ID, attribution, commercial-use/redistribution flags and rights-review status.

## Rights rules
- Every asset requires source provenance and a license identifier.
- Rights flags are explicit booleans.
- Commercial use or redistribution is permitted only when review status is `approved`.
- Pending/rejected assets remain recorded but cannot be marked commercially usable or redistributable.
- Third-party assets require attribution text; this contract does not replace per-asset legal review.

## Tests
Cover valid synthetic fixture, exact checksum, duplicate IDs, invalid checksum, missing provenance/license, invalid role/media type, unknown properties, unreviewed/rejected rights, and attribution requirements.

## Execution and safety
Node.js on Ubuntu GitHub-hosted runner, CPU-only, concurrency one, no dependency install, no network services or secrets. The fixture is a tiny original SVG. No third-party asset bundles, private media, fonts, voice samples, TTS/ASR, rendering, publishing, paid services or external storage. No ROOT Media Engine/Worker or BullRoot changes.

## Acceptance
Register-first commit precedes implementation; local and hosted contract tests pass. Rights are never inferred from file format or source name; production use requires explicit per-asset review.
