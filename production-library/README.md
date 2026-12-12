# ROOT Media Cloud — Production Library Engine Contracts

**Batch 5 status:** implementation in progress; contracts only, no runtime engines.

## Purpose
Define stable boundaries for the Production Library before adding executable engines. Each engine consumes and returns versioned contracts; no engine silently takes ownership of another engine's responsibility.

## Ownership map

| Engine | Owns | Must not own |
|---|---|---|
| Story Engine | source script, narration text, chapter structure | scene rendering, TTS |
| Storyboard Engine | ordered scene plan, durations, visual intent | final video encoding |
| Character System | character identity, reusable vector/rig references | story or camera timeline |
| Background System | environment assets and provenance | character identity |
| Animation Engine | HyperFrames scene animation; GSAP timelines; optional Lottie assets | final encoding or job queue |
| Camera Engine | shot framing and bounded camera intent | global SVG root transforms |
| Typography Engine | font manifest, Hindi-safe text layout and shaping requirements | transcription |
| Caption Engine | timed caption cues and SRT/VTT interchange | narration generation |
| Transition Library | reusable transition definitions | scene ordering |
| Audio Engine | external audio ingest, metadata, timing and sync plan | TTS or voice cloning |
| 3D Shot Engine | selected Blender-authored shot assets | full-video renderer |
| Final Render Engine | FFmpeg composition/encoding/muxing | script/story authoring |
| QC Engine | integrity, black-frame, silence, AV sync, text/font and metadata reports | silent content mutation |
| Asset Library | asset IDs, checksums, license/provenance and references | asset creation/rendering |
| Orchestrator | dependency graph, job state, resumability and approval gates | performing specialist engine work |

## Pipeline boundary
Script → storyboard → scene plan → asset resolution → HyperFrames/GSAP animation → optional external audio sync → captions → FFmpeg final render → QC evidence → human approval → private YouTube handoff (separately gated).

No auto-publishing. Human approval is required before final render and before any upload/publish handoff. Accepted outputs are immutable; replacement requires an explicit new version and approval.

## Shared data rules
- Every contract carries `schema_version`, stable IDs and explicit status.
- Assets carry source/provenance, license identifier, commercial-use and redistribution flags, checksum and media type.
- Jobs carry idempotency key, dependencies, bounded resource profile, retry count and resumable checkpoint.
- Scene durations and frame rates are explicit; timestamps use seconds, with frame-rate metadata where frame-accurate.
- Hindi typography preserves Unicode text as complete strings; do not split Devanagari grapheme clusters.
- Audio is an external supplied asset; no new TTS engine is introduced. Suraj Voice WAV remains external input only.
- Lottie is optional vector asset input; GSAP/HyperFrames own scene motion; FFmpeg owns final render.
- Blender is only for selected 3D shots after a separate benchmark and approval.

## Execution and security boundaries
Cloud/GitHub Actions owns production execution. One worker/concurrency by default until benchmarked. No laptop-heavy render requirement, paid APIs, new credentials, private media in fixtures, duplicate worker/queue/daemon, or changes to ROOT Media Engine/Windows Worker or BullRoot.

## Batch 5 acceptance
Schema contracts and tests must reject invalid ownership, missing provenance, invalid IDs, unsafe job concurrency, absent human approval gates and invalid media references. This batch defines contracts only; it does not claim that production engines are implemented.
