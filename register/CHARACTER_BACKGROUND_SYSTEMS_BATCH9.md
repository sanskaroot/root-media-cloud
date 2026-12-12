# Batch 9 — Character and Background Systems v1

**Status:** Clean-mainline refresh; implementation reapplied after Asset Registry v1 merge. New exact-head verification pending.  
**Repository:** sanskaroot/root-media-cloud  
**Base:** Asset Registry v1 merged main a419f27a0e9909c185bc521f1851010ccd7b9c0e.

## Goal
Create typed Character and Background records that reference existing Asset Library IDs. These are reusable production metadata contracts, not art-generation or animation engines.

## Planned files
- production-library/character-system/character.v1.schema.json
- production-library/character-system/validate-character.js
- production-library/character-system/test-character.js
- production-library/character-system/fixtures/character-manifest.v1.json
- production-library/background-system/background.v1.schema.json
- production-library/background-system/validate-background.js
- production-library/background-system/test-background.js
- production-library/background-system/fixtures/background-manifest.v1.json
- shared synthetic SVG fixtures and checksum-backed asset manifest.

## Character contract
Character ID, display name, visual style, primary character asset ID, expression asset IDs, and allowed scene roles. Every referenced asset must exist in the supplied Asset Manifest and have role character.

## Background contract
Background ID, display name, environment type, primary background asset ID, ordered background layer asset IDs and parallax factors in the range 0..1. Every referenced asset must exist and have role background. Layer order must be contiguous and unique.

## Tests
Valid character/background records, missing assets, wrong asset roles, duplicate IDs, invalid style/environment, duplicate/missing layer order, out-of-range parallax, unknown properties, checksum mismatch and exact fixture verification.

## Execution
Node.js on GitHub-hosted Ubuntu, CPU-only, one worker, no dependencies. Reuse Asset Library workflow and add conditional tests for both systems. Upload evidence with short retention.

## Safety and ownership
Asset Library remains the source of truth for provenance, checksum and rights status. This batch includes only original synthetic SVG fixtures. No third-party art, image generation, animation, camera, audio, TTS/ASR, captions, rendering, publishing, private lesson media, paid APIs, credentials, ROOT Media Engine/Worker or BullRoot changes.

## Acceptance
Register-first commit before implementation; exact checksum and reference validation; local and hosted tests pass. Assets with pending rights status are not approved for commercial production.
