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


## Clean-mainline verification — Batch 3 voice core (2026-12-12)
- Fresh reapplication branch created directly from current `main` (`ca242c89ba6628c1bf1cef5d5c696eeb51111d8c`); this is the authoritative clean base.
- Earlier candidate branch was based on the evidence PR branch, not directly on `main`; it is not treated as a clean-mainline reapplication and will not be proposed for merge.
- Before implementation, compare the voice-core source against this clean base file-by-file. Preserve newer mainline audio-QC and engine-registry contracts; do not replace them with legacy CommonJS variants.
- Scope: reapply only genuinely missing, compatible Batch 3 files/changes; keep GATE-2 approval hash stability fix; no PR merge, model download, paid API, new credential, deploy, or publish.
- Status remains PARTIAL until exact-head CI, real Hindi WAV word-timing/alignment and pronunciation evidence, license review, and human listening acceptance are recorded.


### CI failure and compatibility correction (2026-12-12)
- Exact-head PR #124 run `48958306328` exposed four failures caused by stale Voice stage/test calls to `parseWav` and `validateVoiceWav`, while clean mainline Audio QC exports `inspectWavBuffer` and `assertAudioQc`.
- Corrected `src/stages/voice/run-voice.js` to use the mainline inspector/QC gate and calculate an immutable WAV SHA-256; corrected `tests/voice-stage.test.js` to assert against the supported Audio QC contract (including accepted multichannel PCM inspection).
- The original run reported 50/54 pass in the Voice contracts suite and 75/79 in the combined suite; GATE-2 regression passed. Fix commit(s): `b1734000835bb87001ee26bb5e0b1c32603f73b4`, `01e1dc589b9f975bd0626ff0bb573a36eb9d1706`.
- Awaiting new exact-head Actions before claiming test pass. Real Hindi WAV, actual engine alignment, licensing and human listening evidence remain outstanding; Batch 3 remains PARTIAL.


### Clean-mainline exact-head CI findings and corrections (2026-12-12)
- Exact head `2243eeb3b1a3327c091fcc7a982b97ee0cb472ca` failed both Voice Stage and Batch 3 Voice Audio workflows. Logs showed 3 failing tests (76/79 combined; 51/54 voice-only).
- Finding 1: the corrupt-WAV test expected a `RIFF` message, but the supported QC API intentionally rejects a buffer shorter than the 44-byte WAV header first (`WAV is missing or too short`). Test expectation corrected to accept the documented short-buffer or invalid RIFF/WAVE rejection; runtime QC was not weakened.
- Finding 2: the voice stage emitted provenance/measurement fields that canonical `$defs.voiceLine` rejected as additional properties. Extended the single canonical `film.schema.json` voiceLine definition with bounded, typed engine/model/license/voice/audio-measurement/alignment/generation/approval provenance fields. No parallel schema was introduced.
- Changes committed on the feature branch: schema `32c63f705c061295bda93b005b815fc8ed289bfb`; test `399e5046238962f38d9df87e2705195d6d30ba69`. Exact-head hosted Actions must rerun before these corrections are considered verified.
- Security boundary unchanged: synthetic WAV fixtures only; no model downloads, private audio, credentials, paid APIs, deployment, publishing or merge.
- Batch 3 remains PARTIAL; actual Hindi TTS bakeoff, real audio/alignment, licensing decision and native-speaker listening acceptance are not yet demonstrated.

- Follow-up exact-head run `48958618622` caught a syntax error in the new test regex (not a runtime defect); simplified the assertion to match stable error text without an escaped slash. Corrected test commit: `fe0a587c8504afd72277a4338923bc5e05220d51`. Rerun required.


### Exact-head CI follow-up — malformed test regex persists (2026-12-12)
- PR #124 exact head `a5ee2195c35748db24040b67927dc1fde6f7788d`: Voice Audio run `48958687754` and Voice Stage run `48958687736` both failed because `tests/voice-stage.test.js` line 6 still contains an unterminated regular-expression literal in the corrupt-WAV assertion. Logs: 69/70 pass in combined Voice Audio; 44/45 pass in Voice Stage. This is a test-source syntax defect; audio QC runtime tests that loaded passed.
- The previous attempted regex simplification was not reflected in the committed file (the assertion still ends `|invalid RIFF);`). Corrective action: replace the regex assertion with a plain predicate/expected-message assertion that avoids regex escaping entirely; inspect the resulting exact file before commit.
- Other exact-head workflows: 20-second Kids render SUCCESS; Batch 1, Batch 2 CPU preflight, Research/Outline/Script, Batch 4, Story Engine Batch 6/7, Asset Library Batch 8, Character/Background Batch 9 SUCCESS.
- Register-first correction recorded before code edit. No merge/deploy/publish; Batch 3 remains PARTIAL until corrected exact-head CI plus real Hindi voice evidence.

- Corrective implementation committed: `c986a8ee5a60be6f996bb54559eff2d0d9ec8b06`. Replaced the malformed regex with an exact error-message predicate; inspected the committed source and confirmed the unterminated regex fragment is absent. New exact-head PR workflows are running; no test pass is claimed yet.


### Exact-head CI: canonical voice selection state + QC assertion (2026-12-12)
- Exact head `21a97903c9a2592e7eba2da42a74681669e14c19` Voice Audio run `48959094672`: 76/79 pass; Voice Stage run `48959094697`: 51/54 pass. Failure 1: corrupt-WAV error is prefixed `AUDIO_QC:`, so test predicate must match the stable suffix rather than exact whole message. Failures 2–3: `runVoiceStage` persists `voice.selectionStatus` (`candidate` by default; `approved` for selected voice), but canonical `voice` schema disallows it. Corrective plan: add bounded enum for `candidate|approved|rejected|review_required` to the existing canonical voice schema; update predicate to `endsWith("WAV is missing or too short")`. No runtime QC weakening. Register-first recorded before edits.

- Implemented corrections: canonical `voice.selectionStatus` enum added to `schema/film.schema.json` (commit `29f84948bdfb7f47a3eddd01d53520e53c57a95a`); corrupt-WAV assertion now accepts the stable suffix of the prefixed QC message (commit `03819eddaa7b8dc933b7975282b38c254ab7148c`). Runtime QC behavior unchanged. Awaiting exact-head CI.


### Exact-head contract verification — clean-mainline PR #124 (2026-12-12)
- Exact feature head: `7acb471145580f0bf003428cbc11e79756e9d872`; PR #124 remains draft/open/unmerged and mergeable.
- Voice Stage workflow run `48962591880`: SUCCESS; job log confirms **54/54 tests PASS**, 0 failures; evidence artifact ID `16611614482`, ZIP SHA-256 `4945465763a8045980ab8a497aac1c45510d3e64a7726a85dbeac1e61d97fa5a`.
- Batch 3 Voice Audio workflow run `48962592000`: SUCCESS; job log confirms **79/79 tests PASS**, 0 failures; evidence artifact ID `16612085867`, ZIP SHA-256 `1fa3d9a9a34f8e2d30d87ef2f422f29b302de69d396ba6223d07d3acb3774be3`.
- Batch 4 Educational Visual Editing contracts run `48962591976`: SUCCESS. Batch 1 `48962591980`, Research/Outline/Script `48962591903`, Story Engine Batch 6 `48962591888`, Storyboard Batch 7 `48962591915`, Asset Registry Batch 8 `48962591918`, Character/Background Batch 9 `48962591921`: SUCCESS.
- 20s Kids render workflow `48962591953`: workflow SUCCESS but the render job was **SKIPPED** (preflight passed). Do not count this run as a new rendered MP4.
- Batch 2 whisper.cpp CPU preflight run `48962591969` was still building pinned whisper.cpp when inspected; no completion claimed.
- **Status remains PARTIAL:** hosted contract suites are now verified, but 15 real synthetic TTS WAVs across three engines, actual engine/model hashes, native Hindi listening, legal distribution clearance and real-audio word alignment are not complete. No engine is production-selected.
- Security/execution boundary: hosted Node tests and metadata-only fixtures; no model download, private voice/script/media, paid service, credentials, GPU, deploy, publish or merge.


### Batch 2 CPU preflight evidence observed on the shared PR head (2026-12-12)
- Run `48962591969` SUCCESS. Pinned whisper.cpp `1.9.6-dev` compiled into `whisper-cli`; CPU CLI advertises Hindi/JSON/word-timing flags. Deterministic Hindi timestamp suite: **10/10 tests PASS**; artifact `16611589300`, 2,223 bytes, ZIP SHA-256 `f120e70f4f6105926b97b530633a27a7fbdbe9f6d9207ca50769bf3d00073fb4`.
- This is CPU build + timestamp-parser preflight only. No Hindi model weights downloaded and no real Hindi audio inference/accuracy or real-audio alignment demonstrated. Batch 2 remains PARTIAL.


### Fresh Batch 2 CPU preflight rerun — 2026-12-12
- Run `48962894244` SUCCESS on shared exact PR #124 head before the subsequent register-only commits.
- Built pinned whisper.cpp `1.9.6-dev` CPU CLI; Hindi/JSON/word-timing flags PASS. Deterministic timestamp parser tests **10/10 PASS**.
- Artifact `16612017920`, 2,223 bytes; ZIP SHA-256 `13d154562ff745ed61a0f06e56636e8969228abb66d5cc7cebefbb910d35d875`.
- This is a fresh CPU build + parser preflight only; no Hindi model weights, real Hindi WAV inference, accuracy measurement, or real-audio word alignment. Batch 2 remains PARTIAL.


## Next execution slice — no-download CPU runtime preflight (2026-12-12)

### Register-first decision
The full 15-WAV / three-engine bakeoff is **not** authorized to fetch model weights or add paid/cloud inference. This repository is public; no private narration, production audio, voice samples or scripts may be uploaded. The earlier registry mentions Mithi Tiny while the current adapter is `mithi-v1-flash`; this identity mismatch must be resolved against a pinned official model card/revision before any model is obtained or executed. Piper voice terms also require distribution-model legal review before commercial production selection.

### Scope of this slice
1. Inspect the current CI runner for preinstalled `espeak-ng`, `piper`, and Python runtime; do not download model weights or install a TTS model.
2. If eSpeak NG is already present, synthesize only five synthetic Hindi test lines with one worker, run WAV QC and SHA-256, and upload a short-retention artifact containing only synthetic WAVs/report.
3. If an executable or model is absent, record an explicit SKIPPED/BLOCKED result; never substitute silence, a tone or fixture WAV and call it TTS.
4. Verify exact engine version, locale/voice availability, output format, duration, silence/clipping and artifact hashes. No production voice selection from this preflight.
5. Add a machine-readable report and test the no-download/fail-closed behavior. No apt/pip/npm install, model download, credential, paid service, GPU, user-device install, merge, deployment or publishing.

### Acceptance and honest status
- A real eSpeak sample set may establish only a baseline for that engine, not the three-engine bakeoff.
- Piper/Mithi remain NOT RUN unless their exact model files are already present in an explicitly approved private runner/storage environment and SHA-verified; this public workflow must not fetch them.
- Human native-Hindi listening and legal review remain mandatory. No voice becomes production-selected here.
- Overall Batch 3 remains PARTIAL until all acceptance criteria in Section 8 are met.

### Safety boundary
One CPU worker; synthetic text only; no downloads or installations; no public production audio; no merge/deploy/publish. Keep raw samples short-retention and never delete finished videos.


### No-download voice preflight harness — implementation submitted (2026-12-12)
- Added `scripts/voice-no-download-preflight.mjs` (commit `d3c18b3144fd0d023f422aa47d9eaacecd07c6ff`; regex correction `83763b2521de7caac6a1dfbe5932f9447a277afd`). It checks only an already-installed eSpeak NG binary and confirmed Hindi voice, then would synthesize five synthetic lines and record WAV metrics, QC and SHA-256. If the runtime/voice is absent, it writes an explicit SKIPPED report and exits without installing/downloading anything.
- Integrated the harness and short-retention evidence artifact into `.github/workflows/film-studio-voice-contracts.yml` (commits `cf6bab4e1973adc36a0e84f5e8262661fc9f8ac9`, `d4e8d63f7c1376f9df23033839bb738c38fe72fd`); added script path filter.
- Register-before-implementation commits: detailed register `e653dcf9801b1d3730eb91a991b5a4b2557a9ab0`, master register `6531884eb700237b486c6b567de6f0b64731b908`.
- Verification limitation: exact-head PR workflow lookup returned no run for head `d4e8d63f7c1376f9df23033839bb738c38fe72fd` at inspection time. The new script has not yet executed in hosted CI; no WAV sample, QC pass or artifact is claimed.
- No eSpeak installation, Piper/Mithi model download, private audio, production script, paid API, credential, GPU, merge, deployment or publishing occurred. No voice is selected. Batch 3 remains PARTIAL.


### Hosted no-download eSpeak preflight — exact-head CI evidence (2026-12-12)
- PR #124 exact feature head: `3acf702777403de2df121e4020848a6ebcd3de37`; pull-request merge ref used by CI: `5e79a202d1bceb471c78f088417e454a3556100d` (merge of feature head into base).
- Correct workflow: `Film Studio — Voice Stage Contracts`, run `48964267402`, job `150600348496`: SUCCESS. The distinct Batch 3 Voice Audio Contracts run `48964267443` is also SUCCESS with **79/79 tests PASS**; it does not contain the runtime preflight step.
- Voice Stage job log confirms the new no-download runtime probe executed and emitted exactly: `VOICE_PREFLIGHT=SKIPPED_RUNTIME_NOT_INSTALLED`. The hosted Ubuntu runner did not already have eSpeak NG. No package install or download was attempted; no WAVs were generated.
- Preflight artifact `16612203095`, 555 bytes, ZIP SHA-256 `e3770cb18e98e90c359aa2070c7b5353fda9da34c8be5f0ec5252f83686f8ae4`, retained until 2026-12-15. Contract artifact `16612248185`, 22,310 bytes, ZIP SHA-256 `890d560aac64beb9f7b8dd91b2fad17e18aab693afffb071c456f88f243f3f3a`.
- This closes the CI-trigger uncertainty and verifies fail-closed/no-download behavior, **not** real speech generation. eSpeak Hindi voice availability, five WAVs, WAV QC/SHA, native-Hindi listening and word timing remain unverified. Piper/Mithi remain NOT RUN; no production engine selected. Batch 3 remains PARTIAL.
- Security/execution boundary verified: only synthetic test strings in the runner; no model weights, package installs, private narration/audio, paid services, credentials, GPU, merge, deploy or publish.
