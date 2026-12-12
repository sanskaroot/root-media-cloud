# Film Studio v1.0 — Batch 3 Detailed Work Register
**Status:** REGISTERED — implementation not started  
**Base main:** `39d0d822cd73ffa85fa9b22ebbc3719cc334c935`  
**Scope:** Hindi TTS adapter bakeoff, per-line audio generation, audio QC, word/phoneme timing and resumable voice-stage records.

## 1. Objective
After GATE 2 script approval, synthesize each narration line into its own WAV, record exact engine/model/license/hash, duration and audio SHA-256, and produce timing data. A voice engine is not selected for production until audio quality, licensing and alignment all pass.

## 2. Registered TTS engine candidates

### Candidate A — Piper 1.9.0 + Hindi Rohan medium
- Engine: `OHF-Voice/piper1-gpl`, release 1.9.0, GPL-3.0-or-later. Package was renamed to `piper-tts`; do not assume the old archived MIT engine is the current maintained engine. Official: https://github.com/OHF-Voice/piper1-gpl and https://github.com/OHF-Voice/piper1-gpl/releases
- Voice: `hi_IN-rohan-medium`, 22,050 Hz, 63.2 MB; model SHA-256 recorded by Hugging Face: `e82106e40596a508ee0fabea75cdcd0386cb2a7df87a26e81aef9b08d79eb592`. Model file page: https://huggingface.co/rhasspy/piper-voices/blob/main/hi/hi_IN/rohan/medium/hi_IN-rohan-medium.onnx
- Voice card points to the IIT Madras IndicTTS dataset license. IITM EULA allows royalty-free worldwide derivative works and commercial use, but requires copyright notice and restricts a buyer of a derivative from further selling/licensing/sublicensing/reverse engineering. Therefore it is **not automatically cleared for unrestricted downstream customer resale/licensing**. Retain the exact MODEL_CARD and IITM notice; treat as legal-review-required for commercial distribution. Official voice card: https://huggingface.co/rhasspy/piper-voices/blob/main/hi/hi_IN/rohan/medium/MODEL_CARD ; IITM license: https://www.iitm.ac.in/donlab/indictts/downloads/license.pdf
- Piper has experimental phoneme/sample alignments if a voice is patched in memory using `include_alignments=True`; this is a candidate path for word timing, but the word-boundary grouping must be measured and tested. Official: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/ALIGNMENTS.md
- Candidate only; do not declare it production-selected solely because it is already familiar.

### Candidate B — Mithi Tiny (Apache-2.0)
- Model: `Oomni/mithi-tiny`, 13.2M parameters, under 10 MB weights, 24 kHz mono; voices Satvik (male) and Charvi (female); Hindi supported; CPU supported; Apache-2.0, commercial use allowed with attribution/notice. Model card: https://huggingface.co/Oomni/mithi-tiny
- Limitations in model card: flatter expressiveness, possible rare-name/loanword mispronunciation, no published MOS or human listening study. It has no documented word-level alignment output; line-level audio is testable, but word timing remains pending unless an alignment method is independently verified.
- Candidate only. Download only pinned model revision/files after SHA verification; do not commit weights or upload model weights as artifacts.

### Candidate C — eSpeak NG Hindi baseline
- Engine supports Hindi (`hi`) and is GPL-3.0-or-later. Use as a low-resource intelligibility/latency baseline, not presumed natural documentary narration. Official language list: https://github.com/espeak-ng/espeak-ng/blob/master/docs/languages.md ; license/repository: https://github.com/espeak-ng/espeak-ng
- Record exact installed binary version and package checksum. No model weights required.

### Optional fallback — AI4Bharat Indic Parler-TTS
- Apache-2.0, 0.9B parameters, officially supports Hindi and multiple Indic languages, but is significantly heavier and no hosted inference provider is available. Evaluate only if the three initial candidates fail and a CPU resource budget is justified. Model card: https://huggingface.co/ai4bharat/indic-parler-tts
- No GPU/PyTorch-heavy deployment is assumed; any trial must be CPU-only and time/RAM measured.

## 3. Bakeoff protocol
- Use five synthetic Hindi sample lines covering neutral narration, compounds, names, numbers/punctuation and a longer sentence. Do not use private voice samples or production script text.
- Generate all five lines on each of the three engines (15 WAVs total), one worker/thread at a time.
- Fix and record voice ID, model revision, exact file SHA-256, engine version, sample rate, sample format, speed/noise settings, seed where available, CPU seconds and peak RAM.
- Store sample WAVs + machine-readable report as a short-retention Actions artifact. Do not include model weights in the artifact.
- Automated QC: WAV parse, non-empty, expected sample rate/channels, duration > 0, no clipped peaks, silence ratio, RMS/peak, output SHA-256, no corrupt samples.
- Human review: native Hindi listener checks pronunciation, matras, conjuncts, pauses, prosody, names, numbers, naturalness and consistency. Automated metrics alone cannot select a voice.
- Score each engine per line; report strengths/weaknesses. Keep all raw outputs for comparison; do not delete accepted production videos.

## 4. Voice-stage canonical contract
For each narration line:
- Generate `films/<film-id>/audio/lines/<line-id>.wav` in the project execution workspace.
- Record `audioAssetId`, audio SHA-256, engine ID/version, model ID/revision/SHA, voice ID, sample rate, channel count, sample count, durationMs, generation parameters and alignment status in `film.json.voice.lines[]`.
- Set the scene's `audioLineIds` to its generated line ID and fill `durationSec` from measured audio duration (not script estimates).
- Word timings must be ordered, positive-duration and cover the spoken words; target caption alignment tolerance ±200 ms.
- Piper phoneme alignments may be grouped into words only if a deterministic word-boundary mapper passes Hindi punctuation/compound/space tests. Otherwise record `alignmentStatus: pending` and leave voice stage PARTIAL.
- Mithi/eSpeak without verified word alignment remain line-audio-only candidates; do not fabricate equal-duration word timings.
- Do not mark `status.voice=complete` until every narration line has audio, measured duration and verified word timing. If timing is deferred to Hindi ASR/forced alignment, mark PARTIAL.

## 5. Audio normalization / mix boundary
- Voice-stage outputs are raw per-line audio. Music, SFX, ducking, loudness normalization and final captions belong to Batch 5 Mix.
- Keep source audio immutable; write normalized/mixed outputs separately.
- Final target loudness is approximately -16 LUFS with true-peak/clipping checks in the Mix/QC batch; do not normalize each raw line independently in a way that changes intended relative dynamics.

## 6. Implementation files (target)
- `src/voice/adapter.js`, `src/voice/engine-registry.js`
- `src/voice/engines/piper.js`, `src/voice/engines/mithi.js`, `src/voice/engines/espeak-ng.js`
- `src/voice/phoneme-to-word-align.js`, `src/voice/audio-qc.js`, `src/stages/voice/run-voice.js`
- `schema/voice-line.schema.json` or compatible extension of canonical film schema; avoid a second source of truth.
- Synthetic Hindi fixture lines, adapter tests, checksum tests, alignment tests, retry/resume tests, per-line idempotency tests and one CPU-only hosted bakeoff workflow.

## 7. Cloud and privacy boundaries
- The current `root-media-cloud` repository is public. Keep this batch synthetic-only: do not commit real scripts, private audio, customer content, personal voice samples or real film WAVs into this repository.
- Production film content requires a private repository or private storage and a separately approved access model. Public Actions artifacts/releases must not be treated as private storage.
- Model downloads happen only in ephemeral runner storage; exact revision and SHA are checked; weights are not uploaded.
- No paid TTS, cloud API keys, new credentials, GPU, auto-publish or deployment.
- CPU-only, one worker/thread. Do not install models or packages on the user's Windows laptop as part of this batch.

## 8. Acceptance matrix
- 15 sample WAVs produced (or an explicit engine/license/access failure recorded).
- All outputs pass automated audio QC and SHA-256 verification.
- Engine/model licenses and voice dataset terms recorded with exact files and attribution notices.
- Human listening review completed for the preferred voice; if not, voice selection remains PARTIAL.
- At least one selected engine supports deterministic per-line audio and verified word timing; if none does, word timing is deferred to a separately registered ASR/forced-alignment task and voice remains PARTIAL.
- Exact-head hosted workflow, logs, artifact download/inspection, hashes, ahead-only compare, mergeability and post-merge main verification.

## 9. Exit criteria
Batch 3 is GREEN only when one TTS engine is legally acceptable for the intended publishing/distribution model, five Hindi samples pass human review, per-line WAV/QC and word timing are verified, and all evidence is registered.

**Batch 3 status: REGISTERED; implementation pending.**


## Candidate B refinement — Mithi v1 Flash (registered before model download)
- Prefer benchmarking `Oomni/mithi-v1-flash` before Tiny: 99.1M parameters, 197 MB, 24 kHz mono, Hindi plus ten other Indic languages, Satvik/Charvi voices, Apache-2.0; commercial use permitted with license/credit retention. CPU inference is supported; model card reports roughly 8 seconds per 7 seconds of speech on a high-end server CPU with one thread, so the laptop is not a target for this model.
- The model generates per-phoneme prosody durations in 25 ms units, which may support deterministic word alignment if phoneme-to-word mapping can be verified. No public MOS or human listening study is published; human review remains mandatory.
- Pin model revision `0d126520c5068ab6c42e886571bed57cbe855356`; use the model's `inference.py` CPU mode, one thread. Compute and register a bundle SHA-256 manifest over every downloaded model/code file; no weights in Git or artifacts.
- Official model card: https://huggingface.co/Oomni/mithi-v1-flash ; source commit: https://huggingface.co/Oomni/mithi-v1-flash/commit/0d126520c5068ab6c42e886571bed57cbe855356
- Mithi Tiny remains a lightweight fallback (13.2M params, <10MB, Apache-2.0) if Flash is too slow; it is not counted as a distinct engine from Mithi.


## Implementation snapshot — voice contract/core (2026-12-12; hosted tests pending)

**IMPLEMENTED**
- Canonical voice-line provenance fields: engine/version, model/revision/SHA, model license/license status, voice ID, script revision/hash, sample rate/channels/count, measured duration, audio SHA, alignment status/method and word timings.
- PCM16 mono WAV QC parser: duration, sample rate/count, peak/RMS, silence ratio, clipping count and SHA-256; rejects corrupt, silent, clipped, stereo or unsupported sample-rate audio.
- Piper 1.9.0 CPU adapter and Python runner. Uses `PiperVoice.load(..., include_alignments=True)` to patch the ONNX model in memory (requires `piper-tts[alignment]`); collects per-phoneme sample counts and maps them to words using actual space boundaries. If the model has no alignment output or mapping fails, word timing remains pending.
- Mithi v1 Flash CPU adapter with one-thread limit, pinned revision input and required file/bundle SHA manifest; helper uses model-provided `Mithi` Python API. Apache-2.0; no weights downloaded.
- eSpeak NG Hindi baseline adapter; records exact runtime version; no word alignment claimed.
- Voice stage requires valid GATE 2, writes WAVs only to a private output directory outside the public repo, records per-line provenance, fills measured scene duration and is PARTIAL until voice selection, license and word timing are all approved/verified. It refuses untracked or hash-changed outputs.
- Contract tests for audio QC, Piper phoneme-to-word mapping, model manifest integrity, private-output boundary, GATE 2 enforcement, resumability and complete/partial voice status.

**PENDING**
- Exact-head hosted Actions and artifact inspection for this branch.
- Real CPU bakeoff: five synthetic Hindi lines × Piper Rohan, Mithi v1 Flash and eSpeak NG; model download, checksums, runtime/RAM and 15 WAV outputs.
- Human Hindi listening review and legal decision for Piper/IITM EULA downstream restrictions; no voice engine selected.
- Real Piper model alignment has not yet been tested; synthetic mapper tests are not real alignment acceptance.
- Mithi v1 Flash has no verified word-timing extraction yet; remains line-audio-only pending.
- No production film audio, private scripts or real media in public repository.

**STATUS:** PARTIAL — voice contract and adapters implemented; real engine bakeoff, human selection and real word-alignment evidence remain pending.


## Remediation registration — revision-bound GATE 2 receipt stability (2026-12-12)
**Status: REGISTERED BEFORE IMPLEMENTATION — pending verification.**

### Observed failure
The exact-head voice workflow failed two tests because the voice stage adds measured `durationSec` and `audioLineIds` to scene records after GATE 2 approval. The current script approval payload hashes the entire `chapters` object, so these downstream voice-stage fields change the payload hash and invalidate an otherwise unchanged script receipt.

### Approved remediation scope
- Keep the revision-bound approval receipt and GATE 2 enforcement intact; do not bypass or weaken `isApprovalValid`.
- Change only the script-gate canonical payload projection so it includes script-authored content (chapter identity/order/title/goal and scene identity/order/type/props/narration/sourceRefs) while excluding downstream-generated voice fields such as `audioLineIds` and measured `durationSec`.
- Add regression coverage proving: (1) a valid GATE 2 receipt remains valid after voice-stage metadata is attached; (2) changing narration or other script-authored content invalidates the receipt; (3) an absent/stale receipt still blocks voice generation; (4) partial/complete voice status and resume behavior remain unchanged.
- Update this register with commit SHA and exact-head CI evidence only after the hosted run completes.

### Safety boundary
Synthetic fixtures only; preserve private-output enforcement, immutable audio/hash checks, licensing and human-selection gates, CPU-only execution, no paid services, no private media, no merge, deployment or publishing.

### Acceptance
Focused voice-stage tests and full relevant test suite pass; exact-head GitHub Actions succeeds; artifact/log evidence inspected; approval tampering tests prove fail-closed behavior. Until then Batch 3 remains PARTIAL.


### Remediation implementation record — hosted verification pending
- Register-first remediation entry committed: `d6250cedd871d6486f9cf075c5f9bf99c92af66e`.
- Script approval payload now hashes chapter/scene authored fields only (including narration, props and source references); downstream `audioLineIds` and measured `durationSec` are excluded: `e41dcda4aa351ad8f0c1ebf32f0244b1214e4783`.
- Added regression tests for receipt stability after voice metadata, invalidation after narration edits, and rejection of missing GATE 2 approval: `223032866b594b48d511e55514445313e3109779`.
- Current exact head: `223032866b594b48d511e55514445313e3109779`.
- Hosted workflow lookup for this exact head returned no runs for either `pull_request` or `push`; therefore runtime tests are **NOT VERIFIED**. Do not claim PASS until a run is available and its logs/artifact are inspected.
- PR #118 remains open and mergeability is currently false; no merge attempted.


### Verification refresh — 2026-12-12
- Refetched PR #118: current head is `f2f89b44301ba0d7aa69be034e15bc2a177d7a8b` (branch `feat/film-studio-batch3-voice-core-20261212`); PR remains OPEN, not merged, and GitHub reports `mergeable=false`.
- Rechecked Actions runs against the actual current head for both `pull_request` and `push`: no run records returned. Exact-head CI remains NOT VERIFIED; no workflow dispatch action is available through the connected GitHub integration.
- Inspected current approval module, voice runner, fixture and regression test file. The new tests use the actual exported `createApproval`, `applyApproval`, `isApprovalValid` and `runVoiceStage` APIs; fixture contains eight narration scenes. This is a source review only, not execution evidence.
- Current status remains **PARTIAL / BLOCKED ON HOSTED TEST EXECUTION**. Do not merge. Required next evidence: execute `node --test tests/voice-*.test.js tests/film-*.test.js` and fixture validation on exact head, inspect run logs/artifact, then perform real CPU engine bakeoff and human Hindi listening/license review.
