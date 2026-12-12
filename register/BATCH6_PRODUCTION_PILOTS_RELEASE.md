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


## Verification record — 2026-12-12

**Integration contract:** MERGED / hosted contract verification PASS; **real pilots: PARTIAL / BLOCKED**.

- PR #106 merged to main: `0708ae4859624bb07bdeab390ceba98f42aef2e0`.
- Exact-head PR workflow: run `48927272316`, head `00fecc6b033b1c74c2eeed1e8416396cf454eb64`, SUCCESS.
- Tests: 16/16 deterministic release-gate tests passed; both pilot records validated with explicit blockers.
- Artifact: `batch6-pilot-integration-evidence`, ID `16596203578`, SHA-256 `bab1b4fb8b56f76fb3adaeb6f22a7ece1f652d6f0e473ed3ca4d048deeba1af8`; downloaded and inspected (5 files).
- Security: hosted Ubuntu runner, Node 22.19.0, pinned Actions, `contents: read`; no secrets, paid services, deployment, publishing, private audio or GPU work.

### Pilot evidence and blockers
- **Black Bear & Elephant Uncle:** original 8-scene SVG render script and workflow exist. The referenced GitHub release currently reports zero attached assets; no verified source narration download, final MP4 artifact or human A/V acceptance is available. Status BLOCKED.
- **Jungle Friends 20s:** workflow and scene exist, but previous PR runs executed preflight only (render job skipped); the workflow's render audio is synthetic ambience, not approved Hindi narration. No final MP4 artifact or human A/V acceptance is registered. Status PARTIAL/BLOCKED.

No pilot is labelled production accepted. Release remains blocked until two distinct real MP4s with supplied/approved narration, inspected ffprobe/QC evidence, SHA-256 and recorded human A/V acceptance exist.
