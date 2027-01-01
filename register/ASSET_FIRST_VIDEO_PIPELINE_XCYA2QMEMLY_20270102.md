# Asset-First Video Production — YouTube Short xCya2QmemlY (2027-01-02)

## Status
REGISTERED / PARTIAL — register-first preflight complete. Source transcript, original script, hero-word inventory, asset audit, image prompts, generation and download remain pending.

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
