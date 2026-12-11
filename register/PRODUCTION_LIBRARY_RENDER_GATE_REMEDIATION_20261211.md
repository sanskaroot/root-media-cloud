# Batch 9 Render Gate Remediation — Manifest Integrity Fixture

Date: 2026-12-11
Repository: sanskaroot/root-media-cloud
Branch: feat/production-library-render-e2e-batch9

## Evidence-led finding
Hosted runs 48826001691 (push) and 48826016540 (pull_request) both reached the Batch 9 contract step and failed identically at render-adapter test 4/14. Story 13/13, Storyboard 15/15 and integration 20/20 passed. The failing security test mutates manifest title/narration but retains the old manifest_sha256, so the fail-closed validator correctly rejects the test fixture before HTML escaping can be asserted. Render, FFmpeg, ffprobe and visual QC did not run.

## Remediation
- Recompute the fixture manifest digest after the intentional text mutation, using the exact canonical JSON serialization used by the manifest builder.
- Keep the production validator strict; do not weaken or bypass SHA verification.
- Preserve the hostile HTML strings and assert escaped output and absence of executable injected markup.
- Run the full hosted workflow again; inspect the actual MP4, probe/QC JSON, preview frames and SHA-256 before marking render acceptance.

## Acceptance
1. Register-first remediation committed before implementation.
2. Render adapter suite 14/14.
3. Story 13/13, Storyboard 15/15, integration 20/20 remain passing.
4. HyperFrames lint/render and FFmpeg final mux succeed.
5. ffprobe profile, A/V alignment, visible motion and black-frame checks pass.
6. Artifact contains MP4, generated HTML, QC/probe JSON, preview frames and SHA-256.
7. Representative frames are visually inspected; no GREEN claim from code/tests alone.

## Boundaries
Synthetic fixtures only. No private lesson assets, voice WAV, TTS, paid APIs, credentials, billing, publishing, deployment, ROOT Media Engine/Windows Worker or BullRoot changes. One hosted worker. No main merge.
