# YouTube Master Upload Register — GitHub Release → SYA Uploader

**Register-first master procedure | Last reviewed: 2026-12-31**

## 1. Purpose and authoritative path

This is the canonical operating procedure for every agent that uploads a finished video from a GitHub Release to the owner's YouTube channel.

**Only approved route:** GitHub Release asset → existing GitHub Actions workflow `.github/workflows/sya-lean-private-upload.yml` → existing `tools/youtube-uploader/upload.py` → YouTube Data API resumable upload → durable GitHub idempotency ledger.

Do not create or substitute a second uploader, third-party uploader, browser automation, Windsor uploader, or upload-only workflow. Reuse SYA uploader and its existing OAuth secrets.

Repository: `sanskaroot/root-media-cloud`.

## 2. Golden rule: exact source selection

Never infer the intended video from the newest Release, a familiar filename, a prior run, or an old workflow default.

Before dispatch:
1. Read this register and the current SYA workflow.
2. Identify the exact Release tag supplied by the owner or production register.
3. Read the Release metadata and enumerate its assets.
4. Match the exact MP4 asset filename. Confirm it appears exactly once in that Release.
5. Confirm the Release tag and asset name together; the pair is the source identity.
6. Record file size and, where available, SHA-256. If the release contains multiple MP4s, do not guess; use the explicit final/master asset.
7. Do not upload previews, raw footage, source clips, audio-only files, stale renders, or Actions artifacts when the registered final MP4 is in a Release.
8. Never silently fall back to another Release or asset if the exact pair is missing. Stop and report the mismatch.

The SYA workflow downloads by exact Release tag and exact asset filename, verifies the release tag and unique asset name, and checks the downloaded file is non-empty.

## 3. Metadata preparation

Prepare and inspect all metadata before the owner presses Run workflow:
- `title`: 1–100 characters.
- `description`: meaningful, accurate, readable; include useful context and CTA without keyword stuffing.
- `tags`: comma-separated, relevant search phrases; avoid unrelated tags.
- `category`: current workflow defaults to Education category ID `27`; change only when the content genuinely belongs elsewhere.
- `made_for_kids`: set truthfully based on intended audience and YouTube's rules; do not use it as a reach trick.
- `request_id`: unique per intended upload, 8–64 characters, letters/numbers/hyphens only. Never reuse an ID for a different video or a fresh upload.

Use Hindi/English metadata to match the video's language and audience. Confirm spelling, names, claims, hashtags, and title before dispatch.

## 4. Visibility modes

The uploader client validates three YouTube privacy values:
- `private`: only the owner and explicitly permitted accounts can view.
- `unlisted`: anyone with the link can view; it is not normally listed publicly in search/channel browse.
- `public`: publicly discoverable according to YouTube settings.

**Safety:** Private is the safe default. Public upload requires exact confirmation value `APPROVE_PUBLIC_PUBLISH`. Never set public without the owner's explicit instruction for that specific video. Unlisted is not the same as private.

**Current integration caveat (must not be hidden):** the current SYA workflow YAML hardcodes `PRIVACY_STATUS: private` and does not yet expose a `privacy_status` dispatch input or a user-entered public-confirmation field. The Python uploader supports all three modes and enforces public confirmation, but the current workflow UI is effectively private-only. Before offering unlisted/public as selectable Run workflow modes, update the existing SYA workflow to expose a validated choice (`private|unlisted|public`) and a confirmation input; pass those exact inputs into the existing script. Do not claim all three modes are available in the current UI until that change is committed and read back.

## 5. Scheduling rules

The existing uploader supports optional RFC3339/ISO-8601 `publish_at` with an explicit timezone and future time. For scheduled publishing:
1. Upload must be initiated before the planned public time.
2. Set the video privacy to private during upload.
3. Set `publishAt` to a future timestamp with timezone; YouTube Data API scheduling requires private status.
4. Require explicit owner approval for scheduled public publication.
5. Validate the timestamp is future at execution time; never assume local timezone silently.
6. Scheduling is YouTube-side after upload, not a GitHub cron promise. GitHub Actions dispatch timing and runner startup are not exact-time guarantees.
7. Confirm returned video ID and the stored `publish_at` in the ledger; where possible verify the scheduled status in YouTube Studio.

If `publish_at` is blank, no scheduled public release is requested. For a normal private or unlisted upload, leave it blank. The current workflow already has an optional blank `publish_at` input but hardcodes privacy to private.

## 6. Request ID and idempotency — critical

The uploader uses a durable ledger on the repository default branch:
`upload-ledger/youtube/<request_id>.json`.

Before upload, it checks this path:
- If an entry exists, it prints `IDEMPOTENT_SKIP` and returns the previously recorded video ID.
- This is duplicate protection, not evidence that the current MP4 was newly uploaded.
- If a new distinct video or corrected asset is being uploaded, generate a fresh unique request ID.
- Never delete, overwrite, or bypass the ledger to force a duplicate.
- If YouTube upload succeeds but ledger commit fails, the script deliberately errors with a reconcile-before-retry message. Search/verify the YouTube video first; do not blindly rerun and create a duplicate.

**Acceptance:** a genuinely new upload must show `UPLOAD_SUCCESS` with a new video ID and `LEDGER_RECORDED`. `IDEMPOTENT_SKIP` is not a new upload.

## 7. Agent execution procedure (line-by-line)

### A. Register and inspect
1. Read this master register.
2. Read the exact production register and identify the final Release tag + MP4 filename.
3. Read `.github/workflows/sya-lean-private-upload.yml` and `tools/youtube-uploader/upload.py` from the current default branch.
4. Confirm the workflow's current inputs, defaults, privacy mapping, schedule behavior, and secrets references.
5. Confirm the exact Release and asset exist. Do not rely on memory or a previous conversation's claim.

### B. Prepare upload
6. Build the title, description, tags, category, made-for-kids value, visibility, schedule timestamp, and fresh request ID.
7. Confirm that metadata describes the exact selected MP4, not another video.
8. Confirm `dry_run=false` only when the owner has requested an actual upload. Dry-run must never be mistaken for upload success.
9. Confirm the workflow does not contain a stale Release tag, stale asset name, stale request ID, or stale metadata.
10. If changing workflow defaults or inputs, update this register first, then change the existing workflow only. Never modify the OAuth secrets or print their values.

### C. Owner dispatch gate
11. Open the existing Actions page:
    https://github.com/sanskaroot/root-media-cloud/actions/workflows/sya-lean-private-upload.yml
12. Tell the owner exactly which values are prefilled and which need selection.
13. Owner opens **Run workflow**, checks branch and all inputs, then presses **Run workflow**.
14. Agents without an authorized workflow-dispatch capability must not claim they started the run. Ask the owner to press the button. Do not invent a successful run URL.

### D. Verify the run
15. Open the exact new Actions run and inspect the job, not just the green badge.
16. Verify exact Release tag and exact asset filename in the download step.
17. Verify FFprobe QC PASS: valid video + audio streams, positive duration, adequate dimensions, and expected MP4 size.
18. Verify uploader compile-check and dependency install.
19. Verify the uploader reports the intended visibility and schedule behavior.
20. For a new upload, require `UPLOAD_SUCCESS` and capture the returned YouTube video ID/URL.
21. Require `LEDGER_RECORDED` for the same request ID.
22. Verify the recorded privacy status and publish_at. For public/unlisted/private, check YouTube Studio/API when an authorized read method is available; do not infer privacy only from a green Actions run.
23. Report the exact run URL, Release tag, asset, request ID, video ID/URL, visibility, scheduled time, QC and ledger evidence.
24. If any check fails or logs conflict, report PARTIAL/BLOCKED; do not claim success.

## 8. Mistakes observed and permanent corrections

### Mistake 1 — stale Release/asset selected
- **Observed:** SYA run `52925685287` selected Release `wan22-doc-1min-voiced` and asset `wan22-doc-1min-voiced-1080x1920.mp4`, although the intended final revoice was in Release `antigravity-maya2-revoice-final`.
- **Effect:** wrong/old source was processed; it did not upload the new Maya2 revoice.
- **Log evidence:** `IDEMPOTENT_SKIP` returned old video ID `WxABK83a_tA`.
- **Correction:** explicitly set exact Release tag + exact asset filename and use a new unique request ID for the new asset. Never trust stale workflow defaults. Never treat `IDEMPOTENT_SKIP` as a new upload.

### Mistake 2 — claiming upload success from workflow readiness
- A configured workflow, a green run, a prepared Release, or a prefilled form does not prove a YouTube upload.
- Correction: only `UPLOAD_SUCCESS` + new video ID + `LEDGER_RECORDED`, plus privacy/schedule verification, establish completion.

### Mistake 3 — reusing a request ID
- Reusing an existing request ID causes the ledger to skip the upload and return the old video ID.
- Correction: unique request ID per intended upload; retain the old ledger record.

### Mistake 4 — confusing script capability with workflow UI capability
- The Python script accepts private/unlisted/public, but the currently inspected workflow hardcodes private.
- Correction: inspect both workflow and script. Expose mode inputs in the existing workflow before claiming three-mode dispatch support.

### Mistake 5 — scheduling assumptions
- YouTube scheduled publishing uses a future ISO-8601 timestamp with timezone and uploads as private; a GitHub workflow start time is not an exact scheduler.
- Correction: validate timezone/future time and verify YouTube-side scheduled state. Require owner approval.

### Mistake 6 — selecting by “latest”
- A Release can contain previews, intermediate outputs, source footage and final masters.
- Correction: exact Release tag + exact MP4 asset filename, verified against the production register.

## 9. Security and execution boundaries

- OAuth credentials are GitHub Actions secrets only: `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`. Never read, print, copy, rotate, or expose values as part of upload preparation.
- Use the workflow's short-lived `GITHUB_TOKEN` for the ledger; do not add a personal access token.
- Do not create paid services or new credentials.
- Do not change channel settings, delete videos, alter old ledger entries, or publish public without specific owner authorization.
- Keep the workflow manual-dispatch unless the owner separately approves automation.
- Never use `workflow_dispatch` inputs as shell code. Validate all user inputs and quote environment variables.
- Keep the owner as final dispatch authority when the connected agent cannot dispatch.
- Preserve source Releases and production assets after upload unless separate cleanup authorization exists.

## 10. Evidence checklist and report format

Every upload report must contain:
- **STATUS:** GREEN / PARTIAL / BLOCKED, backed by evidence.
- **REGISTER:** master register and production register paths/commits.
- **SOURCE:** exact Release tag, exact asset, size, optional SHA-256.
- **METADATA:** title, category, made_for_kids; avoid dumping excessively long descriptions.
- **MODE:** private / unlisted / public; schedule timestamp + timezone or “not scheduled”.
- **IMPLEMENTED / INTEGRATED / REUSED:** identify whether existing workflow/client were reused or changed.
- **TEST EVIDENCE:** run ID + link, FFprobe QC, uploader result.
- **YOUTUBE:** video ID and URL only if returned by YouTube.
- **LEDGER:** exact request ID and `LEDGER_RECORDED` proof.
- **SECURITY & EXECUTION-BOUNDARY:** secrets untouched; owner dispatch gate respected.
- **SHA:** commit SHA(s) for register/workflow changes.
- **BLOCKERS:** exact unresolved issue; never hide it.

## 11. Current verified baseline — 2026-12-31

- Existing workflow: `.github/workflows/sya-lean-private-upload.yml`.
- Existing client: `tools/youtube-uploader/upload.py`.
- Workflow currently downloads exact Release/asset, FFprobes MP4, compile-checks client, installs pinned dependencies, and calls resumable uploader.
- Script supports `private`, `unlisted`, and `public`; public requires `APPROVE_PUBLIC_PUBLISH`.
- Script supports future timezone-aware `publish_at`; scheduled upload is private with YouTube `publishAt`.
- Workflow currently defaults to Maya2 revoice Release `antigravity-maya2-revoice-final`, asset `antigravity-maya2-revoice-final.mp4`, request ID `MAYA2-REVOICE-20261231-B1`, and dry_run=false.
- Workflow currently hardcodes `PRIVACY_STATUS=private`; three-mode workflow input is a pending enhancement, not yet verified.
- Prior wrong-source run: `52925685287`; it ended with `IDEMPOTENT_SKIP` and old ID `WxABK83a_tA`. It is not evidence of new upload.
- The correct Maya2 revoice Release exists; actual new YouTube upload remains pending owner dispatch and verified success logs.

## 12. Final invariant

**Register first → exact Release/asset verification → metadata and request ID → existing SYA workflow → owner Run workflow → QC → YouTube response → ledger → privacy/schedule verification → report.**

If exact source, fresh request ID, successful upload response, ledger record, or intended visibility cannot be proven, stop and report the blocker. Never guess. Never claim an upload that did not happen.
