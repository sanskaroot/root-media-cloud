# Batch 9 clean-mainline reapply — 30fps render contract

## Register-first scope (2026-12-12)

### Objective
Reapply the Batch 9 manifest → HyperFrames → FFmpeg synthetic render path on the clean Batch 3 integration branch, and make 30fps an enforced end-to-end contract. The old Batch 9 PR is 51 commits behind main and is evidence-only; do not merge or build on that stale branch.

### Existing baseline evidence
- Prior hosted run 48899433703 on PR #87 produced a 15s synthetic 1280×720 H.264/yuv420p + AAC MP4 at 24fps; A/V duration aligned, visible motion passed, no black-frame events, 9/9 QC checks passed.
- This baseline is PARTIAL: synthetic-only, wrong frame rate, no Hindi narration/captions/3-minute lesson/three approval gates/human A/V review.

### Required work (implement only after this register commit)
1. Inspect Batch 9 adapter, manifest schema/fixture and hosted workflow on this clean branch.
2. Parameterize render profile FPS as a bounded integer and make the canonical profile 30fps; ensure manifest digest covers FPS.
3. Change HyperFrames render --fps, FFmpeg -r, ffprobe expected r_frame_rate, and QC assertion to derive from the same validated profile value (no hard-coded 24 remains in the active pipeline).
4. Add contract tests: 30fps accepted; 24fps rejected for production profile; invalid/non-integer/out-of-range FPS rejected; deterministic manifest hash; QC rejects output with mismatched FPS.
5. Keep output 1280×720, H.264, yuv420p, AAC 192k, one worker, CPU hosted runner, synthetic tone only.
6. Preserve Hindi text escaping/font packaging and inspect Devanagari glyphs via frame evidence when runtime render is available.
7. Run exact-head GitHub Actions. Do not claim E2E pass unless the actual render job (not preflight-only) succeeds and artifact/probe/QC/frame evidence is inspectable.

### Safety / execution boundary
- No laptop workload, GPU, model downloads, private scripts/voice/assets, paid services, credentials, deployment, publishing or auto-publish.
- No real voice integration until Batch 3 engine bakeoff/provenance and human listening approval.
- Three human gates remain Outline, Script, Stills; render must require explicit approvals. No bypass.
- No merge of PR #124 or any other PR without explicit approval. No destructive operations.

### Acceptance / status discipline
- Adapter and profile tests pass.
- Hosted render produces 1280×720, exactly 30/1 fps, H.264/yuv420p, AAC, A/V aligned.
- Motion and black-frame QC pass; Hindi glyph/frame review recorded.
- Artifact SHA-256 and exact-head workflow/job IDs recorded.
- Until actual hosted render and visual/audio review are complete, status remains PARTIAL, not GREEN.

### Current state
REGISTERED FIRST — implementation not yet started. Branch is based on PR #124 clean-mainline head 0a979e5ffe0f6143c697ca4ec3b08a26ec3217d6; PR #124 remains open/draft and unmerged. This work is a separate feature branch.
