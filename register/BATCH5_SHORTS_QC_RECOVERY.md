# Batch 5 — Shorts, Quality Control and Resumable Operator Workflow

**Status:** REGISTERED; implementation in progress; hosted verification pending.
**Base:** main at 8ab8c497ae4c9f1d8880dae56538e01b6afa2d8a
**Scope:** deterministic contracts and CPU-only validation for 16:9, 9:16 and 1:1 outputs; safe-area and source traceability QC; immutable accepted outputs; resumable checkpoints; idempotent recovery; operator-visible states.

## Planned implementation
- Versioned delivery profile schema for landscape, portrait and square aspect ratios.
- QC validator for dimensions, frame rate, duration, safe-area bounds, source asset references and rights status.
- Checkpoint manifest with stable job/step IDs, input/output SHA-256, completion status and retry safety.
- Recovery validator that rejects changed inputs, missing outputs, duplicate steps and attempts to overwrite accepted deliverables.
- Synthetic fixtures only; no real user media, no paid services, no GPU, no publishing/deployment.

## Acceptance
- Deterministic tests for valid profiles, invalid geometry, safe-area violations, provenance failures, changed-input recovery and immutable accepted outputs.
- Pinned CPU-only GitHub Actions on exact PR head.
- Inspect hosted evidence artifact and verify ahead-only compare + mergeability before merge.
- This batch is contract/QC logic only; it does not claim real-world editorial acceptance or full render engine integration.
