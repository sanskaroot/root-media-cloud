# Meta Muse v7.4 — GitHub Release to YouTube scheduled upload

Date: 2026-12-30
Status: REGISTERED → IMPLEMENTATION IN PROGRESS

## Scope
- Repository: `sanskaroot/root-media-cloud`, branch: `main`.
- Source Release tag: `meta-muse-v7-4`.
- Exact asset: `meta-muse-v7-4.mp4`.
- Destination: connected YouTube channel through the existing GitHub Actions OAuth uploader.
- Requested publication: 2026-12-31 05:00 IST (`2026-12-30T23:30:00Z`).
- User will manually run the workflow from GitHub Actions.

## Reuse
- Reuse `.github/workflows/sya-lean-private-upload.yml`.
- Reuse `tools/youtube-uploader/upload.py`, existing resumable upload, OAuth secrets, FFprobe QC, and idempotency ledger.
- Do not use Windsor.ai; its daily upload quota was exhausted.
- Do not add credentials or paid services.

## Required implementation
1. Add a `publish_at` manual workflow input and pass it to the existing uploader.
2. Pass the explicit scheduled-publication authorization already requested by the user; uploader will keep the video private until YouTube's scheduled publish time.
3. Prefill exact Release tag, asset name, title, description, tags, category 27, kids=false, dry_run=false, and unique request ID.
4. Keep duplicate protection and QC intact.

## Security / execution boundary
- OAuth values remain GitHub Actions secrets: `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`.
- Never print or expose secret values.
- Workflow execution requires the user's manual Run workflow action.
- No public posting before the requested scheduled time.

## Verification
- Inspect changed workflow and uploader contract.
- Verify the exact release asset exists.
- Verify scheduled time is passed as timezone-aware ISO-8601 and the uploader sets YouTube privacy to private with publishAt.
- Record commit SHA and provide the manual Run workflow link.
- Actual upload/schedule success is only claimed after the user-run workflow reports success.


## Implementation result — 2026-12-30

- Updated `.github/workflows/sya-lean-private-upload.yml` on `main`.
- Commit: `039d4ae6f62e447c0fae4eb34dc68b317b086378`.
- Added prefilled manual dispatch inputs for exact Release tag and MP4, request ID, title, description, tags, category 28, made_for_kids=false, and publish time.
- Set scheduled publication to `2026-12-30T23:30:00Z` (= 2026-12-31 05:00 IST).
- Preserved FFprobe QC, exact Release asset matching, existing OAuth secrets, resumable uploader, and idempotency ledger.
- Existing uploader contract verified from source: timezone-aware `PUBLISH_AT` is converted to YouTube `publishAt`; scheduled video privacy is forced to `private`; explicit public-scheduling confirmation is required and passed only because the user expressly requested the 05:00 public schedule.
- `dry_run` defaults false for the user's requested real upload.
- No secrets read or changed. No workflow dispatched. User must click Run workflow.
- Status: IMPLEMENTED / READY FOR MANUAL RUN. Actual YouTube upload and schedule remain pending until workflow run completes successfully.
