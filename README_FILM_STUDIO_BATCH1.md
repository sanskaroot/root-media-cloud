# Film Studio Batch 1 — Contract Core

CPU-only contract foundation for the Film Studio pipeline. Defines the canonical film manifest, scene props contracts, validation/invariants, stage transitions, revision-bound approvals and deterministic derived exports.

## Run tests
```sh
node --test tests/film-studio-batch1.test.js
```

## Validate a film manifest
```sh
node src/film/validate-film.js films/fixtures/film.valid.json
```

## Export derived research and outline views
```sh
node src/film/export-derived.js films/fixtures/film.valid.json derived
```

The validator is a deliberately bounded, dependency-free JSON Schema profile implementation. It is not a complete JSON Schema engine; unsupported keywords fail closed. This batch does not claim research, TTS, still generation, rendering, mixing, QC of real media or publishing.
