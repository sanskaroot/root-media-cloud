# Asset-First Video Production Pipeline — AI की सीमा (2027-01-02)

## Status
REGISTERED / PARTIAL — source identified and repository contracts inspected; exact source transcript and production assets are not yet available. No new image inference or paid transcription request has been made.

## Source
- YouTube Short: https://youtube.com/shorts/SgcDA9PK5UU
- Video ID: `SgcDA9PK5UU`
- Title: `AI की सीमा || आचार्य प्रशांत`
- Channel: `आचार्य प्रशान्त - Acharya Prashant` (`@ShriPrashant`)
- Duration: 141 seconds
- Source description links to the full talk: https://youtu.be/PUE4D8tiBrA
- Metadata readback: public video; Education category; description dates the talk to 20 December 2026, Kalinga Litfest, Delhi.
- Transcript access: the connected YouTube Video Summarizer returned `planLimitReached` (three free transcript/questions used this week). Do not repeatedly call that exhausted service. Do not claim an exact transcript. The original clip is copyrighted; production script must be an original adaptation/summary, not a verbatim reproduction.

## User-approved production objective
Build a staged asset-first workflow:
1. Source research and original script.
2. Narration script and recorded/generated voice asset, stored separately.
3. Scene-by-scene storyboard and design specification.
4. Generate/download visual assets in batches using the existing Cloudflare Workers AI setup, only after prompts are reviewed and the free quota/cost guard is confirmed.
5. Keep one dedicated GitHub Release per video, containing that video's approved source assets, voice, script, storyboard, manifest and checksums.
6. Record every asset in the central JSON asset library with a stable unique token/asset ID, source video ID, scene ID, role, file/release URL, SHA-256, dimensions/media type, provider/model, provenance/license/rights-review state, and reuse tags.
7. Render only after script, voice, storyboard and required assets are ready; use the existing HyperFrames/GSAP + FFmpeg workflow and registered QC gates.

## Repository facts and boundaries
- Repository: `sanskaroot/root-media-cloud`, default branch `main`.
- Existing asset registry: `library/assets/printing-again-v1.json` (43 unique PNGs / 44 generated outputs). It uses stable `asset_id` values, not a `token_id` field.
- Existing formal asset contract: `production-library/asset-library/asset-manifest.v1.schema.json`; requires SHA-256, source provenance, license ID, commercial-use/redistribution flags and rights-review status. Do not bypass it.
- Existing Cloudflare workflow: `.github/workflows/cloudflare-five-480p-image-test.yml`, FLUX.1 Schnell, five fixed unrelated generic prompts, 854x480 post-inference derivatives. Its successful run is `53191744548`; it is a generic benchmark, not assets for this video. Do not attach its unrelated images to this video.
- Existing Cloudflare secrets are referenced by name only: `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN`. Secret values are inaccessible and must never be logged or copied.
- Existing production library contract says story/script, storyboard, asset library, audio ingest, animation and final render have separate ownership. HyperFrames/GSAP own animation; FFmpeg owns final encoding. No Remotion.
- Video output defaults for this production must follow the user's Shorts format if requested; do not silently change the aspect ratio. Existing project short-form profile is vertical 1080x1920, while landscape default is 1280x720.
- GitHub Actions is the render machine; never require local laptop rendering.

## Required implementation design
- One video-specific folder: `videos/ai-ki-seema-sgcda9pk5uu/` with `source.md`, `script.md`, `voice/`, `storyboard.md`, `design.md`, `credits.md`, `assets/`, `manifest.json`, `renders/`.
- Stable asset token IDs should be deterministic and human-readable, e.g. `ai-seema-scene-01-hero`; token ID must be unique and must not be confused with a Cloudflare API token/credential.
- Extend the central JSON library by adding records, not overwriting or deleting prior assets. Keep the existing asset IDs and schema compatibility. If a separate top-level `library.json` is required, reconcile it with the current `library/assets/*.json` registry before creating a duplicate source of truth.
- Create a dedicated manual-only Cloudflare asset workflow for this video. Use only existing secrets, exact bounded prompts and output count, one request at a time, strict image decode/dimension/SHA validation, sanitized usage metadata, no retries on auth/quota/billing errors, and a dedicated per-video Release. Do not trigger it until the prompt set and provider usage gate are clear.
- Do not claim Cloudflare/R2 download or upload unless the actual endpoint, object IDs and byte/hash readback prove it. Current repo evidence establishes Workers AI image generation workflows, not a verified R2 object-storage library.
- Release creation/upload must be performed by a GitHub Actions workflow using the existing `softprops/action-gh-release` pattern; the connected GitHub chat tool does not expose a direct Release-create/upload operation.
- Voice generation/recording must reuse an approved existing voice route; no new paid TTS, Azure, new credentials or voice clone training without separate approval.

## Gates / known blockers
1. Exact captions/transcript not available through the currently exhausted free transcript connector. A separate one-credit transcript route exists, but is not used without approval. An original adaptation can be written from a reliable summary/source review; it must not be labelled an exact transcript.
2. The connected GitHub interface cannot read secret values and has no workflow-dispatch or direct Release-asset upload operation. Workflow must be manually dispatched by the user if required.
3. Cloudflare free-quota/account-meter status is not directly readable from GitHub. Stop on quota/plan/billing errors; do not enable paid billing.
4. The generic five-image benchmark outputs are not topic-matched and must not be reused.
5. Rights/provenance review is mandatory before commercial/redistribution use of any third-party assets.

## Acceptance criteria
- Original script and source notes saved.
- Voice file exists and decodes; exact duration and SHA-256 recorded.
- Storyboard covers all narration beats and each scene references existing assets.
- Every generated/downloaded asset has a unique token ID, SHA-256, metadata, provenance and rights status in the central library.
- Dedicated video Release exists and readback confirms every expected asset.
- Render starts only after all prerequisites are present; final MP4 passes ffprobe, full decode, audio/video sync and visual QC.
- Root register and this record updated with commit SHAs, workflow run, Release URL, asset count, hashes, tests and blockers.

## Status summary
- IMPLEMENTED: read-only discovery of repository register, asset registry, production contracts and Cloudflare workflow.
- INTEGRATED: none yet for this video.
- TEST EVIDENCE: source metadata verified; generic Cloudflare benchmark run `53191744548` succeeded but is unrelated and not a production asset run.
- BLOCKERS: transcript service weekly free limit; no per-video prompts approved/generated; no voice/script/storyboard/assets/Release yet.


---

## Execution update — transcript, script, storyboard and Cloudflare batch prepared — 2027-01-02

### Transcript evidence
- User approved one transcription credit.
- ProClipper transcription job `3747` completed; video record `7343`; YouTube ID `SgcDA9PK5UU`; Hindi transcript retrieved successfully with timestamps.
- ProClipper reported 26 transcript credits remaining after completion.
- The exhausted Sum.video connector was not retried.
- Transcript was used only to extract high-level ideas. No verbatim transcript is stored in the repository or reused as narration.

### Original production package committed
- `videos/ai-ki-seema-sgcda9pk5uu/source.md` — source metadata and paraphrased research notes.
- `script.md` — original Hindi narration, target 110–125 seconds.
- `storyboard.md` — six narration beats; five generated hero assets cover scenes 01–05, scene 06 reuses existing imagery.
- `design.md` — vertical 9:16 production specification; first batch derivatives 480×854.
- `assets/prompts.json` — exactly five scene-specific Cloudflare prompts with deterministic token IDs.
- `credits.md` — source and rights notes.
- `voice/README.md` — approved voice intake requirements; no new paid TTS, Azure, or voice-clone training.
- Original script is an adaptation, not a transcript or translation. Source audio is not part of the planned release.

### Central library
- Created `library/library.json` and imported all 43 existing legacy records from `library/assets/printing-again-v1.json` without deleting or changing that original file.
- Each imported record now has `token_id = asset_id` and `registry_origin=legacy-import`.
- New Cloudflare assets will be appended only after generation, image decode, dimensions and SHA-256 are verified. The central registry is append-only.

### Cloudflare workflow
- Added `.github/workflows/ai-ki-seema-cloudflare-assets.yml`.
- Manual `workflow_dispatch` only; no push or scheduled trigger.
- Requires explicit input `confirm_generation=yes`; exactly five sequential FLUX.1 Schnell requests; no automatic retries; stops on provider/auth/quota errors.
- Retains original inference images and produces 480×854 vertical derivatives; verifies image decode, dimensions and SHA-256.
- Creates dedicated Release `ai-ki-seema-sgcda9pk5uu-assets-v1`, uploads script/storyboard/prompts/manifest/usage report/checksums, then appends verified records to `library/library.json`.
- Existing Cloudflare secrets only; values are never printed. No paid upgrade, billing setting change, new credential or secret creation.
- The connected GitHub interface does not expose workflow dispatch. The workflow must be started manually from its Actions page. No inference request has yet been made by this workflow.

### Commits
- Source notes: `771c52a736ec973e01598b3e86032e0ef8222097`
- Original narration: `0c77eda4406372345f90c860eecde70b6f1b3e70`
- Storyboard: `114e2c69eb79ea23af47f40d23e3f9b9afa4b150`
- Design: `4e21c3cb2ff67132dbc14223cf5372b66d317205`
- Prompts: `027b79ab8fe52240d6c519125c9ba2fd235dbadf`
- Credits: `5fdac530f9f15fc0e096a9448e32893b7b91be0e`
- Voice intake: `6e732e07e5e8873b75798748a334df565b889687`
- Cloudflare workflow: `443089243fff47da7516b301eb6e7e144e2478d4`
- Central library: `1c2809b73199022442e6cc62b8e87c9459eb84b8`

### Verification / current status
- Readback verified workflow, script, storyboard, five prompts, voice intake and central library.
- Central library readback contains 43 legacy records; no old asset was removed.
- Transcript job completed successfully.
- **IMPLEMENTED:** source research notes, original Hindi script, storyboard, visual prompts, voice intake, manual Cloudflare workflow, central library migration.
- **INTEGRATED:** none of the new image assets yet; workflow is ready but not dispatched.
- **TEST EVIDENCE:** transcript status completed; GitHub readback of all six key artifacts succeeded; 43-record library migration verified.
- **BLOCKED / NEXT USER ACTION:** manual Cloudflare workflow dispatch is required. Set `confirm_generation=yes` to request exactly five images. Until that run completes, no generated image, per-video Release or new asset-library record is claimed.
- Voice recording, final audio verification, render and final MP4 remain pending.


### GitHub workflow registration readback
- GitHub Actions API returned workflow ID `477138068`, name `AI Ki Seema — Cloudflare Asset Batch`, state `active`, exact path `.github/workflows/ai-ki-seema-cloudflare-assets.yml`.
- This confirms GitHub recognizes the workflow definition. It does not mean the workflow has run.
- Manual Actions URL: https://github.com/sanskaroot/root-media-cloud/actions/workflows/ai-ki-seema-cloudflare-assets.yml
- Current asset generation run count for this workflow: zero; no Release or Cloudflare outputs exist yet.


---

## 2027-01-02 — Permanent library-first asset reuse rule + 25 Hero Visuals

### User-approved scope
- For every new video, BEFORE any image inference: read `library/library.json`, search all entries by stable token, semantic tags, subject/scene description and available release metadata; inspect candidate asset metadata/preview where available; reuse a verified matching image rather than regenerate it.
- Generate only concepts with no suitable reusable library match. Do not treat a text prompt as an existing image asset; only an actual file/release asset with verified metadata/hash qualifies.
- Append every newly generated/verified asset to the central library with stable token ID, source video, scene/concept, prompt, provider/model, source dimensions, derivative dimensions, SHA-256, Release URL, provenance, rights status and reuse tags.
- This library-first gate is mandatory for every future video workflow, not only AI Ki Seema. Register each audit and generation result.

### AI Ki Seema 25-concept audit
- Video: `SgcDA9PK5UU`; source script: `videos/ai-ki-seema-sgcda9pk5uu/script.md`.
- Requested concepts: Machine; Human; Intelligence; Understanding; AI; Human Data; Knowledge; Human Heritage; Fast Processing; Independent Intelligence; Direction; Question; Answer; Fear; Ego; Old Belief; Attachment/Delusion (Moh); Questioner; Arjuna; Krishna; Mahabharata; Dialogue; Self-reflection; Powerful Tool; Responsibility.
- Readback of `library/library.json`: 43 registered assets, all 43 are legacy assets for Printing Again (`source_video=kn2DN16uOys`, tags/filenames for print, banking, finance, cyber risk and documents). No suitable visual match for the 25 AI Ki Seema concepts was found.
- Existing five entries in `assets/prompts.json` are prompts only; they are NOT generated images and are NOT counted as reusable library assets.
- Audit outcome: 0/25 reusable verified matches; 25/25 concepts require a first-time generation unless a later preflight discovers a match.

### Cloudflare efficiency / image handling constraints
- Use existing Cloudflare Workers AI FLUX.1 Schnell and existing GitHub secrets only; no new credentials or paid plan/billing change.
- One sequential inference request per missing concept, minimum supported steps (4), concise high-information prompts, no retries on provider/auth/quota/billing errors.
- Do not request a second image generation for 480p/720p. Preserve the provider's original response; make a single local post-inference resize/crop derivative for the target edit profile. Post-inference resizing does not reduce inference Neurons; it only avoids a second inference.
- Do not claim a guaranteed Neuron total or free quota without provider metering. Capture usage fields when returned; stop immediately if quota/billing errors occur.
- Release only the assets actually generated and validated; append only validated new assets to the central library. Never register prompt-only entries as images.

### Status at registration
- Register-first audit complete. No Cloudflare request has been made for these 25 concepts yet.
- Current Cloudflare workflow is the earlier five-image version and must be upgraded to library preflight + missing-only generation before dispatch.
- GitHub connector has no workflow-dispatch capability; after workflow update and validation, manual Actions dispatch remains required.
- No asset Release, downloaded image bundle or final render is claimed at this point.


### Implementation update — 25 library-first hero visuals — 2027-01-02

- Expanded `videos/ai-ki-seema-sgcda9pk5uu/assets/prompts.json` to 25 individual, deterministic hero prompts with unique `token_id` and `reuse_key` values; all prompts use a consistent vertical cinematic documentary style and no embedded text/logos.
- Upgraded `.github/workflows/ai-ki-seema-cloudflare-assets.yml`: manual-only dispatch; verifies central library identity; checks each concept against existing `reuse_key`, token ID and tags; for a candidate it downloads the exact release asset and verifies SHA-256 + image decode before reuse; otherwise makes one sequential Cloudflare FLUX.1 Schnell request at 4 steps.
- Workflow creates one local 480x854 JPEG derivative from each provider original; preserves the original inference output. No second 480p/720p inference call. Stops on provider errors without retry. Captures provider usage fields when available; does not claim an estimated Neuron total or guaranteed free quota.
- New generated library records carry `reuse_key` plus semantic tags so future video jobs can discover/reuse them. Reused images are packaged as verified copies but are not duplicated as new library records.
- **REGISTER-FIRST AUDIT:** central library contains 43 assets, all associated with Printing Again. No exact reusable match for the 25 AI Ki Seema hero keys was present; existing prior five prompts were not image files and were not counted. Audit result: 0 reusable exact-key matches; 25 concepts queued for generation.
- **Static readback checks:** {"prompt_count":25,"unique_tokens":25,"unique_reuse_keys":25,"library_count":43,"library_entries":43,"workflow_manual_only":true,"workflow_25_gate":true,"workflow_library_scan":true,"workflow_hash_validation":true,"workflow_steps4":true,"workflow_no_retry":true,"workflow_one_local_derivative":true,"workflow_new_metadata":true}
- Commits: 25 prompts `e87524c35f39a83e81f35a94af3d975e286754d9`; workflow final `2a0b5cb95899caa08fd371139d95b81c83aee518`; first register update `8281e2379e13f6c4841b59615a87afa0285d28ac`; root register policy update `40f5264a1aa6487cb5aab26654facdbc7e70c3e9`.
- **NOT YET EXECUTED:** no Cloudflare inference, image download, Release creation or library append has occurred. GitHub connector has no workflow-dispatch capability. User must manually dispatch the updated workflow with `confirm_generation=yes` at the Actions URL below. Stop if Cloudflare returns quota/billing/auth failure; do not enable paid billing.
- Actions URL: https://github.com/sanskaroot/root-media-cloud/actions/workflows/ai-ki-seema-cloudflare-assets.yml
- Status: IMPLEMENTATION PARTIAL / runtime generation pending.


### Audit precision correction — 2027-01-02
- The 43-record library metadata was reviewed; all records belong to Printing Again. No exact stable-token/reuse-key match exists for the 25 new AI Ki Seema prompts.
- Some broad labels (for example digital-future or pause-reflect) could be semantic candidates, but the underlying image bytes could not be visually inspected through the connected GitHub tools in this session. They are therefore **not counted as verified reusable matches** and are not automatically reused. A future visual audit may promote one if its actual composition fits.
- Workflow reuse is fail-closed: only a matching token/reuse key/tag with a release URL, matching SHA-256 and successful image decode qualifies. Otherwise it generates a new image.
