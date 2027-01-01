# Asset-First Video Production — xCya2QmemlY? No — X3TnasSHx88 (2027-01-02)

## Status
REGISTERED / PARTIAL — register-first preflight complete. Transcript, script, hero inventory, library audit, prompts and image workflow pending.

## Source
- URL: https://youtube.com/shorts/X3TnasSHx88
- YouTube ID: X3TnasSHx88
- Title/channel/duration: pending transcript metadata.
- Use Hindi transcript only as research input; produce original narration, not verbatim transcript.

## Required sequence
1. Retrieve Hindi transcript using existing ProClipper integration.
2. Prepare source/fact-check notes and original Hindi script.
3. Extract every meaningful hero word/concept across full script.
4. Read central library and semantically reuse only relevant assets with verifiable file URL + SHA-256; prompt-only entries do not count.
5. Generate only missing concepts using existing Cloudflare Workers AI FLUX.1 Schnell workflow, sequential 4-step requests, no retries on provider/auth/quota failures.
6. Preserve provider originals; create local 480x854 derivative only. Verify downloads, dimensions, media type and SHA-256.
7. Publish dedicated per-video GitHub Release and append verified assets to central library.
8. Render only after all required assets and voice are ready.

## Cost/security boundary
- Existing CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN secrets only; never expose values.
- No new credentials, paid upgrades, billing changes or unapproved paid services.
- Never assume free quota or invent Neuron usage.
- Connected GitHub tools cannot dispatch Actions or upload Release binaries; manual dispatch may be required.

## Register-first evidence
- Root REGISTER.md read; SHA: 5b6391af51aa4d28b9436a8cc6f6c6a93c45d85f.
- Central library read; SHA: e1acc891eda907c47e83b809bfc072b02aaa582a; declared count: 68.
- ProClipper account currently reports 25 transcript credits before this job.
- No transcript job or image inference started at registration time.

## Final report contract
IMPLEMENTED / INTEGRATED / REUSED / TEST EVIDENCE / SECURITY & EXECUTION-BOUNDARY / SHA / BLOCKERS.
Status only GREEN / PARTIAL / BLOCKED with proof.
