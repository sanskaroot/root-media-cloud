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


## Implementation snapshot — voice contracts (2026-12-12)
- Added PCM WAV inspection for integer PCM (8/16/24/32-bit), sample rate/channels/duration, peak/clipping and silence ratio; strict QC bounds and SHA-256 receipt.
- Added word-timing validator. Missing, unordered, overlapping or out-of-bounds timing never becomes complete; audio-only lines remain PARTIAL.
- Added candidate registry for Piper, Mithi Tiny and eSpeak NG with licensing/alignment caveats; this registry is metadata only and does not imply any engine was executed or selected.
- Added per-line audio receipt helper with safe line IDs, measured duration and SHA-256.
- Hosted run 48955042582 SUCCESS on source head bf6e7bc0bccb3b5e2766ca1b6334ee65d1f8ec03; artifact log contains 65/65 repository tests PASS, including 8 new voice tests.
- Integrated Batch 3 voice tests into the existing Batch 1 PR workflow; run 48955042591 SUCCESS on the same source head; all steps passed, including voice tests and deterministic exports.
- Voice contract artifact 16608488121, 2,856 bytes; ZIP SHA-256 c18232da7b287b620e6e1e2b7a8dff983b1e13053dd1d72c8497a27595d51087; downloaded and inspected; contains voice-test.log with TAP summary 65/65 pass.
- Combined contract artifact 16608452242, 33,516 bytes; ZIP SHA-256 4437afff3a8976ccf4e8bb3641d16a420bd3e13c45b527f6e192106a49b50c3a; downloaded and inspected; 32 files including voice sources and tests.
- NOT DONE: no 15 WAV samples synthesized; no actual engine/model versions or model hashes measured; no human Hindi listening review; no production licensing decision; no verified word-level alignment from real audio. Piper alignments remain experimental; Mithi/eSpeak word timing remains undocumented.
- Security boundary: CPU-only Node contract tests, no model downloads, no private voice/audio/scripts, no credentials, paid services, GPU, publish or deploy.
- Status: PARTIAL — voice contracts implemented and hosted-tested; real bakeoff, human review, license clearance and verified timings remain pending.


## Register-first remediation — script approval stability across voice enrichment (2026-12-12)

**Observed defect:** the script GATE-2 receipt currently hashes the entire `chapters` object. Voice-stage enrichment writes `audioLineIds` and measured `durationSec` into scenes, which changes the script hash even when no script-authored content changed. This can make a valid human approval appear stale after downstream processing.

**Approved narrow fix:** canonicalize the script gate over authored fields only: chapter id/order/title/goal and scene id/order/type/props/narration/sourceRefs. Exclude downstream voice metadata. Keep revision-bound receipt checks and fail-closed approval enforcement intact.

**Regression acceptance:** (1) voice metadata enrichment does not invalidate an unchanged script receipt; (2) narration/props/source edits invalidate it; (3) missing/stale receipts remain invalid; (4) existing film state-machine and voice-audio contracts continue passing.

**Boundaries:** synthetic fixture only; no voice generation, model downloads, private scripts/audio, paid services, credentials, GPU, publishing or deployment. This register entry precedes implementation. Exact-head CI and artifact inspection are required before acceptance; Batch 3 remains PARTIAL until real engine bakeoff, legal review, human Hindi listening and verified real-audio word timing are complete.


## Script approval stability remediation — hosted verification evidence (2026-12-12)
- Remediation PR: #123 — https://github.com/sanskaroot/root-media-cloud/pull/123
- Verified source head: `84e243c29c6cc1820f574a6f6c9a4bbd867ef9bd`.
- Exact-head GitHub Actions: Batch 1 Contract Core run `48956944722` SUCCESS; Batch 3 Voice Audio Contracts run `48956944740` SUCCESS; Research/Outline/Script Contracts run `48956944681` SUCCESS.
- Voice test log: 66/66 PASS, 0 failures; includes downstream voice metadata preserving GATE-2 receipt, narration edit invalidating it, and missing approval rejection.
- Voice evidence artifact `16609256176`, 2,890 bytes; ZIP SHA-256 `b7a8413d8ff6a5308c3563847888f763025eab4a929e34dbc68a1d20c8da6760`.
- Batch 1 contract artifact `16608974724`, 33,739 bytes; ZIP SHA-256 `6104e19507dfe2938be4bc0be1eec88558996ef33d6560f355931ec66f9aa5f5`.
- Batch 2 contract artifact `16609173678`, 49,945 bytes; ZIP SHA-256 `10ff80e9fbe110560254e04f893f8f7a4d3c4045423912067b1682fdfe399e83`. Its `live-smoke` job was SKIPPED; do not count as live provider smoke evidence.
- Security boundary: synthetic fixture/contracts only; no model weights, real voice audio, private script/media, credentials, paid services, GPU, deployment or publishing.
- This proves the approval-stability regression and contract suite only. Batch 3 remains PARTIAL until actual three-engine Hindi audio bakeoff, legal review, human listening and real-audio word timing are accepted.


## Clean-mainline reapplication — Batch 3 voice core (2026-12-12)
- Register-first scope: reapply the voice-core implementation from superseded/diverged PR #118 onto current clean mainline after the independently verified GATE-2 stability fix in PR #123.
- Source PR #118 is 44 commits ahead and 4 commits behind main, so it is NOT safe to merge as-is. Do not merge it; preserve its implementation as source material only.
- Reapply only Batch 3 voice files: canonical voice schema/invariants, private-output voice runner, adapter interface and CPU candidates, WAV QC, timing mapper, hash helper, tests and voice workflow. Keep the current mainline approval-receipt implementation and existing film state machine intact.
- Verification: exact-head Actions for the GATE-2 fix on PR #123 passed at source head `84e243c29c6cc1820f574a6f6c9a4bbd867ef9bd` (66/66 voice tests); evidence-refresh head `55aa5a81e72ed6df1a5a90e68ed5f64b9a482940` also passed Batch 1, Batch 3 voice and Research/Outline/Script workflows. Voice artifact SHA-256: `08ed91f51e5e961810c2b2a7927af176b72b7222c78aabba196ae3de31580d4d`.
- Safety: no merge, no model downloads, no real voice media, no paid APIs, no secrets, no GPU, no publishing/deployment. Keep Batch 3 PARTIAL until real bakeoff, license review, human Hindi listening and verified real-audio word timings.
- **Status: REGISTERED BEFORE REAPPLICATION — implementation and clean-head CI pending.**
