# Asset-First Video Production — YouTube Short xCya2QmemlY (2027-01-02)

## Status
PARTIAL — original script and prompts are complete; 22 hero visuals and the dedicated Release were generated successfully. Central-library registration initially failed due to a concurrent main-branch push; the race-safe fix is now committed and awaits a manual rerun of the registration workflow.

## Source
- URL: https://youtube.com/shorts/xCya2QmemlY
- Video ID: xCya2QmemlY
- Title/channel/duration: pending metadata readback.
- Script policy: create an original Hindi adaptation/summary; do not reproduce the copyrighted transcript verbatim.

## Mandatory workflow
1. Retrieve Hindi transcript using the existing ProClipper route; record actual credit balance and job evidence.
2. Write source notes and original narration script.
3. Extract every meaningful hero word/concept across the complete script; number and map to scenes.
4. Read the current central library before generating anything. Reuse only verified topic-matching files with valid release URL + SHA-256; prompt-only entries do not count.
5. Create one Cloudflare FLUX.1 Schnell prompt per missing hero concept. Sequential, minimum 4 steps, no retries for quota/auth/provider errors. Preserve original response; create requested 480p/720p derivative locally only. No extra inference for resizing.
6. Download and validate every image; record dimensions, media type, SHA-256, provenance, rights status, stable token ID and reuse tags.
7. Append verified assets to central library and publish them in a dedicated per-video GitHub Release via a manual-only Actions workflow.
8. Render only after voice, storyboard, all required assets and QC gates are ready.

## Security / cost boundary
- Existing GitHub secrets only: CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN; never expose values.
- No new credentials, paid upgrade, billing change, or unapproved paid service.
- Never assume Cloudflare free quota or invent Neuron usage.
- Stop on auth/quota/provider failure; no blind retries.
- Connected GitHub chat tools are read/write for repository files but do not directly dispatch workflows or upload Release binaries; user manual dispatch may be required.

## Register-first audit
- Root REGISTER.md read; latest SHA: 717c2d7f4f1efa10ffa86a41816784e2ba6c9141.
- Previous detailed production register read: register/ASSET_FIRST_VIDEO_PIPELINE_AI_SEEMA_20270102.md, SHA ad33fcfd2bbbea854dc97ca511f6193265452157.
- Central library read: library/library.json, SHA e1acc891eda907c47e83b809bfc072b02aaa582a; declared asset_count 68. This includes a completed 25-image AI Ki Seema batch. These are not presumed relevant to this new video; semantic matching is required.
- No transcript request or image inference has been made at registration time.

## Evidence log
- REGISTER FIRST: complete.
- Transcript: pending.
- Script / hero concepts / prompts: pending.
- Library match audit: pending.
- Image generation/download/release: pending.
- Voice/render: out of scope until assets are complete.

## Final report contract
IMPLEMENTED / INTEGRATED / REUSED / TEST EVIDENCE / SECURITY & EXECUTION-BOUNDARY / SHA / BLOCKERS.
Status only GREEN / PARTIAL / BLOCKED with evidence.


---

## Execution update — transcript, original script, hero prompts and manual image workflow — 2027-01-02

### Transcript and source metadata
- ProClipper job `3750` completed; video record `7346`; YouTube ID `xCya2QmemlY`; Hindi; 109 seconds; title `1 लैपटॉप 20 मिनट ₹60,000 करोड़ गायब ! | #shorts #cryptonews #northkore #ankitavasthisir` (source title metadata retained from provider; display title in video listing is `1 लैपटॉप 20 मिनट ₹60,000 करोड़ गायब ! | #shorts #cryptonews #northkorea #ankitavasthisir`). Credits: 26 before, 25 after; one credit consumed.
- Transcript was used for research/paraphrase only. No verbatim transcript was committed as narration.
- Fact-check sources reviewed: TRM Labs (USD 6.36B / 10 blockchains / ~20 min), Chainalysis (North Korea attribution and freeze tracking), Elliptic (complex incident; laptop not necessarily sole cause), AP and Reuters (customer-loss cover/replenishment context). The transcript's unclear rupee figure and unverified 40% weapons-funding statistic were not repeated as established facts.

### Production package committed
- Folder: `videos/binance-crypto-heist-xcya2qmemly/`.
- `source.md`: metadata, source notes, fact-check caveats and references.
- `script.md`: original Hindi narration/adaptation; not a transcript/translation.
- `storyboard.md`: 22 hero concepts mapped to 22 beats.
- `design.md`, `credits.md`.
- `assets/prompts.json`: 22 unique vertical 9:16 prompts and stable token/reuse IDs.

### Central library audit
- Current library readback: 68 records, SHA `e1acc891eda907c47e83b809bfc072b02aaa582a`.
- 43 legacy Printing Again assets have no SHA-256 in the central library and are not eligible for verified reuse.
- 25 AI Ki Seema images have SHA-256/release URLs, but their subjects are not semantically relevant to this crypto-heist storyboard.
- Result: **0/22 verified topic-matching reusable images; 22/22 concepts require generation**. No new asset has been appended.

### Cloudflare workflow
- Added manual-only workflow: `.github/workflows/binance-crypto-heist-assets.yml`.
- GitHub Actions readback confirms active workflow ID `477152349`.
- Static checks: exactly 22 prompts / 22 unique tokens; correct source ID and prompt path; explicit yes/no manual confirmation; sequential FLUX.1 Schnell with 4 steps; local 480x854 derivatives; SHA-256 checks; no retries on failures; existing secret names only; dedicated Release tag `binance-crypto-heist-xcya2qmemly-assets-v1`; append-only central-library update.
- Workflow has not been dispatched. No Cloudflare inference, image download, Release or new library record is claimed. User must manually run it with `confirm_generation=yes`.
- No Cloudflare quota/Neuron meter was available in this readback. No paid upgrade, billing change or new secret.

### Commit evidence
- Register created: `27030e73a105d35524743440c4eec2154a329e18`.
- Root register registration commit: `25002e9c8e1ebd4041bafe5637a606bc6c489334`.
- Source: `fbecbce8ec44ef324a735071688671056dfe2e8f`.
- Script: `d8a5d9f65e78c4b888ae9785417c419f5f294b7b`.
- Storyboard: `0c71d7e32fd3b66bdafef5dbea2a0b7be6dd2917`.
- Design: `c258df8de1a1bc29fcbd740c76e444e1b9eda17d`.
- Credits: `d067cda324e218021bd716661ddfc888335b1c32`.
- Prompts: `09802a1c99934b1b7b8faf6d0201e8622089f0dc`.
- Workflow: `e9aa860350076fb35b9c4f1253554e9352a6bc94` (follow-up static readback confirms workflow active).

### Status
**PARTIAL** — transcript, original script, 22 hero concepts/prompts, source research and manual image workflow implemented and verified. Image generation/download, Release publication, voice and final render remain pending.


### Workflow hardening and final static verification
- Added semantic reuse tags to all 22 prompts and upgraded the workflow preflight to compare those tags against central-library asset tags before deciding whether to generate.
- Increased workflow timeout to 60 minutes to accommodate sequential provider requests; still 4 steps per inference and no retry on any failure.
- Latest prompt commit: `391f994addebe14d948994d68546c649c65d1899`.
- Latest workflow commit: `4537ff38bb0481be5c75718624e8ea1588a4129d`; GitHub file readback SHA: `beaf4fd2b5ac0d396878c8e75c95ff4be635270e`.
- Final static checks passed: 22 prompts, 22 unique token IDs, semantic tags on all prompts, manual-only trigger, 22-count guard, semantic library matching, 4-step requests, 60-minute timeout, SHA-256 field integrity, dedicated Release tag and append-only library registration.
- Final library readback remains 68 entries with 0 records for this video. No generation or download has run.

## 2027-01-02 — Crypto asset workflow failure diagnosis and race-safe repair

- Failed Actions run: [53203827856](https://github.com/sanskaroot/root-media-cloud/actions/runs/53203827856), workflow ID `477152349`, job `generate-assets`.
- Root cause proven by job log: all generation/preflight and Release steps succeeded; the final library append step created commit `d7791b8`, then `git push` was rejected with `[rejected] main -> main (fetch first)`. Another main-branch commit landed after runner checkout; this was a non-fast-forward race, not a Cloudflare/image-generation failure.
- Release verified: tag `binance-crypto-heist-xcya2qmemly-assets-v1`, **54 uploaded assets** = 22 original JPEGs + 22 local 480x854 derivatives + 10 support files. No image regeneration is needed.
- Workflow repaired in `.github/workflows/binance-crypto-heist-assets.yml`: append step now fetches latest main, rebuilds the append from the latest central JSON, preserves matching token/hash records, refuses conflicting hashes, and retries bounded push races up to five times.
- Fix commit: `2e04016888872af175f632240e8b17e92de14154`; workflow file blob SHA: `2cc177ec0340f848d6cd8c8854689e44c4333ed9`.
- No second Cloudflare inference is required. Fixed workflow must be manually dispatched with `confirm_generation=yes`; library-first preflight should reuse already generated images when their verified Release assets are found. Central-library inclusion remains unverified until rerun.
- **Status: PARTIAL** — image generation and Release GREEN; central-library append pending verification. Rights review remains pending.
### No-inference registration path added
- Do NOT rerun the generation workflow for this already-generated batch; it could issue new Cloudflare inference requests.
- Added `.github/workflows/binance-crypto-heist-register-assets.yml` (commit `13dfd3691c28fe174810ccef3bfb16836a7456f6`). It downloads the existing Release `usage-report.json`, validates source ID and exactly 22 asset records, then idempotently appends matching SHA-256 records to the latest central library with bounded retry on concurrent pushes. It makes no Cloudflare API calls and performs no image generation.
- Manual dispatch URL: https://github.com/sanskaroot/root-media-cloud/actions/workflows/binance-crypto-heist-register-assets.yml. Set `confirm_registration=yes` only. After dispatch, verify 22 source-video records in `library/library.json` and update this register with the run ID and resulting library SHA/count.
- Existing generation workflow remains hardened but should not be used for this recovery.