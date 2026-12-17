# YouTube Release Uploader v1

Manual-first YouTube upload workflow for an exact MP4 attached to a GitHub Release.

## Workflow inputs

The workflow defaults to dry_run=true. A dry run verifies the exact release asset, MP4 signature, request ID, title, visibility and schedule metadata without reading OAuth secrets or calling YouTube. Set dry_run=false only for a real upload.
Open Actions → YouTube Release Uploader → Run workflow on the branch containing this workflow. Supply the exact release tag and exact MP4 asset name, a unique request ID (8–64 letters/digits/hyphens), title, description, comma-separated tags, category ID, and made-for-kids flag. Visibility defaults to Private. Reuse the same request ID to prevent a duplicate upload.

An optional future publish_at timestamp uses RFC3339/ISO-8601 with timezone. YouTube keeps the video private until that time and then publishes it. Both public upload and scheduled publication require the exact confirmation value APPROVE_PUBLIC_PUBLISH.

## Required GitHub Actions secrets
Configure these in Settings → Secrets and variables → Actions:
- YOUTUBE_CLIENT_ID
- YOUTUBE_CLIENT_SECRET
- YOUTUBE_REFRESH_TOKEN

The OAuth client must be authorized for YouTube upload with the youtube.upload scope. Never put secret values in repository files, workflow inputs, issues, logs, or chat. The workflow does not create or change secrets.

The built-in GITHUB_TOKEN uses repository Contents write permission to store a non-secret idempotency record at upload-ledger/youtube/{request_id}.json. This prevents a repeated dispatch from creating another video after a successful recorded upload.

## Safety and limitations
- No cron trigger; workflow dispatch is manual.
- Private is the default.
- Public and scheduled-public publication require a per-run confirmation.
- Exact release tag and asset are checked before download; MP4 signature and title length are validated.
- Upload uses YouTube resumable upload with bounded retry support.
- YouTube API quota and OAuth authorization apply.
- GitHub Actions scheduling is best-effort and not exact-time guaranteed; v1 does not schedule workflow starts.
- If YouTube upload succeeds but the GitHub ledger commit fails, the run fails loudly. Reconcile the YouTube video before retrying with a different request ID.

## Status
Code implementation only. No OAuth secrets configured, no live upload, and no public publication performed.
