

## YouTube-published media retention cleanup + free GitHub uploader — 2026-12-17

**User authorization:** Clean storage attributable only to the two videos the user confirms are already uploaded to YouTube:
1. Sleep with Phone (phone under pillow while sleeping).
2. UPI Limit / UPI SMS.

**Register-first scope lock**
- Repository: `sanskaroot/root-media-cloud`; default branch `main`.
- Before deleting anything, match each YouTube-published video to its exact GitHub Release asset(s) and Actions workflow run/artifact(s).
- Preserve Shaurya, Khansir, all unrelated productions, source code, source manifests, reusable assets, and any asset whose relationship to the two published videos is not proven.
- Do not delete Git history or source files as part of release/artifact cleanup.
- Remove only redundant published-video release binaries and directly attributable render artifacts after the exact YouTube upload is verified.
- Report recovered storage from actual asset/artifact byte sizes. Release asset deletion does not erase Git history.

**Current read-only evidence — 2026-12-17**
- Release `Sleep-with-phone` (release ID `480476743`) contains:
  - `sleep-with-phone-final.mp4` (38,687,122 bytes; asset ID `875634749`)
  - `sleepwithphone.m4a` (2,861,745 bytes; asset ID `874994435`)
  - source/reference MP4 `vidssave.com.Sleeping.With.Your.Phone.Under.Your.Pillow_.Here.s.What.Happens._.Science.Facts.720P.mp4` (11,254,208 bytes; asset ID `874863325`)
- Release `Suraj-asset` / `Upisms` (release ID `471747021`) contains:
  - `UPI-SMS-Cinematic-Final.mp4` (34,560,303 bytes; asset ID `896168514`)
  - `upisms.m4a` (2,202,258 bytes; asset ID `886427305`)
- Releases `Shaurya` and `Khansir` are explicitly excluded.
- Repository currently reports 250 Actions artifacts. First page includes multiple UPI render artifacts; all pages and associated run evidence must be reconciled before removal.
- Exact YouTube video IDs / publication records have not yet been independently verified through the available connected YouTube read tool; the available Helena calendar tool returned a plan-required response and did not execute.
- Current GitHub connector exposes read-only GET for releases and Actions artifacts, plus repository file writes. It does not expose release-asset deletion, release deletion, Actions artifact deletion, or workflow dispatch. No deletion has been performed.

**Implementation plan — Option 1: free-first GitHub Actions YouTube uploader**
- Use a manual/scheduled GitHub Actions workflow to fetch a selected Release MP4 and upload it to YouTube using YouTube Data API OAuth credentials stored only as GitHub Actions secrets.
- No credentials in Git, logs, chat, artifacts, or public repository files.
- Include metadata, visibility, scheduled publish time, resumable upload, retry/backoff, idempotency marker, and post-upload URL/ID recording.
- Keep the workflow manual-first until OAuth and quota behavior are verified. Scheduled cron is best-effort, not an exact-time guarantee.
- No paid service, deployment, new billing, or automatic public publishing without explicit authorization.

**Acceptance gates**
1. Registration committed before implementation.
2. Verify both YouTube video IDs and map them to exact release assets and workflow runs.
3. Prepare and review a dry-run cleanup manifest listing every proposed deletion and exact bytes.
4. Execute only through an authorized GitHub deletion capability; if unavailable, stop and report the precise blocker rather than claiming deletion.
5. Implement uploader on a feature branch; run syntax/schema/security tests without exposing secrets.
6. Verify workflow, OAuth secret names only (never values), and a non-public/private test upload if separately authorized.
7. Record commit SHA, test evidence, actual cleanup result, and actual storage recovered.

**Status:** REGISTERED. No release asset or Actions artifact has been deleted. Uploader implementation has not started. Exact YouTube publication IDs and authorized deletion execution remain blockers.
