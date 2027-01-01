# Why Are Big Companies Printing Everything Again? — Production Register

**Video source:** https://youtube.com/shorts/kn2DN16uOys
**Video ID:** `kn2DN16uOys`
**Production batch:** `why-companies-printing-again`
**Date:** 2027-01-02
**Status:** M1 GREEN; M2 GREEN; M3 GREEN; M3B GREEN; M4 GREEN (Run #42 HyperFrames render + pre-mux QC passed); M5 GREEN (final FFmpeg mux, strict QC/full decode and Release readback passed). Visual editorial sign-off remains a separate human review gate.

## Locked production pipeline
1. Hindi narration using the already-deployed Modal Maya2 Native v4.0 endpoint and locked `suraj_maya2` voice.
2. SD Turbo image batches only (do not substitute another image model).
3. HyperFrames + GSAP + Three.js motion assembly; no slideshow/PPT renderer.
4. FFmpeg final render and full decode/QC.
5. Publish final deliverables to a GitHub Release.

## TTS execution contract
- Reuse `explainer-engine-v6/voice-clone-modal/clone_client.py`.
- Endpoint: `https://srjsings--sanskaroot-maya2-cloner-maya2cloner-generate.us-east.modal.run`.
- Authentication: existing GitHub secret `MODAL_VOICE_API_KEY` in `X-API-Key`; never print or commit the secret.
- Locked voice: `suraj_maya2`; language: `hi`.
- Master with `master_broadcast_voice(..., speed=1.0)`.
- Output: MP3, 48 kHz, mono, 192 kbps; verify duration, codec, channels, full FFmpeg decode and SHA-256.
- Release tag: `why-companies-printing-again-maya2-tts`.
- No Azure, no Chatterbox/LoRA fallback, no new credentials, no voice re-registration, no paid Modal Model API.

## Approved narration script — TTS batch 1

सोचिए...

जिस दुनिया ने हमें सिखाया कि भविष्य डिजिटल है...
आज वही दुनिया अपने सबसे जरूरी डेटा का प्रिंटआउट क्यों निकाल रही है?

दुनिया भर में साइबर हमलों और डिजिटल सिस्टम की परेशानियों ने एक बड़ा सवाल खड़ा कर दिया है।

अगर आपका बैंकिंग सिस्टम बंद हो जाए...
आपका क्लाउड अकाउंट खुलना बंद हो जाए...
और आपके जरूरी डिजिटल दस्तावेज़ अचानक आपके हाथ से निकल जाएँ...
तो आपके पास क्या बचेगा?

हाल ही में Xerox के शेयर में जबरदस्त उछाल देखने को मिला।

लेकिन असली कहानी सिर्फ एक कंपनी के शेयर की नहीं है।

असली कहानी है उस भरोसे की, जो हमने डिजिटल सिस्टम पर कर लिया है।

बांग्लादेश में कई बैंकों की ऑनलाइन सेवाएँ प्रभावित हुईं।
पुर्तगाल में बड़े बैंक की डिजिटल सेवाओं पर साइबर हमले का असर पड़ा।
फ्रांस में बड़े वित्तीय साइबर हमले की आशंका सामने आई।
और भारत में भी बैंकिंग साइबर फ्रॉड के मामले सामने आते रहे हैं।

अब एक मिनट रुककर अपने बारे में सोचिए।

आपका बैंक स्टेटमेंट...
आपकी प्रॉपर्टी के कागज़...
आपके इंश्योरेंस के दस्तावेज़...
आपके जरूरी पहचान और वित्तीय रिकॉर्ड...

क्या इन सबकी सुरक्षित कॉपी आपके पास है?

याद रखिए...

डिजिटल सुविधा जरूरी है।
लेकिन डिजिटल सिस्टम पर निर्भरता के साथ जोखिम भी आता है।

अपने महत्वपूर्ण दस्तावेज़ों की सुरक्षित प्रिंट कॉपी रखिए।
साथ ही उनका सुरक्षित डिजिटल बैकअप भी बनाकर रखिए।

क्योंकि असली समझदारी सिर्फ डेटा सेव करने में नहीं...
बल्कि मुश्किल वक्त में उस डेटा तक पहुँच बनाए रखने में है।

डिजिटल रहिए, लेकिन पूरी तरह डिजिटल सिस्टम के भरोसे मत रहिए।

## Milestone evidence ledger

| Milestone | Acceptance evidence | Status |
|---|---|---|
| M1 — Script | Script recorded above | READY |
| M2 — Maya2 TTS | Run 53183713141 success; MP3/QC published to Release; SHA-256 recorded in report | GREEN |
| M3 — SD Turbo | 36-scene batch run 53184684836 success; 44 image generations across pilot + full batch; 43 unique PNG Release assets because 01_digital_future.png was reused/overwritten by the full batch; manifest published | GREEN |
| M4 — Motion | HyperFrames/GSAP/Three.js build and render evidence | PENDING |
| M5 — Final | FFprobe + full FFmpeg decode + SHA-256 + Release asset | PENDING |

## Prior verified reusable evidence
The canonical Maya2 runbook is `register/MAYA2_NATIVE_V4_TTS_BENCHMARK_RUNBOOK_20261231.md`.
Previously verified run: https://github.com/sanskaroot/root-media-cloud/actions/runs/52906412423
Previously verified output: 69.105s, MP3, 48 kHz mono, FFmpeg decode PASS.
This is historical evidence for the engine only, not evidence that this video's TTS has completed.

**Canonical sequence:** Register first → Implement → Verify → Commit → Report.


## M3 visual coverage correction — 36 visual beats
The first 8-image batch was only a hero-frame pilot and is not accepted as full-script visual coverage. The SD Turbo batch was expanded in commit `d20a69622d5c3b5f1452f9dacf63e22ba3bc813b` to 36 individually prompted visual beats, covering:
- Digital future, digital promise, global data, printout revival and corporate printing.
- Cyberattack, banking system disruption, inaccessible banking/cloud accounts and unavailable documents.
- Xerox/printing industry, market chart and digital trust/dependence.
- Bangladesh, Portugal, France and India financial-system establishing visuals plus global cyber risk.
- Personal reflection, bank statement, property papers, insurance, identity and financial records.
- Digital convenience, hidden dependency, invisible risk, paper archive and secure physical document protection.
- Encrypted digital backup, dual-layer resilience, emergency access and final balanced digital/paper message.

**Visual coverage rule:** one image per distinct visual beat or meaningful visualizable object/concept, not one image per sentence and not a fixed 8-image cap. A storyboard pass must map every narration line to one or more visual beats before motion assembly. SD Turbo remains the required image model; no substitution. The 36 images are a first complete visual-coverage batch, not a claim that every spoken word needs a separate image.


## Reusable asset library — policy and implementation target
**Library rule:** every production asset batch must be indexed in a versioned JSON library so future videos can discover and reuse suitable visuals instead of regenerating them. Release assets are the durable binary store; the JSON library is the searchable metadata/catalogue layer. Never store image binaries as base64 inside the JSON.

**Initial library catalogue:** `library/assets/printing-again-v1.json`
- Indexes all 43 unique currently published PNG assets: 7 separately retained pilot-only files plus 36 full-script visual-beat files. The 8th pilot output used the same filename as full-batch scene 01 and was replaced on the Release.
- Each entry records a stable asset ID, filename, direct GitHub Release URL, source video/batch, model, dimensions where verified, scene/visual tags, reuse status and provenance.
- New production batches append entries rather than overwriting prior assets. Duplicate detection uses SHA-256 when available; identical assets should point to one canonical asset record with aliases.
- Future search/reuse should filter by semantic tags, scene purpose, aspect ratio, model and licence/provenance. Reuse is preferred when the asset fits the new storyboard; do not force a poor visual match.
- A library entry is not proof of visual quality. Human visual review remains the acceptance gate before an asset is promoted to `approved`; generated assets start as `needs_review`.
- Keep the JSON schema versioned. Validate unique IDs, required URLs, file existence, SHA-256 and metadata before publishing.

## Cache and reusable runtime policy
- Cache only repeatable model weights and dependency downloads (SD Turbo, TAESD and pip packages); do not cache per-run generated PNGs as the model cache.
- Use GitHub Actions cache with deterministic keys derived from OS, Python version, model IDs/revisions and dependency lock/version set. Restore fallback may use a broader prefix; save under the exact key.
- Respect the repository's 10 GB cache budget; monitor cache size/evictions and avoid adding large duplicate caches. Cache is an optimization, never the only source of truth.
- On cache miss, download normally. Record hit/miss, restored bytes, model-load time, dependency-install time and total batch time in run manifest/register.
- Do not claim speedup until a cold-run vs warm-run comparison is measured. No paid cache or external storage is approved.

## Standard production sequence (mandatory)
1. **REGISTER FIRST:** record objective, script, constraints, pipeline versions, cache/library plan, acceptance criteria and milestone IDs in the Master Register before implementation.
2. **WORK SECOND:** implement in small, reproducible batches; reuse existing models, code, assets and credentials; avoid unnecessary reruns.
3. **RESULT THIRD:** verify workflow status, output counts, dimensions, decode/integrity, hashes, direct Release URLs and timing. Report only evidence-backed results.
4. **LIBRARY UPDATE:** index every reusable output and its provenance in versioned JSON; update tags/metadata and register the library commit and validation evidence.
5. **CLOSE MILESTONE:** update the Master Register with exact commands/settings, workflow/run links, commits, test evidence, cache results, library paths and blockers before proceeding.

**M3 evidence:** workflow run https://github.com/sanskaroot/root-media-cloud/actions/runs/53184684836 completed successfully. Release tag: `why-companies-printing-again-sd-turbo`. The Release currently exposes 43 unique PNG files representing 44 generation outputs (the pilot and full batch share the filename 01_digital_future.png) and `manifest-sd-turbo.json`. The 36-image manifest validates the full batch; the 8 pilot files remain separately identified as pilot assets, not part of the 36-scene manifest.


## M3B — JSON library validator and semantic search (GREEN)
**Objective:** make the JSON visual library safely reusable by later video batches through deterministic validation and tag/status search.

**Implementation scope**
- Add a dependency-free Python CLI to validate schema version, declared asset count, required fields, unique asset IDs, safe PNG filenames, supported review statuses, HTTP(S) Release URLs and filename/URL consistency.
- Add semantic tag/status/batch search with JSON output suitable for future storyboard automation.
- Add unit tests using temporary fixture libraries; tests must not require network, model downloads, credentials or GPU.
- Add a lightweight GitHub Actions workflow triggered only by library/tool/test changes.
- Keep binaries in GitHub Releases; do not embed image bytes in JSON.
- URL existence checks are optional and separate from offline validation; never make a network check a requirement for unit tests.

**Acceptance criteria**
1. The current 43-entry catalogue validates with zero errors.
2. Search by tags and status returns deterministic matching asset records.
3. Duplicate IDs, missing fields, bad URLs, wrong count and unsupported statuses fail validation.
4. Unit tests pass in a CPU-only Python standard-library environment.
5. Master Register records workflow run, commit SHAs and evidence before M3B is marked GREEN.

**Execution boundary:** read-only catalogue validation/search; no image regeneration, no Release mutation, no credential use and no paid service.


### M3B implementation and test evidence
- CLI: `tools/asset_library.py` — dependency-free validate and exact-tag/status/source-batch search.
- Tests: `tests/test_asset_library.py` — 7 offline unit tests covering valid catalogue, duplicate IDs, count mismatch, bad URL, missing field, unsupported status and deterministic multi-tag search.
- CI: `.github/workflows/asset-library-check.yml` — validates JSON, runs tests and executes a search smoke test.
- Successful workflow: https://github.com/sanskaroot/root-media-cloud/actions/runs/53185635486
- Evidence from job log: `VALID: 43 assets; schema 1.0.0`; `Ran 7 tests`; `OK`; search smoke test returned 43 matching assets.
- Initial run 53185570421 failed because the PNG filename regex was over-escaped. Root cause was corrected in the validator; the successful run above uses corrected regex. No asset files or releases were modified during validation.
- Implementation commits: validator final fix `9ed4ecb735e14d3bb36cab45330a3b5cb29f344e`; tests `b7593140c7de728d433bdf292516be40050a0c1d`; CI workflow `90549c948e014b9d09f592d3981b7a68c1734681`.
- Security boundary: read-only JSON validation/search; no model download, GPU, network request, credentials, billing or Release mutation.
- Remaining limitation: current validator checks URL structure and filename consistency, not remote HTTP availability or image visual quality. Those remain separate review gates.


## M3C — SD Turbo/TAESD model cache integration (registered before implementation)
**Objective:** reduce repeat-run model download time by caching Hugging Face model files in GitHub Actions, within the repository's 10 GB cache budget.

**Scope**
- Cache only Hugging Face model repository files under a dedicated `HF_HOME`; never cache generated PNG outputs as model weights.
- Keep existing `actions/setup-python` pip cache for Python wheels.
- Use a deterministic cache key containing runner OS, Python/runtime version, model IDs and explicit cache schema version.
- Restore with a compatible prefix; save only on cache miss and only when cache directory is non-empty and below a conservative 8.5 GB safety threshold.
- Log cache hit/miss, directory size and model-load/batch timings. No speedup claim until cold/warm measurements are available.
- Cache miss must transparently fall back to normal Hugging Face download.
- No new credentials, paid storage or external cache provider.

**Acceptance criteria**
1. Workflow restores or misses cache without breaking generation.
2. First cold run completes and saves a bounded cache.
3. A subsequent run reports cache hit and reuses model files.
4. Both run manifests/logs capture cache outcome and size.
5. Master Register records cold/warm evidence, timing comparison and exact cache key.

**Execution boundary:** GitHub Actions cache only, free-tier budget guard, CPU-only SD Turbo + TAESD unchanged. If cache action cannot save due repository quota, workflow must still complete without cache.


## M3C — model cache first cold-run evidence (PARTIAL; warm test deferred)
- Workflow run: https://github.com/sanskaroot/root-media-cloud/actions/runs/53185769401 — completed successfully.
- Exact cache key: `sd-turbo-Linux-py311-torch280-diffusers0352-sdturbo-taesd-cache-v1`.
- Restore outcome: MISS (no cache existed at start).
- Model cache after download: 4,932 MB; under the 8.5 GB guard.
- Save outcome: successful; log confirms `Cache saved with key` and 3,599,509,049 bytes uploaded.
- All 36 scene PNGs generated and Release updated successfully.
- Warm restore and cold-vs-warm timing comparison are intentionally deferred to the next video. Do not trigger another run for this video. No speedup claim. M3C remains PARTIAL until a later warm-run proof.
- This run does not establish that model cache was hit; only the first cold download and successful save are proven.

## M4 — this video motion assembly (REGISTERED BEFORE IMPLEMENTATION)
**Objective:** turn the 36 SD Turbo stills and locked Maya2 narration into a cinematic 16:9 explainer, not a slideshow.
**Implementation:** create an editable 1280x720 HTML composition using HyperFrames CLI 0.10.18 + GSAP 3.14.2. Each of the 36 images is a scene/visual beat with layered image treatment, controlled camera push/pan, parallax-style depth overlays, kinetic Devanagari typography and scene transitions. Use the existing Maya2 MP3 as the sole narration track; no extra music or voiceover. Three.js may be used only if it materially contributes; do not force a 3D dependency where the available 2.5D composition is stronger.
**Render/QC:** render silent H.264/yuv420p at 1280x720, 30 fps; mux the exact Maya2 MP3 with FFmpeg; verify duration, dimensions, frame rate, audio codec/sample rate/channels, full decode, sampled-frame motion and SHA-256. Inspect representative frames. Publish MP4 + QC + editable source to the existing production Release.
**Execution boundary:** reuse only existing assets, existing credentials and free GitHub Actions. No Cloudflare dependency, no new secrets, no paid APIs, no Azure, no alternate image model, no extra music. Do not overwrite the source TTS release.
**Acceptance:** 36/36 visual beats represented; voice audible and fully decoded; final output non-empty; no black gaps; correct 720p landscape profile; output hash and Release URL recorded. M4/M5 stay pending until the evidence is available.


## M4-R1 — failed first motion render: root cause and quality rework (REGISTERED BEFORE REIMPLEMENTATION)
**Failed run:** https://github.com/sanskaroot/root-media-cloud/actions/runs/53186724709
**Root cause from HyperFrames lint (not an FFmpeg failure):**
1. Composition element used `data-composition-id="printing-again-v1"` while timeline registered as `window.__timelines.root`; HyperFrames requires the IDs to match. This was a hard lint error.
2. `Noto Sans Devanagari` was referenced without a renderer-resolvable font declaration; Devanagari captions could fall back to an incorrect generic font. This was a hard lint error.
3. 72 GSAP `fromTo` tweens did not set `immediateRender:false` after the first tween, producing baseline/seek warnings and risking incorrect scene states.
4. Initial composition had no Three.js runtime and divided narration evenly into 36 scene slots. Equal-duration slots are not voice alignment and are rejected for final acceptance.
**Failure evidence:** job 164702570508, step 9 “HyperFrames lint and render”; errors `timeline_id_mismatch` and `font_family_without_font_face`; 2 GSAP warnings; render and mux skipped. Download/build of narration and all 36 primary images passed.

**Revised visual inventory:** Release contains 36 full-script assets plus 7 separately named pilot assets (43 unique PNG files; the pilot's first filename was overwritten by full-batch scene 01). Pilot assets:
- `02_printer_revival.png` — printing revival / Xerox return
- `03_cyber_threat.png` — cyber-risk insert
- `04_banking_disruption.png` — banking disruption insert
- `05_global_finance_network.png` — global financial network
- `06_critical_documents.png` — critical records montage
- `07_secure_backup.png` — backup/resilience insert
- `08_digital_and_paper.png` — paper + digital dual-layer resilience
Use them only when storyboard relevance and image QC justify it; do not force every image into the edit. Preserve all 36 full-script scene assets as the baseline coverage set.

**Revised execution plan**
- Produce a scene/shot storyboard mapping the actual narration to visual beats, with an image candidate, text overlay, motion treatment, and entry/exit timing for every beat.
- Generate Hindi word/segment timestamps from the locked Maya2 narration using the repository's existing whisper.cpp CPU pipeline; normalize timestamps using `transcription/word_timing.py`. If ASR transcript confidence/coverage or timing is insufficient, fail closed and require manual timing correction rather than reverting to equal-duration scene splits.
- Use HyperFrames for timeline orchestration and capture; GSAP for precise motion/typography; Three.js for real 2.5D/3D scene elements (layered image planes, depth parallax, animated data/network geometry, document stacks, camera movement and particles) only where the shot design benefits. No static slideshow.
- Use renderer-supported, explicitly declared Noto Sans Devanagari font assets; do not depend on generic OS fonts or an unresolved remote font.
- FFmpeg performs final voice mux/encoding, loudness and full-decode QC. Verify each visual beat against actual voice timestamps, no scene gaps/overlaps, captions within safe margins, readable Devanagari, 720p/30 fps H.264 yuv420p, audio duration and hash.
- Create a contact sheet + automated image integrity/size/duplicate checks for the 43 Release images. Human visual approval remains required before any image is promoted to approved; do not claim visual inspection from automated checks alone.

**Acceptance gate:** all narration phrases covered with word/segment timing; all selected images semantically match the spoken line; old pilot assets reused only when relevant and quality-acceptable; actual Three.js code present in the rendered composition; HyperFrames lint clean; GSAP warnings resolved; font check clean; sampled frames reviewed; full FFmpeg decode passes; final MP4, QC, storyboard/timing JSON, contact sheet and SHA-256 published to the production Release. M4/M5 remain BLOCKED/PENDING until these proofs exist.


## M4-R2 — user-directed simplification: Whisper removed; authored Hindi text and timing
**User instruction (Jan 2, 2027):** skip Whisper; do not allow ASR-generated Urdu/script drift; author the Hindi text directly in the HyperFrames composition and avoid spending time on speech recognition.

**Changes**
- Removed the Whisper.cpp build, model download, ASR and word-timing parser from the motion workflow.
- Motion workflow creates deterministic phrase-level timing from the approved Hindi storyboard anchors; visual beats are placed inside those phrase windows. This is an estimated phrase alignment, not true word-level forced alignment; do not claim word-perfect sync.
- All visible Hindi captions/headlines are authored Unicode Devanagari strings in `build_motion.py`; no ASR text is displayed.
- Bundled Noto Sans Devanagari locally from Ubuntu `fonts-noto-core`, declared with `@font-face`; no dependency on Google Fonts/network font fallback.
- Retained 43-asset image audit/contact sheet, HyperFrames lint/render, GSAP transitions, Three.js geometry/parallax layers, FFmpeg voice mux and strict QC.
- Audio duration is probed from the actual Maya2 MP3 and used for render-duration QC; removed the previous hard-coded duration check.

**Commits**
- Whisper removal and authored phrase timing: `18352b2928482c35111db3f1f40f3731cd49571c`
- Local Devanagari font workflow: `97f2995e420b8e1f785ba85dc2edae9b9712ba9d`
- Local font-face composition: `7da6e8f22d8a2848a45f7a67a04ec3790a8debeb`

**Caveat:** phrase-level timing is an editorial estimate proportional to phrase word count. It is intended to keep visual order and text in Hindi while avoiding Whisper; final frame review remains necessary to assess actual narration alignment. M4 stays PARTIAL until HyperFrames lint, render, FFmpeg full decode and final Release are verified.


## M4-R3 — align authored script, narration duration and visual assets; workflow bootstrap repair
**User direction (Jan 2, 2027):** use the approved Hindi script as the exact source for visible text, use the supplied Maya2 narration as the timing reference, and select/use images according to the meaning of each spoken line. Keep Whisper/ASR out of the pipeline.

**Failure evidence / root cause:** run https://github.com/sanskaroot/root-media-cloud/actions/runs/53187902955 failed in step 6 before storyboard/render. The timing step attempted to read `work/audio-duration.txt`, but the current workflow did not create `work/`, download the narration MP3, or probe its duration. This is a workflow bootstrap/order defect, not a HyperFrames or font failure. The existing timing implementation also used proportional phrase-length estimates; this is only a coarse timing fallback and must not be described as actual speech-boundary alignment.

**Corrective implementation:**
- Restore explicit setup/download steps before timing: create work/evidence directories, download the exact Maya2 MP3 from the TTS Release, download the SD Turbo Release's 43 PNGs, verify counts and file integrity, then use ffprobe on that exact MP3.
- Keep the approved Hindi script and authored Devanagari text as the sole text source. Do not pass ASR output into the composition.
- Map every authored phrase/scene to its semantically matching primary image; use the seven pilot images only as additional inserts where the visual match is strong. Scene titles/captions must remain in Hindi/Devanagari and must not invent narration claims.
- Use the measured narration duration and explicit phrase/scene timing table for the composition. Proportional phrase timing is marked estimated; it is not word-level sync. A later timing refinement must be based on listening to the supplied voice and manually adjusting phrase boundaries, without Whisper.
- Remove stale SRT/VTT/Whisper-model assets from the Release upload list unless those files are actually generated in this no-ASR workflow.

**Acceptance:** asset/audio downloads and count checks pass; voice duration is probed from the exact MP3; authored Hindi script text and relevant image choices are represented in storyboard; HyperFrames lint/render passes; FFmpeg mux/full decode and output QC pass; MP4 and evidence are published. M4/M5 remain PARTIAL/PENDING until all evidence exists.


**M4-R3 implementation commits:** register-first correction `d074d18ae1fe1e15ea60a73e8f53e1cfc626bbc2`; restore narration/43-image downloads and ffprobe duration `a2db8f0572594a29b4b852f787ab5675c9d02320`; full approved-script timing `5881ae2cf84e6abc7ab4737f132b2720acf4d5df`; correct storyboard timing provenance `85646402039d6645d4d55695f15abe69efd10801`.
- Latest workflow run after the timing-provenance fix: https://github.com/sanskaroot/root-media-cloud/actions/runs/53188171461 — PENDING at time of register update.
- An earlier run from the register-only commit was still executing the dependency-install step and uses the old workflow revision; the latest corrected workflow is queued behind it due the no-cancel concurrency policy. Do not treat either as render evidence until the corrected run completes.


## M4-R4 — Runner bootstrap correction (2027-01-02)

- Investigation: the active render run #53188202348 remained at the dependency-install step; no download, storyboard, HyperFrames render, or FFmpeg mux had started.
- Root cause candidate isolated to unnecessary apt-get update plus bulk apt installation on the GitHub-hosted Ubuntu runner. The runner image already supplies FFmpeg, ffprobe, CMake, build-essential, and Git; installing them again is redundant and can stall on package mirrors.
- Planned correction: verify preinstalled binaries, install only pinned Pillow, resolve the installed Noto Devanagari font through fontconfig, and install fonts-noto-core only if the font is genuinely absent. Remove apt-get update.
- Preserve 43 image inputs, Maya2 narration, Hindi authored phrase timing, HyperFrames/GSAP/Three.js, 720p/30fps, H.264 CRF18, AAC 192kbps, and full-decode QC.
- No changes to TTS or image-generation releases. No quality downgrade or new paid service.
- Status: correction registered; implementation and fresh-run evidence pending.


## M4-R5 — Reusable CI cache plan (2027-01-02)

**User direction:** cache recurring FFmpeg/HyperFrames/Three.js/GSAP/TTS-related pipeline resources instead of repeatedly downloading or installing them, while staying inside the existing 8.5 GB cache budget.

**Cache boundaries**
- FFmpeg/ffprobe: use the preinstalled GitHub Ubuntu runner binaries; do not download or cache another FFmpeg distribution.
- HyperFrames CLI, GSAP, Three.js: persist npm/npx package caches using a versioned cache key. HyperFrames is invoked through npx, so its package cache is included.
- Python/Pillow: persist pip's download/wheel cache with a versioned key.
- Maya2 TTS: inference runs on the existing remote Modal service; the model/server runtime is not present on the GitHub runner and cannot be cached there. The generated narration MP3 is already persisted in the TTS Release and may be cached as a reusable input by Release/tag identity.
- 43 SD Turbo PNG inputs: may be cached as reusable source inputs keyed by the existing image Release tag; never cache the rendered MP4 as a dependency.
- Preserve the existing HF model cache. Establish an aggregate 8.5 GB planning ceiling: HF cache maximum 7 GB, dependency caches maximum 1 GB, reusable narration/image input cache maximum 0.5 GB. Log cache hits/misses and measured sizes; fail closed rather than exceed limits.
- Do not claim actual savings until a successful warm run proves cache hits and restored sizes.

**Status:** plan registered before implementation. Workflow changes and warm-run evidence pending.


**M4-R5 implementation**
- Motion workflow now restores/saves Python pip, npm/npx (including HyperFrames package cache), and pinned GSAP/Three.js node_modules caches using versioned cache keys.
- Motion workflow now restores/saves the exact Maya2 narration MP3 and 43 SD Turbo PNG source inputs, keyed to the locked Release identities. Cache is saved immediately after input validation, before render.
- Cache ceilings: toolchain 1,000 MB; narration + 43 images 500 MB. Existing SD Turbo HF model cache ceiling reduced from 8,500 MB to 7,000 MB, leaving 1,500 MB for the other caches under the 8.5 GB aggregate planning budget.
- FFmpeg/ffprobe remain runner-provided binaries and are verified rather than redundantly installed or cached. Noto font is resolved from runner fontconfig; package installation is conditional.
- TTS inference itself remains on the remote Modal Maya2 service and cannot be cached on the ephemeral GitHub runner. The already-generated narration MP3 is cached as a workflow input.
- Commits: cache plan 36b570d45cf84bd10da9b79632e390b20524db16; toolchain/input cache implementation b1f12650f098104e9b8268d283e1dd503e0147ed; save inputs immediately after validation 71fb075d0c9d33fb7a2bf191aa2f61f9c272d3c1; HF budget adjustment 70d58a7335f4eeccdffb47f48854fbf22b5610a5.
- Pending: validate YAML/workflow execution, first cold cache save, then next-run warm cache hit. No runtime speedup claim until warm-hit evidence.

- Follow-up validation fix: corrected two escaped shell line continuations in the source-download command and explicitly primes HyperFrames via npx before saving the npm/npx cache, so the first successful cold run actually stores the CLI package. Commit: 2be0ba6183c0b125db8eac9a74e7cd1c593ba4a1.


## M4-R5 execution retry — 2027-01-02

- Previous run #23 (53190294889) was cancelled before a job started; it is not execution evidence. The stale earlier run #16 (53188202348) has now terminated with failure, so the concurrency queue is no longer blocked.
- Trigger a fresh full motion workflow from the current main revision to validate cold caches, HyperFrames lint/render, FFmpeg mux, strict QC, and Release publication. Do not mark GREEN until the run and release assets are verified.


## Cloudflare Workers AI single-image test — process and metering record (2027-01-02)

- Full isolated test record: [CLOUDFLARE_WORKERS_AI_SINGLE_IMAGE_TEST_20270102.md](CLOUDFLARE_WORKERS_AI_SINGLE_IMAGE_TEST_20270102.md).
- Successfully called Cloudflare Workers AI REST API with the existing GitHub secrets `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN`; no secret values exposed.
- Model: `@cf/black-forest-labs/flux-1-schnell`; one request; 4 inference steps; prompt stored in the Cloudflare test Release.
- Successful run: https://github.com/sanskaroot/root-media-cloud/actions/runs/53189788174
- Published test image: https://github.com/sanskaroot/root-media-cloud/releases/download/cloudflare-single-image-test-20270102/cloudflare-flux-1-schnell-test.jpg
- Output reported by inference job: JPEG 1024×1024; 608,662 bytes; SHA-256 `97153b3d702b44dfcd14e515b22c5fc3b694eec470ea548f63e088a94312f419`. Pillow image verification and Release upload passed.
- Cloudflare uses Neurons (GPU-compute units), not ordinary LLM prompt tokens. Official pricing page: https://developers.cloudflare.com/workers-ai/platform/pricing/. It lists 10,000 free Neurons/day, shared across Workers AI models, resetting at 00:00 UTC; usage above this on Workers Free fails rather than silently overcharging. Paid overage is listed at $0.011/1,000 Neurons.
- Pricing-based estimate for the 1024×1024, 4-step FLUX.1 Schnell test: 4×4.8 + 4×9.6 = **57.6 Neurons**, or **0.576%** of 10,000; theoretical ~**173 same-setting images/day** if no other Workers AI usage and no independent rate limits. Estimated equivalent price $0.0006336; within Free daily allocation the charge is $0.
- This is an estimate, NOT an account-meter reading: the successful workflow did not persist a per-request usage field, and account dashboard usage is not available through the GitHub connector. The exact daily image count is not guaranteed.
- Integrity discrepancy: workflow log reports generated output as 608,662 bytes and SHA above, while GitHub Release API reports 490,686 bytes and a different asset digest. Re-download and hash the Release binary before asserting byte-identical publication.
- Cache boundary clarification: the motion pipeline caches reusable packages, the generated Maya2 narration MP3, and the 43 SD Turbo source images. FFmpeg/ffprobe are verified runner-provided tools, not duplicated into cache; remote Maya2 model inference itself cannot be cached. The Cloudflare test image is persisted in its Release, but is not yet included in the 43-image motion input cache or production storyboard. New image prompts still require new inference; caching avoids re-generating an already-created image, not the compute for a genuinely new image.


## M4-R6 — user-requested immediate render retry (2027-01-02)

- User explicitly instructed: proceed with making the video now.
- Rechecked current workflow source on main: trigger includes changes to this production register; workflow_dispatch is also enabled.
- Reuse locked Maya2 narration, 43 SD Turbo PNGs, authored Hindi phrase timing, HyperFrames + GSAP + Three.js, 1280x720/30fps, FFmpeg H.264/AAC mux, strict full-decode QC, and final Release tag `why-companies-printing-again-final`.
- No new TTS or image generation; no Whisper/ASR; no extra music; no paid provider.
- This register update intentionally triggers a fresh render workflow run. Status remains PARTIAL until GitHub Actions shows a successful run and the final Release MP4/QC assets are verified.


## M4-R7 — FFmpeg runner dependency root cause and correction (2027-01-02)

- Latest immediate retry run `53192391045` failed before any source download, storyboard, HyperFrames render or mux.
- Exact log evidence: step 7, “Verify runner tools and install only required dependencies”, exited with `Required runner tool missing: ffmpeg`.
- Root cause: workflow assumed GitHub-hosted `ubuntu-24.04` runner preinstalled FFmpeg/ffprobe. That assumption is false for the runner image used by this job.
- Corrective change: install the Ubuntu `ffmpeg` package only when either `ffmpeg` or `ffprobe` is missing, then verify both binaries. Keep CMake/Git/fontconfig verification and conditional Noto font installation. Do not run a broad `apt-get update` or install unrelated build tools.
- Preserve locked assets, voice, storyboard, rendering stack, final encoding and strict QC. No new provider, credentials, paid service, TTS or image generation.
- Status remains PARTIAL until a fresh run passes setup, input validation, HyperFrames lint/render, FFmpeg mux, full decode, strict metadata QC and final Release verification.


## M4-R8 — stale Ubuntu package index caused FFmpeg install failure (2027-01-02)

- Run `53192977562` failed at step 7 before any video inputs were downloaded or render work began.
- Exact log: FFmpeg package install attempted; Ubuntu mirror returned HTTP 404 for `libsndfile1` and `libcaca0`; apt ended with exit code 100 and advised refreshing package indexes.
- Root cause: the previous M4-R7 fix installed FFmpeg when missing but intentionally skipped `apt-get update`; the hosted runner's preloaded apt package index was stale relative to its mirror.
- Corrective action: when ffmpeg/ffprobe are missing, run `sudo apt-get update` followed by `sudo apt-get install -y --no-install-recommends ffmpeg`; then verify both binaries. This is conditional and only runs on a missing binary. No unrelated build packages are installed.
- No new provider, credentials, TTS, image generation or paid service. Preserve all locked production inputs, 720p/30fps output and strict QC.
- Status remains PARTIAL until a fresh workflow passes setup, downloads, storyboard build, HyperFrames lint/render, FFmpeg mux, full decode, metadata QC and final Release verification.


## M4-R9 — malformed curl continuation blocked narration download (2027-01-02)

- Latest corrected-apt run: https://github.com/sanskaroot/root-media-cloud/actions/runs/53193223484; job 164723230869.
- Verified setup now succeeds: FFmpeg 6.1.1 and ffprobe verified; Noto Sans Devanagari installed; Pillow installed.
- Failure moved to step 8, “Reuse cached Maya2 narration and SD Turbo images or download once”. Exact log: `curl: (3) URL rejected: Bad hostname`; PNG download, timing, storyboard, HyperFrames, mux and QC were skipped.
- Root cause: the YAML shell command's curl URL line ends in a doubled backslash (`\\`) rather than a valid single shell continuation. The earlier M4-R5 note that line continuations were fixed was not reflected in the currently executed workflow source; this discrepancy is explicitly recorded.
- Minimum correction planned: replace the multi-line curl invocation with one single-line curl command. Do not alter the URLs, cache rules, assets, storyboard, renderer, encoding or QC.
- Execution boundary: reuse existing Maya2 narration and 43 SD Turbo PNGs; no new inference, credentials, providers, paid service or destructive release changes.
- Status: PARTIAL; register-first correction recorded. Fresh run must prove source downloads, authored Hindi timing, HyperFrames lint/render, FFmpeg mux, full decode, strict QC and final Release assets before GREEN.

- M4-R9 implementation: replaced the malformed multi-line curl command with a single-line invocation in workflow commit `1cc75ae39d453a5781ae7cf2f0bd489efa98535d`. Register-close commit triggers a fresh run using the corrected workflow revision.


## M4-R10 — timing JSON emitted invalid trailing data; storyboard builder blocked (2027-01-02)

- Latest corrected-input run #35: https://github.com/sanskaroot/root-media-cloud/actions/runs/53193667955; job ID \`164724674073\`; checked-out commit \`b422f26f6703e074e9b05acc3c67f69081987edd\`.
- Steps 1–11 passed: runner setup, FFmpeg/ffprobe, font/Pillow, source downloads, 43-PNG count, narration full decode, measured duration (97.656 s), cache save, and authored Hindi timing generation (29 phrases / 252 tokens; no ASR).
- Step 12, “Build voice-timed storyboard and 3D composition”, failed before HyperFrames/GSAP/Three.js install or rendering. Exact traceback: \`tools/why-companies-printing-again/build_motion.py:54\`, \`json.loads(Path(a.words).read_text(...))\`, \`JSONDecodeError: Extra data: line 1414 column 2 (char 23338)\`.
- Root cause identified from the executed workflow heredoc: both \`Path(...).write_text(... + '\\\\n', ...)\` statements append the two literal characters backslash+n instead of a newline terminator. This leaves invalid trailing data after otherwise valid JSON. The generated JSON is therefore rejected by the builder.
- Minimum correction to verify against current source: write a real newline terminator (\`+ '\\n'\`) or use \`json.dump(...)\` followed by a real newline. Add a regression check in the timing-generation step that parses both emitted JSON files with \`json.loads\` before the storyboard builder runs; assert the expected 29 phrases / 252 tokens and valid JSON object shape. Do not modify timing allocation, narration, assets, scene builder, renderer, encoding, or QC beyond what is necessary.
- Cache evidence: input cache miss was populated successfully with narration + 43 PNGs (reported 20 MB). Do not re-download or regenerate these assets on the next run; verify cache hit.
- No HyperFrames render, FFmpeg mux, final QC, or Release publication occurred in this run. No new TTS/image inference, paid provider, secret, or billing action.
- **REGISTER FIRST:** this diagnosis is recorded before any implementation. Next gate: inspect the exact current workflow heredoc and builder contract; implement only the newline + JSON self-validation correction; validate the generated JSON locally/in a lightweight test; then launch one fresh full run.
- **Status:** PARTIAL / ROOT CAUSE IDENTIFIED / CORRECTION NOT YET IMPLEMENTED.


- **M4-R10 correction implemented:** workflow commit \`ee012b647695ce24a6b6ff8c3e48ef01e0a2cf3d\`. Both timing JSON writers now append an actual newline character, not a literal backslash+n. Added immediate \`json.loads\` readback validation for both files, expected phrase count, matching token count (>35), and narration-duration consistency before storyboard construction.
- **Source readback:** workflow blob SHA \`4cbe5a92c3ee8072223151879ed4cbe2d13385ad\`; exact two writers and validation block re-fetched from GitHub. No doubled newline suffix remains in the timing-generation step.
- **Runtime verification pending:** the workflow's push-triggered run must show the JSON validation passed, then storyboard build, HyperFrames render, FFmpeg mux, full decode, strict QC, and Release publication. Do not report GREEN until all are verified.
- **Status:** correction committed and source-readback verified; full production run pending.


## M4-R11 — consolidated end-to-end failure audit and checkpoint-resume correction gate — 2027-01-02

**User direction:** stop serial one-error-at-a-time retries; audit the full production path and correct known defects together. This entry is recorded before implementation on branch `fix/printing-again-end-to-end-20270102`.

### Latest runtime evidence
- Run #38: `53194268632`, job `164726564410`, checked-out main commit `d47fb4ef3651d02e4f82dc1e96e2b9d5bdd7a4fa`; overall FAILURE.
- Reuse was successful: input cache HIT restored 19,907,061 bytes (~19 MB); exact narration MP3 and all 43 PNGs were reused; no TTS or image regeneration/download occurred. Audio full-decode passed; measured duration 97.656 seconds; authored timing JSON validation passed (29 phrases / 252 tokens).
- Exact failure: builder stopped at `voice window too short: 01_digital_future.png`. The first anchor `सोचिए` and next anchor `जिस दुनिया ने हमें` are close together under phrase-weighted estimated timing, producing a scene window shorter than the hard-coded 0.65-second minimum. This is a scene scheduling defect, not a missing asset, bad JSON, TTS, or HyperFrames failure.
- Toolchain cache was a MISS in this run. Because the job failed before GSAP/Three.js/HyperFrames installation and the cache-save steps, the dependency cache was not populated. The existing input cache was restored correctly.

### Consolidated source audit findings / required fixes
1. **Scene scheduler:** replace brittle fail-on-short-window behaviour with deterministic minimum-duration scheduling across the full narration; preserve semantic anchor order, enforce positive monotonic scene windows, ensure every referenced image exists, and ensure all scenes fit inside measured narration duration. Keep the existing authored script/voice and disclose phrase-weighted timing as estimated—not true phoneme/word alignment.
2. **Durable storyboard checkpoint:** cache validated timing JSON, storyboard JSON, generated HTML and copied scene assets under a versioned key derived from the builder/workflow source. On a warm retry, validate and reuse this checkpoint and skip timing generation + storyboard construction; never rebuild successful upstream stages after a downstream render/mux/QC failure.
3. **Dependency cache:** preserve the existing pinned Python/npm/HyperFrames/GSAP/Three.js cache; populate it immediately after successful install/prime and before render so a render failure does not lose the work. Keep measured cache-size ceilings and cache-hit/miss evidence.
4. **Asset/evidence validation:** validate all 43 PNGs decode, build a contact sheet, verify every storyboard scene reference exists, and include the contact sheet in the final Release. Do not describe a contact sheet as published unless the file is generated and uploaded.
5. **Pre-mux and final QC:** inspect the silent render before mux (dimensions, fps, codec/pixel format, positive duration and voice-duration tolerance); then retain final MP4 metadata checks and full decode. Validate storyboard/caption coverage against measured duration. Fail before publishing if any gate fails.
6. **Release truthfulness:** publish only files that are actually generated; include MP4, QC, ffprobe, SHA256, timing, storyboard, HTML/source and contact sheet. Do not overwrite a verified final release unless the new output has passed all QC gates.

### Locked boundaries
- Reuse exact Maya2 narration and 43 SD Turbo images. No TTS, image regeneration, Whisper/ASR, paid services, new credentials, or extra music.
- Keep 1280x720, 30fps, H.264/yuv420p, AAC 192kbps/48kHz, existing HyperFrames + GSAP + Three.js and FFmpeg pipeline.
- No destructive cleanup or replacement of source assets. No release publication until complete QC passes.

### Acceptance gates
- Unit/synthetic tests cover close anchors, dense multi-image groups, minimum duration, monotonicity, final duration bound, missing images, empty timing and malformed JSON.
- Validate YAML and Python syntax; run builder against cached 43 images and exact 97.656-second timing; verify storyboard/contact sheet and deterministic output.
- One controlled Actions run must show input cache HIT, checkpoint cache MISS then save, toolchain cache save, successful lint/render, pre-mux QC, final mux/full decode/QC, and final Release readback.
- A subsequent warm retry must demonstrate checkpoint + toolchain cache HIT and skip upstream builder work. Do not claim this until observed.

**Status:** REGISTERED / implementation pending on feature branch. No new TTS/image inference, paid service, Release overwrite, or final-video success claimed.


### M4-R11 implementation update — source changes committed on feature branch
- Scene scheduler: deterministic ordered-anchor scheduling with a bounded minimum window; short opening anchors no longer hard-fail. Strictly advance anchor search; verify full-duration coverage and monotonic non-overlapping scenes. Added explicit timing JSON schema/token validation and missing-asset validation.
- Regression tests: tests for close anchors, dense targets, short-duration scheduling, malformed/empty timing JSON and missing image assets. Workflow runs YAML parse, Python compile and these tests before production work.
- Checkpoint resume: versioned caches for validated storyboard/HTML/assets, silent render and final QC-approved MP4. Downstream failures resume at the earliest missing checkpoint; warm final-package retries validate SHA256 + full decode and skip rendering/mux. Cache keys include builder/workflow source identity.
- Visual/QC evidence: validate all 43 PNGs, create a contact sheet, verify 43 storyboard scenes and full narration caption coverage, pre-mux silent render QC, final 720p/30fps/H.264/yuv420p/AAC/48kHz/stereo QC and full decode.
- Cache budget: preserve the registered 8.5 GB planning ceiling by capping HF 7,000 MB + inputs 500 MB + toolchain 700 MB + storyboard 50 MB + silent render 125 MB + final package 125 MB. Caches above their stage cap are not saved.
- Commits: scheduler 879dfbd9021d3fbde7da32bd113f03012b5d3a2e; tests d0a17d824ddd63f2df2aa84157fef735c9d70a04; checkpoint workflow f31a21a0164d1da7ddcfdeec742aa987f0e5920a; pre-mux QC/contact sheet 7e10cd0860a294cfaaf7ea7020736940c953917e; consolidated tests c2ebc9a537ed4595b270e97882497aa59380bae3; final cache/resume a625636d79f2d1e6bc3c3408d95bbc2be1362173; cache budget/checksum 850459eab4bced6c177adafce4410f166e2609a3; input validators d314c4b21fbc4df8a91f41d2bfbfd40edd833ead; validator tests 16f11208906642b033f3a161e47741229cd4e90d; strict anchor order 58ee398b76d29239b48593419f7acc2f1482eee6; 43-scene/caption coverage e2f1058ebd49c4b182d51e88071fe1c389367d11; final workflow commit is recorded by the branch readback.
- Status: implementation source readback pending; runtime tests/render/Release still NOT VERIFIED. No TTS/image generation or paid service used.


### M4-R11 final source readback — 2027-01-02
- Final workflow fixes also correct stale FFmpeg-install comments, report the actual input-cache fallback result, rebuild an incomplete input cache, require the local Devanagari font in a restored storyboard checkpoint, and verify SHA256 from repository root.
- The GROUPS manifest contains exactly 43 image references; the workflow checkpoint gate now asserts 43 scenes (not 36) and caption coverage from the first through final narration token.
- Latest workflow commit: 74392a8d82c59eada5b6b94b74917b86a87237e7. Source readback and static inspection completed on the feature branch. Runtime tests and render are still pending.


### M4-R11 execution-status update — 2027-01-02
- Re-read the exact Run #38 job log (job `164726564410`): cache restored successfully; Maya2 MP3 full decode passed; 43 PNG assets reused; duration `97.656` seconds; Hindi timing validation passed with 29 phrases and 252 tokens.
- Exact old-run failure: `voice window too short: 01_digital_future.png`. This is the defect addressed by the PR's bounded scene scheduler. The failed run used the pre-correction workflow/builder, so do not treat it as a runtime test of PR #187.
- PR #187 is OPEN / NOT MERGED; head SHA `5d633dbc13122b2dceb4ad12f46f65381b7ad92e`. The PR-head check list included unrelated successful contract checks, failed SANSKAROOT KIDS render checks, and in-progress Whisper preflight checks. Printing Again workflow execution on the corrected head is not yet evidenced.
- Existing assets remain locked for reuse; no TTS, image generation, ASR, paid provider or destructive cleanup performed.
- Next: establish PR merge/check requirements, merge only after required gates are satisfied, then execute the corrected workflow and verify all stage checkpoints, final MP4 decode/QC and Release readback.
- Status: REGISTER UPDATED; corrected runtime render and Release remain NOT VERIFIED.


### Manual workflow handoff — 2027-01-02
- User requested the workflow be made available so they can press Run workflow themselves; no workflow dispatch was triggered by the assistant.
- Ready branch: `fix/printing-again-merge-ready-20270102`; workflow: `.github/workflows/why-companies-printing-again-motion.yml`; `workflow_dispatch` is present.
- Regression test `tests/test_printing_again_scene_schedule.py` is present on this branch and should run before asset preparation/render.
- User action: Actions → Printing Again — Voice-Synced 3D Motion → Run workflow → select `fix/printing-again-merge-ready-20270102` → Run workflow.
- Reuse the existing Maya2 narration and 43 SD Turbo PNGs. No paid generation or TTS regeneration. Await run logs, final MP4 QC and Release readback before GREEN.


### M4-R12 — Run #41 HyperFrames font lint failure — 2027-01-02
- User-triggered workflow dispatch Run #41: `53196843514`, branch `main`, commit `2caa8c0f40bb9bf7a2e0966467180e7773d40b11`; job `164734712834`; result FAILURE.
- Verified successful gates: YAML + scene scheduler regression tests; Python/Node toolchain cache HIT; dependency install/HyperFrames prime; input stage completed. Storyboard checkpoint was not restored (cache miss), so timing/storyboard build was bypassed only because the run used the main workflow's cache state and not the corrected feature branch.
- Exact blocking error from HyperFrames lint: `font_family_without_font_face: dm sans`. Builder CSS references `DM Sans` in body fallback and `.hud`, `.copy small`, `.brand`, but declares only `Noto Sans Devanagari`; renderer stops before video render.
- Approved minimal correction: remove undeclared `DM Sans` references and use the already embedded local `Noto Sans Devanagari` family for all text (the Latin glyphs are supported), or explicitly embed DM Sans locally. Prefer no new font download/dependency; keep one embedded font and rerun lint.
- Boundary: do not regenerate narration or images, no Whisper/ASR, no paid services, no Release overwrite until final QC. Corrected branch remains `fix/printing-again-merge-ready-20270102`; manual dispatch must select this branch, not `main`.
- Status: BLOCKED at HyperFrames lint; MP4/render/Release not produced by Run #41. This entry is registered before implementation.


### M4-R12 implementation — font lint correction committed
- Replaced all `DM Sans` family references in the motion builder with the already embedded `Noto Sans Devanagari` family; no new font download, dependency, paid service or credential.
- Builder commit: `528ae5233ba8bb48e755962732e08490df4518e2`; source readback confirms zero remaining `DM Sans` references and the local `@font-face` declaration remains.
- Next verification: workflow push run on `fix/printing-again-merge-ready-20270102`; require HyperFrames lint PASS, render, pre-mux QC, final mux/full decode/QC and Release readback. Existing narration and 43 images remain reuse-only.
- Status: source fix committed; runtime lint/render not yet verified; no final MP4 claim.


### M4-R13 — corrected branch was not wired to push trigger — 2027-01-02
- Readback of `.github/workflows/why-companies-printing-again-motion.yml` shows `push.branches: [main]`; therefore commits to `fix/printing-again-merge-ready-20270102` do not automatically launch this production workflow. Only `workflow_dispatch` can run that branch until the trigger list is amended.
- The previous pushes triggered unrelated `open-model-word-png-pilot.yml`, not the Printing Again motion workflow. No Printing Again run exists yet for the corrected branch.
- Approved correction: add the active fix branch to the motion workflow push branch allowlist, preserving `main` and existing path filters. Then use the resulting branch-specific workflow run to verify lint/render/QC. No merge to main without approval.
- Status: registered before workflow trigger edit; MP4/Release remains not produced.


## M4/M5 final end-to-end verification — Run #42 GREEN (2027-01-02)

- **Workflow:** `why-companies-printing-again-motion.yml`; run `53197385240`; job `164736420722`; branch `fix/printing-again-merge-ready-20270102`; head `24526bf67a4b3adace55ce49970001bfa881adee`.
- **Result:** GitHub Actions run completed with conclusion `success`. Every production step reported success, including setup, input/cache reuse, Hindi timing, storyboard, 43-image integrity/contact sheet, HyperFrames lint/render, pre-mux silent-render QC, FFmpeg narration mux, strict final QC/full decode, final checkpoint and Release publication.
- **TTS reused:** Maya2 Native v4.0 / `suraj_maya2`, Hindi, TTS run `53183713141`; 97.656-second MP3; SHA-256 `48433f23d0b4bfa40c26ae20c3d060b3e841685d989c9c48623621c59174bf31`. No TTS regeneration in Run #42.
- **Images reused:** SD Turbo + TAESD CPU batch run `53184684836`; 43 unique 512×512 PNG assets (36 full-script + 7 pilot inserts). No image regeneration in Run #42.
- **Timing/storyboard:** 29 authored Hindi phrases / 252 tokens; actual narration duration probed from MP3; 43 scene/image references; phrase-weighted timing is estimated, not phoneme/word-level alignment. No Whisper/ASR.
- **Renderer:** HyperFrames CLI 0.10.18, GSAP 3.14.2, Three.js 0.180.0; embedded Noto Sans Devanagari; HTML/GSAP/Three.js layered motion, parallax, camera/particle/geometry and authored Hindi captions.
- **Final profile:** 1280×720, 30 fps, H.264, yuv420p, AAC 192 kbps, 48 kHz stereo; strict workflow checks and complete FFmpeg decode passed.
- **Release:** https://github.com/sanskaroot/root-media-cloud/releases/tag/why-companies-printing-again-final
- **MP4:** 25,902,296 bytes; SHA-256 `15850d791e9da1ec4d7b0cb6175662ccc19c7f8062c1f375fc721a3977d0ef50`.
- **Published evidence:** MP4, QC JSON, pre-mux QC, final/silent ffprobe JSON, SHA-256 file, contact sheet, storyboard, phrase/word timing JSON, rendered HTML and builder source.
- **No paid generation, new credential, Whisper/ASR, extra music/voiceover, or Actions-artifact delivery was used.**

**Permanent master-reference instruction:** Future video work must read `register/MASTER_BENCHMARK_VIDEO_PRINTING_AGAIN.md` before starting, in addition to this production register, root `REGISTER.md`, the v7.4 visual standard and the applicable voice/asset process registers. The master benchmark records the full successful pipeline, reusable stages, exact QC and the failure-prevention ledger.

**Editorial limitation:** Automated PNG integrity/contact-sheet creation and successful technical rendering do not prove every image is aesthetically perfect. The asset library retains `needs_review` status; human visual review is still required before describing all images as editorially approved.


## Next benchmark creative upgrade registered — 2027-01-02

- User approved the Printing Again video’s voice/text synchronization and overall typography direction, and requested specific improvements for the next benchmark: remove the recurring thin yellow bottom line; use restrained multi-colour emphasis in large headlines; slow text entrances/exits with readable holds; remove dark flashes between image changes; use varied, slower image motion; and expand into designed backgrounds, framed image windows, picture-in-picture and split-screen editorial compositions.
- Full creative specification, timing ranges, layout grammar, transition rules, technical implementation guidance, acceptance gates and research references are registered in `register/NEXT_VIDEO_CINEMATIC_EDITING_UPGRADE_20270102.md`.
- This defines the next benchmark as **v7.5 Cinematic Editorial Composition**, additive to v7.4 sentence-to-scene zero-repeat rules. It does not alter the existing Printing Again MP4 or Release.
- Preserve narration/voice quality, authored timing limitations, Devanagari shaping, mobile readability, free-first tooling, HyperFrames + GSAP + Three.js, FFmpeg QC and GitHub Releases delivery.
- **Status:** REGISTERED for the next video only. No renderer code, workflow, existing video or Release changed in this registration.
