# MASTER BENCHMARK VIDEO — Printing Again (Voice-Synced 3D Documentary)

> **Canonical reference for future Root Media Cloud video production.**
>
> **Master video:** “Why Are Big Companies Printing Everything Again?”
> **Rule:** Before planning or building any future video, read this register and the production register it links to. Reuse the proven stages, quality gates, failure-prevention rules and verified assets where relevant. Do not blindly copy topic-specific assets or settings when a new brief requires different treatment.
>
> **Operating order:** REGISTER FIRST → WORK SECOND → RESULT THIRD. No register check → no work → no claim.

## 0. Benchmark identity and verified outcome

- Source/reference Short: https://youtube.com/shorts/kn2DN16uOys
- Source video ID: `kn2DN16uOys`
- Production register: [WHY_BIG_COMPANIES_PRINTING_AGAIN_20270102.md](WHY_BIG_COMPANIES_PRINTING_AGAIN_20270102.md)
- Master visual standard: [MASTER_EXPLAINER_ENGINE_V7_4_SENTENCE_TO_SCENE_BENCHMARK.md](MASTER_EXPLAINER_ENGINE_V7_4_SENTENCE_TO_SCENE_BENCHMARK.md)
- Final Release: https://github.com/sanskaroot/root-media-cloud/releases/tag/why-companies-printing-again-final
- Final MP4: https://github.com/sanskaroot/root-media-cloud/releases/download/why-companies-printing-again-final/why-companies-printing-again-final.mp4
- Successful end-to-end workflow: [Run #42 — 53197385240](https://github.com/sanskaroot/root-media-cloud/actions/runs/53197385240)
- Run head SHA: `24526bf67a4b3adace55ce49970001bfa881adee`
- Workflow: `.github/workflows/why-companies-printing-again-motion.yml`
- Motion builder: `tools/why-companies-printing-again/build_motion.py`
- Asset prompt/generation source: `tools/why-companies-printing-again/sd_turbo_batch.py`
- Asset library: `library/assets/printing-again-v1.json`
- Final MP4 size: 25,902,296 bytes (about 24.7 MiB)
- Final MP4 SHA-256 (Release asset digest): `15850d791e9da1ec4d7b0cb6175662ccc19c7f8062c1f375fc721a3977d0ef50`
- Final Release was created/updated 2027-01-01 20:52:04 UTC; release tag: `why-companies-printing-again-final`.

<badge>TECHNICAL PIPELINE GREEN</badge>

Run #42 completed with conclusion SUCCESS. The complete workflow reported success for setup, source/cache reuse, timing, storyboard, image integrity/contact sheet, HyperFrames lint/render, pre-mux silent-render QC, FFmpeg voice mux, strict final QC/full decode, checkpoint persistence and Release publication. This is proof of a technically successful production path. It is **not** a claim that a human has approved every image aesthetically; contact-sheet generation and automated image integrity checks are not a substitute for visual editorial review.

## 1. End-to-end process — follow in this order

### Stage 1 — Register, source and script lock

1. Read root `REGISTER.md`, this master benchmark, the topic production register, and relevant voice/image/renderer process registers.
2. Record the source URL and source video ID. For this benchmark: `kn2DN16uOys`.
3. Extract the actual story structure and map each narrative idea to a distinct visual beat. Keep factual claims traceable; do not invent facts or captions.
4. Approve the Hindi script/caption text before timing or composition.
5. Lock target format, voice, visual model, renderer, release tag, no-extra-audio rule and QC thresholds in the production register before running jobs.

### Stage 2 — Narration generation (Maya2 Native v4)

- Existing service: deployed Modal Maya2 Native v4.0 endpoint; do not create a new endpoint or credential.
- Client/source: `explainer-engine-v6/voice-clone-modal/clone_client.py`.
- Voice: `suraj_maya2`; language: Hindi (`hi`); mastering: `master_broadcast_voice(..., speed=1.0)`.
- Authentication: existing GitHub secret `MODAL_VOICE_API_KEY`, sent as `X-API-Key`; never expose, print, copy into Git, or request its value in chat.
- Encoded narration: MP3, 48 kHz, mono, 192 kbps; validate duration, codec, channels, full FFmpeg decode and SHA-256.
- Verified TTS run: `53183713141`, success.
- TTS Release: https://github.com/sanskaroot/root-media-cloud/releases/tag/why-companies-printing-again-maya2-tts
- Exact reused narration asset: https://github.com/sanskaroot/root-media-cloud/releases/download/why-companies-printing-again-maya2-tts/why-companies-printing-again-suraj-maya2.mp3
- Narration SHA-256: `48433f23d0b4bfa40c26ae20c3d060b3e841685d989c9c48623621c59174bf31`
- Measured duration from MP3: 97.656 seconds.
- TTS QC JSON: https://github.com/sanskaroot/root-media-cloud/releases/download/why-companies-printing-again-maya2-tts/why-companies-printing-again-qc.json
- TTS QC JSON SHA-256: `53313fffebd5ecc30bea476d0a48cba49c29a92262951cc5ce1d7f4b138bc901`.

**Reuse rule:** once narration is approved and hash-verified, cache and reuse the exact MP3. Do not regenerate voice because a downstream storyboard/render/QC stage failed. Regenerate only when the script, voice direction or approved audio itself changes.

### Stage 3 — Visual asset generation (SD Turbo + TAESD)

- Model: `stabilityai/sd-turbo`.
- VAE: `madebyollin/taesd`.
- Device/runtime: CPU, float32.
- Generation settings: 512×512, one inference step, guidance scale 0.0; deterministic per-scene seed in the batch source.
- Generation source: `tools/why-companies-printing-again/sd_turbo_batch.py`; the file contains the actual scene prompts. Preserve prompt-to-scene mapping and save the manifest, file sizes, dimensions, hashes and generation status.
- Verified image batch run: `53184684836`, success.
- Image Release: https://github.com/sanskaroot/root-media-cloud/releases/tag/why-companies-printing-again-sd-turbo
- Inventory: 43 unique PNG files = 36 full-script scene assets + 7 separately named pilot inserts. The pilot's first filename overlaps scene 01, so the Release contains 43 unique files, not 44.
- Asset library: `library/assets/printing-again-v1.json`; validator/CLI: `tools/asset_library.py`; tests: `tests/test_asset_library.py`. Seven library unit tests passed in the recorded validation run.

**Asset gates:** verify exact count, PNG format, dimensions, file integrity and SHA-256; ensure each storyboard reference resolves; produce a contact sheet. Do not mark an image visually approved from a file-open/integrity test alone. The source library currently records visual status as `needs_review`; future projects must preserve this distinction until a human reviews the actual contact sheet/key frames.

**Reuse rule:** use the existing Release assets and their manifest where they match the new script. Cache by immutable Release identity/hash. Do not regenerate existing images after a downstream render failure. New scenes require new prompts/inference and must be registered before generation.

### Stage 4 — Authored Hindi timing (no Whisper / no ASR)

- The user explicitly selected authored Hindi text/timing instead of Whisper/ASR to avoid recognition drift and wasted processing.
- Source text remains authored Unicode Devanagari in the storyboard/builder. No ASR transcript is allowed to replace approved text.
- Probe the actual narration MP3 with `ffprobe`; never use a guessed or hard-coded duration.
- Generate and validate the phrase timing JSON from the approved Hindi script and actual measured audio duration.
- Verified timing: 29 authored phrases / 252 tokens; measured narration 97.656 seconds.
- Important limitation: timing is phrase-weighted/editorial estimation, **not** true phoneme alignment or verified word-level forced alignment. Never advertise it as perfect word sync.
- Immediately parse the generated JSON back with `json.loads`; validate schema, phrase count, token count, positive/ordered time windows and duration bounds before storyboard generation.
- Release evidence includes `narration-hi-authored-timing.json` and `word-timing.json`.

### Stage 5 — Voice-timed storyboard and scene scheduler

- Builder: `tools/why-companies-printing-again/build_motion.py`.
- Map each spoken phrase/semantic anchor to its matching image, authored Hindi caption and distinct shot treatment.
- 43 scene/image references were validated in the final storyboard.
- Scheduler must preserve semantic anchor order, make scene windows positive, monotonic and non-overlapping, avoid short-anchor dead ends, and keep all scene/caption coverage inside the measured narration duration.
- Validate every referenced asset exists before render. Validate captions cover the intended narration from the first through final token.
- Create `storyboard.json`, authored timing JSON and a contact sheet; retain these as production evidence.
- Cache the validated storyboard, generated HTML and copied scene assets with a versioned cache key derived from builder/workflow source identity.

### Stage 6 — Motion design and renderer

- HyperFrames CLI: pinned `0.10.18`.
- GSAP: pinned `3.14.2`.
- Three.js: pinned `0.180.0`.
- Composition: HTML/CSS + GSAP motion + Three.js geometry and camera/particle layers; the composition uses layered imagery, camera motion, parallax, kinetic Devanagari typography, captions, particles/grid/torus/floating-page visual elements.
- Local font: embedded `Noto Sans Devanagari` with a local `@font-face`; every CSS font-family reference must resolve to a declared local font. Do not rely on a remote font or undeclared system fallback.
- Run HyperFrames lint before render. Lint failure is a hard stop.
- Render silent visual video first; do not use PPT/slideshow or a static repeated-card renderer as a substitute.

### Stage 7 — Checkpoints and cache strategy

Reuse versioned caches for:
1. Python/pip packages.
2. Node/npm/npx packages, including the pinned HyperFrames CLI.
3. Pinned GSAP and Three.js node modules.
4. Exact Maya2 narration MP3 and 43 source PNGs.
5. Validated storyboard, timing JSON, HTML and copied scene assets.
6. Silent render plus pre-mux evidence.
7. Final QC-approved MP4 plus evidence.

- Cache keys must change when the builder/workflow inputs change.
- Save each validated checkpoint immediately after that stage succeeds, before a downstream stage can fail.
- On retry, validate checkpoint contents/hashes and resume from the earliest missing/invalid stage. Never repeat successful TTS/image inference or rebuild valid upstream stages unnecessarily.
- Respect the registered aggregate cache budget; log actual hit/miss and sizes. Do not claim a warm-cache speedup unless the run proves a cache hit.
- FFmpeg/ffprobe are verified runner tools; install FFmpeg conditionally only if missing. If apt indexes are stale, refresh indexes before package install. Do not repeatedly install unrelated packages.
- Modal model inference itself is remote and cannot be cached on the GitHub runner; cache the generated narration MP3 instead.

### Stage 8 — FFmpeg final mux and strict QC

- Final output: 1280×720, 30 fps, H.264, `yuv420p`, AAC 192 kbps, 48 kHz, stereo.
- Final mux uses FFmpeg to combine the silent render with the locked narration; no extra music or voiceover unless explicitly requested.
- Pre-mux QC: inspect silent video dimensions, frame rate, positive duration, size and full decode; compare duration to measured narration within the registered tolerance.
- Final QC: use `ffprobe` to assert 720p, 30 fps, H.264, yuv420p, AAC, 48 kHz, stereo, duration within 3 seconds of narration, file size above 1 MB; run a complete FFmpeg decode. Any failed check blocks publication.
- Generate final `qc.json`, `pre-mux-qc.json`, `ffprobe.json`, `silent-ffprobe.json` and `sha256.txt`.
- Run #42 passed the HyperFrames lint/render, pre-mux silent QC, voice mux, strict audio/video QC and complete decode steps.

### Stage 9 — GitHub Release publication

- Publish final MP4 and evidence directly to GitHub Releases; do not rely on Actions artifacts as the delivery destination.
- Final tag: `why-companies-printing-again-final`.
- Verified final MP4 Release asset: 25,902,296 bytes; SHA-256 digest above.
- Release also contains: `qc.json`, `pre-mux-qc.json`, `ffprobe.json`, `silent-ffprobe.json`, `sha256.txt`, `contact-sheet.jpg`, `storyboard.json`, `word-timing.json`, `narration-hi-authored-timing.json`, `index.html`, and `build_motion.py`.
- Only publish after all strict QC checks pass. Read back the Release tag and asset inventory after publishing; verify the MP4, metadata and SHA digest. Never state “released” from a successful render step alone.

## 2. Failure ledger — causes and permanent prevention

| Failure / evidence | Actual root cause | Prevention rule |
|---|---|---|
| First HyperFrames lint failure, Run `53186724709` | Composition ID did not match registered timeline ID; Noto Sans Devanagari lacked renderer-resolvable font declaration; 72 GSAP `fromTo` tweens lacked `immediateRender:false`; Three.js runtime was absent; equal 36-way time split was not voice alignment. | Match composition/timeline IDs; embed local font; set GSAP initial-render behavior correctly; verify Three.js is actually in composition; never divide narration equally and call it sync. |
| Narration timing bootstrap failure, Run `53187902955` | Workflow tried to read `work/audio-duration.txt` before creating/downloading/probing the narration. | Explicitly create work/evidence directories, fetch locked audio and images, probe actual MP3, then generate timing. Validate stage dependencies/order. |
| Runner setup stall / redundant dependency installation | Workflow made unnecessary assumptions about preinstalled tools and performed broad apt setup; runner did not have FFmpeg/ffprobe as assumed. | Verify required binaries first; install only missing FFmpeg/ffprobe. Avoid broad unrelated apt installation. |
| FFmpeg package install HTTP 404, Run `53192977562` | Ubuntu apt package index was stale relative to the mirror. | When FFmpeg is missing, run `sudo apt-get update` before minimal `apt-get install --no-install-recommends ffmpeg`; verify ffmpeg and ffprobe afterward. |
| Source download failure, Run `53193223484` | Malformed doubled-backslash shell continuation made curl parse the URL as a bad hostname (`curl: (3) URL rejected: Bad hostname`). | Keep curl invocation on one line or use exactly one valid shell continuation; validate YAML and inspect the rendered shell command before dispatch. |
| Timing JSON parse failure, Run `53193667955` | Writer appended literal backslash+n rather than a real newline, causing `JSONDecodeError: Extra data`. | Write a real newline or use `json.dump`; immediately parse both JSON outputs and assert schema/count/duration before builder execution. |
| Scene scheduler failure, Run `53194268632` | Two close opening anchors produced a scene window shorter than the hard-coded 0.65-second minimum; the builder failed although voice/assets/timing were valid. | Deterministic bounded scheduler; preserve anchor order, enforce monotonic non-overlap and total-duration bounds; test close anchors and dense scene groups. |
| HyperFrames font lint failure, Run `53196843514` | CSS referenced undeclared `DM Sans`, while only local Noto Sans Devanagari was embedded. | Use the already embedded Noto Sans Devanagari family for all text or embed every additional font locally; lint before render. |
| Corrected branch did not trigger production workflow | Push filter allowed only `main`; commits to the fix branch did not launch this workflow. | Keep the active production branch in the workflow push allowlist and verify the actual run's workflow path, branch and head SHA before trusting it. |

### Other non-failure states — do not mislabel

- Run `53194246279` was cancelled; it was not a render failure.
- Cache miss is not itself a failure. A cache miss must populate a validated cache; warm reuse must be proven by a later hit.
- A successful contact-sheet generation or PNG decode proves technical integrity, not subjective visual quality.
- Authored phrase-weighted timing is not word-level forced alignment.
- A workflow being queued/in progress is not a render or Release success.

## 3. Mandatory regression tests and preflight gates for every future video

Before expensive render:
- [ ] Root, project and benchmark registers read; approved scope recorded.
- [ ] Script/source locked; all factual statements checked.
- [ ] Voice MP3 exists, correct identity, codec/rate/channels, duration measured, full decode and SHA verified.
- [ ] Image manifest and exact source Release identity pinned; all referenced assets exist, decode and match expected dimensions; no duplicate/missing filenames.
- [ ] Contact sheet generated; visual review status honestly recorded.
- [ ] Timing JSON parses; phrase/token counts match; time windows ordered and duration-bounded.
- [ ] Storyboard scene count and caption coverage match manifest; close anchors/dense groups tested.
- [ ] Local font declarations resolve; no undeclared font-family references.
- [ ] Composition ID equals timeline ID; GSAP warnings absent; Three.js runtime is present when required.
- [ ] Workflow YAML and Python syntax/tests pass; correct branch/path trigger verified.
- [ ] Cache keys, cache budget and resume checkpoints verified.
- [ ] Silent render pre-mux QC and final mux QC are mandatory.
- [ ] Full FFmpeg decode passes; ffprobe and SHA evidence produced.
- [ ] Release asset inventory and exact MP4 checksum are read back after publication.

After a failure, stop and record the exact failing stage, run/job/step, error text and root cause in the production register **before** changing code or retrying. Fix the root cause once, add a regression check, and reuse every verified upstream asset/checkpoint. No blind retries.

## 4. Reuse versus regenerate policy

- **Reuse by default:** approved narration, approved image assets, asset manifest, validated timing/storyboard, pinned dependencies, local font, renderer source and checkpoints.
- **Regenerate only when input changes:** narration only for approved script/voice changes; images only for new/changed semantic visual beats; storyboard only when script/timing/assets/design change; render only when composition, inputs or required output profile change.
- **Never regenerate because of a downstream infrastructure or code failure.**
- Keep credentials and secret values out of files, logs, chat and releases. No new paid service, billing, account, provider or secret without explicit approval.
- No Whisper/ASR in this benchmark path; no extra music/voiceover; no PPT/slideshow; no Remotion final renderer.
- Keep delivery in GitHub Releases.

## 5. Current limitations and future upgrade gates

1. Phrase timing is estimated, not true word/phoneme alignment. Improve only with a user-approved listening/manual timing process or a separately approved alignment method; do not silently reintroduce Whisper.
2. The asset contact sheet is generated and published, but visual editorial sign-off is a separate human gate.
3. Run #42 proves a successful end-to-end technical build on its checked-out source revision and release publication. It does not prove every future topic will use the same model, image count, scene count or timing; each topic requires its own register and acceptance checks.
4. The production feature branch/PR merge state must be checked separately. Do not merge to `main` without explicit user approval.

## 6. Source-of-truth files

- Root operating rules: `REGISTER.md`
- Topic production log and detailed run/failure chronology: `register/WHY_BIG_COMPANIES_PRINTING_AGAIN_20270102.md`
- Master visual/storytelling standard: `register/MASTER_EXPLAINER_ENGINE_V7_4_SENTENCE_TO_SCENE_BENCHMARK.md`
- Voice benchmark: `register/MAYA2_NATIVE_V4_TTS_MASTER_REGISTER.md` and `register/MAYA2_NATIVE_V4_TTS_BENCHMARK_RUNBOOK_20261231.md`
- Asset manifest: `library/assets/printing-again-v1.json`
- Prompt/generation code: `tools/why-companies-printing-again/sd_turbo_batch.py`
- Motion builder: `tools/why-companies-printing-again/build_motion.py`
- Workflow: `.github/workflows/why-companies-printing-again-motion.yml`
- Final Release: https://github.com/sanskaroot/root-media-cloud/releases/tag/why-companies-printing-again-final

**Master benchmark status:** GREEN — the recorded workflow completed successfully and the final Release plus evidence were read back. Apply this process as the default reference for future video work, while preserving the limitations and approval gates above.


## Next benchmark creative upgrade registered — 2027-01-02

- User approved the Printing Again video’s voice/text synchronization and overall typography direction, and requested specific improvements for the next benchmark: remove the recurring thin yellow bottom line; use restrained multi-colour emphasis in large headlines; slow text entrances/exits with readable holds; remove dark flashes between image changes; use varied, slower image motion; and expand into designed backgrounds, framed image windows, picture-in-picture and split-screen editorial compositions.
- Full creative specification, timing ranges, layout grammar, transition rules, technical implementation guidance, acceptance gates and research references are registered in `register/NEXT_VIDEO_CINEMATIC_EDITING_UPGRADE_20270102.md`.
- This defines the next benchmark as **v7.5 Cinematic Editorial Composition**, additive to v7.4 sentence-to-scene zero-repeat rules. It does not alter the existing Printing Again MP4 or Release.
- Preserve narration/voice quality, authored timing limitations, Devanagari shaping, mobile readability, free-first tooling, HyperFrames + GSAP + Three.js, FFmpeg QC and GitHub Releases delivery.
- **Status:** REGISTERED for the next video only. No renderer code, workflow, existing video or Release changed in this registration.
