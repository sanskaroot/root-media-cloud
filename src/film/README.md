# Film Studio Contract Core

Batch 1 provides the canonical film document validator and state/gate helpers.

## Commands

```sh
node src/film/validate-film.js films/fixtures/film.valid.json
node src/film/export-derived.js films/fixtures/film.valid.json /tmp/film-derived
node --test tests/film-*.test.js
```

## Design
- `schema/film.schema.json` defines the canonical Film Studio v1 document.
- Eight schemas under `schema/scene-types/` validate the exact v1 scene props.
- `schema-validator.js` implements the bounded, dependency-free schema profile registered in `register/FILM_STUDIO_BATCH1_CONTRACT_CORE.md`; unsupported keywords fail closed. It is not a full general-purpose JSON Schema implementation.
- `validate-invariants.js` enforces cross-document source references, quote length, scene IDs/types/durations, research source minimum, still coverage, approval receipt and publish/QC constraints.
- `state-machine.js` enforces stage prerequisites and content revision invalidation.\n- `chapter-render-receipts.js` hashes the exact chapter + relevant voice/still inputs so changed inputs make old chapter output stale.
- `approval-receipts.js` creates and verifies revision/hash-bound decisions for outline, script and stills only.
- `export-derived.js` creates deterministic `sources.json` and `outline.md` projections; neither is canonical state.

No network calls, TTS, image generation, rendering, private assets or external runtime dependencies are used in this batch.
