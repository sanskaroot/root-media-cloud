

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


### Verification addendum — YouTube IDs + artifact reconciliation — 2026-12-17

**Public YouTube match verified**
- Sleep with Phone: `Sleeping With Your Phone? 5 Hidden Dangers You Should Know!` — video ID `z8M2F9D2Qns`, published 2026-12-14, 1:59. This matches the Sleep-with-phone release topic.
- UPI SMS: `UPI SMS Alert का सच | फर्जी Payment Message से सावधान रहें!` — video ID `FB_VaMRc8AQ`, published 2026-12-17, 1:32. This matches the UPI / Upisms release topic.
- These public search results verify the matching public video titles and IDs; they do not prove the precise binary checksum of each uploaded file.

**Actions artifact inventory**
- Repository reports 250 artifacts across 3 pages.
- 12 UPI-named artifacts matched in the inventory, total **306,354,751 bytes (292.16 MiB)**:
  - `17077709379` `upi-sms-cinematic-final` — 34,534,923 bytes
  - `16843410024` `upi-sms-alert-full-render-49460968554` — 21,994 bytes
  - `16842542667` `upi-sms-alert-full-render-49461582696` — 83,821,239 bytes
  - `16840397905` `upi-sms-alert-8s-preview-49455928769` — 6,683,362 bytes
  - `16840168213` `upi-sms-alert-full-render-49456042249` — 79,818,757 bytes
  - `16840098338` `upi-sms-alert-8s-preview-49455995730` — 8,239,158 bytes
  - `16839449844` `upi-sms-alert-full-render-49456046718` — 79,849,937 bytes
  - `16833263260` `upi-sms-alert-8s-preview-49441258207` — 6,684,048 bytes
  - `16804227314` `upi-sms-alert-8s-preview-49378230707` — 6,684,589 bytes
  - `16802224022` `upi-sms-alert-8s-preview-49378106684` — 5,569 bytes
  - `16801373725` `upi-sms-alert-8s-preview-49377427218` — 5,567 bytes
  - `16801333863` `upi-sms-alert-8s-preview-49377449412` — 5,608 bytes
- No artifact name matching Sleep / phone / pillow appeared in the current 250-item inventory.
- Keep the 12 UPI artifact IDs as deletion candidates only; inspect each workflow run and preserve any reusable/source artifact before deletion.
- The connected GitHub toolset has no Actions-artifact or release-asset DELETE action. The available `delete_file` action only deletes repository files, which is not the requested storage cleanup. Therefore **zero assets/artifacts deleted; 0 bytes reclaimed**.
- Release binaries remain: Sleep final MP4 38,687,122 bytes; UPI final MP4 34,560,303 bytes. Preserve the Sleep reference MP4 and both audio assets until their source/reuse status is proven.

**Updated status:** YouTube title/ID matching VERIFIED. Candidate artifact inventory VERIFIED. Deletion execution BLOCKED by missing authorized deletion capability. Uploader remains unimplemented.
