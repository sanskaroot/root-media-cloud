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
