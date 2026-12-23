# Scheduled YouTube Queue v1

This queue extends the manual YouTube Release Uploader. It uses only GitHub Actions and the YouTube Data API; no third-party social scheduler is required.

## Daily timing
- GitHub Actions starts the queue at 19:30 Asia/Kolkata (14:00 UTC).
- Each queue item must contain an explicit future `publish_at`, normally 20:30 Asia/Kolkata in RFC3339 format, for example `2026-12-19T20:30:00+05:30`.
- YouTube receives the upload as **private** with `publishAt`; YouTube handles the public release at the specified time.
- GitHub Actions schedule is best-effort and may start late. If the runner starts after an item's publish time, that expired item is skipped safely; it does not publish immediately. Update or remove expired queue entries.

## Queue file
Edit `config/youtube-queue.json` on `main`. It starts empty, so the scheduled workflow does nothing until a queue item is deliberately added.

Each item requires:
- `release_tag`: exact GitHub Release tag
- `asset_name`: exact MP4 filename
- `request_id`: unique 8–64 character idempotency key
- `title`: 1–100 characters
- `description`
- `publish_at`: future RFC3339 timestamp with timezone
- `approve_public_publish`: must be boolean `true` to explicitly authorize scheduled public release

Optional:
- `tags`: array of strings
- `category_id`: defaults to `27` (Education)
- `made_for_kids`: defaults to `false`

Example item (do not copy without replacing the release tag, filename, metadata and future date):
```json
{
  "release_tag": "exact-release-tag",
  "asset_name": "exact-video.mp4",
  "request_id": "unique-video-20261219",
  "title": "Video title",
  "description": "Video description",
  "tags": ["Sanskaroot", "Education"],
  "category_id": "27",
  "made_for_kids": false,
  "publish_at": "2026-12-19T20:30:00+05:30",
  "approve_public_publish": true
}
```

## Enablement and safety
1. Configure GitHub Actions secrets `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, and `YOUTUBE_REFRESH_TOKEN` using the repository Settings UI. Never send secret values in chat or commit them.
2. First run the workflow manually with `dry_run=true`. This validates the queue and exact release assets without calling YouTube.
3. Scheduled runs remain dry-run-only until repository Actions variable `YOUTUBE_SCHEDULED_UPLOADS_ENABLED` is explicitly set to `true`.
4. Only after secrets are configured and a successful dry-run is reviewed, deliberately enable that variable. Scheduled uploads then require the explicit per-item approval flag and publish as private-until-`publish_at`.
5. Reuse the same request ID to avoid duplicates; the uploader's default-branch ledger is reused.

The manual uploader remains available and defaults to dry-run/private. No OAuth secrets are created by this code. No videos are added to the queue automatically. YouTube API quota and OAuth requirements remain. No exact-time guarantee is made by GitHub Actions.
