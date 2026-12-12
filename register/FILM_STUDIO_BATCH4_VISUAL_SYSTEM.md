# Film Studio v1.0 — Batch 4 Visual System and Style Packs

**Status:** REGISTERED — implementation not started.
**Feature branch:** `feat/film-studio-batch4-visual-system-register-first-20261212`
**Exact base:** `eee123b153eb247264cbbeaaf17d0c939696497c` (Batch 5 execution branch head).

## Objective
Implement the two locked Film Studio visual styles and eight locked scene components as deterministic, reusable HTML/SVG renderers. Generate a reviewable 16-cell contact sheet (2 styles × 8 scene types) and prove every component accepts only its matching schema props.

## Locked scope
- Styles: exactly `paper-stage` and `scroll-stone`; no third style.
- Scene types: exactly `title-card`, `narration-still`, `map-pan`, `timeline`, `quote-card`, `stat-counter`, `compare-split`, `outro-card`.
- Canvas: 1280×720, 30fps, Hindi-first, Devanagari-safe typography.
- One canonical props schema per scene type already exists under `schema/scene-types/`; reuse and validate those schemas rather than creating duplicates.
- Reuse Batch 1 canonical `film.json`, approval receipts and the existing Batch 5 HyperFrames/FFmpeg renderer; this batch does not add a final renderer.

## Implementation plan
1. Register the two style token packs (palette, surface, border, typography, spacing and motion defaults).
2. Implement eight scene components with safe text escaping, bounded props, reduced-motion fallback and deterministic HTML/SVG output.
3. Validate scene props against the existing eight schema files; reject unknown style/type/props and missing required assets/source references.
4. Generate a contact-sheet SVG and PNG with all 16 style/type combinations, plus individual HTML/SVG fixture renders.
5. Add visual contract tests for exact style/type inventories, deterministic output, Hindi glyph/text preservation, HTML injection rejection, required props, style token separation and dimensions.
6. Run hosted CPU CI and inspect the contact-sheet artifact and hashes. No production stills or third-party assets are used.

## Acceptance
- Exactly two style packs and eight scene components, with complete 2×8 coverage.
- Each scene validates against its existing schema; unsupported/malformed props fail closed.
- Contact sheet includes all 16 combinations at the expected 16:9 canvas; Devanagari text is readable in rendered samples.
- Deterministic output hashes, escaped untrusted text and no external image/font/network dependencies.
- Exact-head Actions success and artifact download/inspection with SHA-256.
- This is a visual-system fixture acceptance only; real stills, rights and human GATE 3 approval remain separate.

## Security and execution boundaries
- Synthetic text and original vector geometry only; no external images, fonts, maps, logos or copyrighted material.
- CPU-only, one worker, no model downloads, GPU, paid APIs, new credentials, deployment, publishing or local device changes.
- No accepted video or existing production asset is modified/deleted.
- No merge to main; draft feature PR only.

## Reuse / integration
- Reuse `schema/scene-types/*.schema.json`, Batch 1 validator/state machine/approval receipts, Typography Engine and Character/Background asset provenance contracts.
- Reuse Batch 5 HyperFrames/GSAP/FFmpeg path as the downstream render owner; this batch produces scene compositions and visual fixture evidence.
- Existing `production-library/visual-editing` is a separate renderer-neutral shot contract and remains intact; adapt its source/rights validation where useful.

**BATCH 4 STATUS: REGISTERED ONLY.** No implementation or visual acceptance is claimed yet.
