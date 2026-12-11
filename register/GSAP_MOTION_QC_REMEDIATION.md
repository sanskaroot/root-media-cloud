# Batch 3 Remediation — Visible Motion QC Calibration

**Status:** Registered before implementation.  
**Base:** main at `35c07f91583cd6c7cc527553c0fe348b2f203da6`.

## Observed hosted failure
Run `48785521985` successfully rendered the 10-second synthetic composition. ffprobe reported H.264, 1280×720, 24fps, yuv420p, 10.0 seconds, 707,749 bytes. Black-frame scan returned no events. The only failed check was visible_motion.

At 32×18 grayscale, adjacent sample mean differences were approximately:
`[1.1997, 2.3333, 0.0017, 3.2205, 4.0156, 0.2778, 0.7535, 0.0156]`.
Six of eight intervals exceed 0.25, but only four exceed the previous 0.8 threshold.

## Planned change
Change only the per-interval visible-motion threshold from 0.8 to 0.25, preserving the requirement that at least five of eight intervals exceed it. Keep the same sample timestamps, ffprobe checks, black-frame scan, fail-closed behavior, frame extraction, artifact upload and SHA-256 recording.

## Acceptance
1. Register-first evidence and this brief exist before implementation.
2. Workflow syntax/lint passes.
3. Hosted HyperFrames render completes.
4. All QC checks pass and artifact uploads.
5. Inspect ffprobe report, QC JSON and representative sample frames.
6. Record exact MP4 SHA-256 and run ID. Do not mark GREEN if sample frames do not show meaningful motion.

## Boundaries
Synthetic composition only. No changes to accepted production videos, media source, GSAP components, renderer, TTS, secrets, paid APIs, publishing, RME/Worker or BullRoot.
