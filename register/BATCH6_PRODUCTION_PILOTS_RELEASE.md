# Batch 6 — End-to-End Integration, Two Production Pilots and Release Gates

**Status:** REGISTERED; integration/release-gate work in progress; real-media acceptance pending.
**Base:** main at 183938e7096cc0e07ed39b74665c88b2115c1fe3

## Required pilots
1. **Pilot A — Sanskaroot Kids educational story:** Hindi narration, storyboard, registered character/background assets, on-screen Hindi typography, visual edits and final FFmpeg encode.
2. **Pilot B — Distinct second educational format:** different story/shot structure and output profile; independently traceable assets and QC.

## Integration acceptance
- Resolve script → story → storyboard → shots → approved assets → narration/audio → typography/motion → FFmpeg encode → QC → immutable delivery manifest.
- Preserve source SHA-256 and rights status across every stage.
- Verify 16:9, 9:16 and 1:1 profile handling; safe areas; duration/FPS/resolution; audio presence/levels where audio is supplied; no black/frozen frames; artifact readability.
- Checkpoint/recovery must be idempotent and refuse changed inputs or accepted-output overwrite.
- Each pilot requires inspected final MP4, ffprobe metadata, QC report, artifact SHA-256 and explicit human acceptance.

## Safety and boundaries
- Synthetic fixtures may validate contracts but do not count as production pilots.
- Do not invent user narration, rights, or human acceptance. If approved source audio/media is unavailable, record a blocker and keep the pilot pending.
- No paid APIs, new credentials, auto-publishing, public deployment, deletion/replacement of accepted outputs, GPU-heavy work, RME/Worker, BullRoot or local-device changes.

## Release decision
GREEN only after both distinct pilots pass hosted exact-head workflow, final artifacts are downloaded and inspected, SHA evidence is registered, human A/V acceptance is recorded, and no blockers remain. Otherwise report PARTIAL/BLOCKED with exact evidence and missing inputs.
