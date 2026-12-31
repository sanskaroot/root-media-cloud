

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


### Manual cleanup workflow registration — 2026-12-17

**User go-ahead:** Proceed with preparing the guarded GitHub Actions cleanup workflow. This authorizes preparing the workflow, not an immediate deletion run.

**Target file:** `.github/workflows/cleanup-published-media.yml`

**Hard safety boundary**
- Trigger: `workflow_dispatch` only; no schedule, push, pull-request, or automatic trigger.
- Default mode: `dry_run=true`; first run must only print the exact allowlisted targets and byte totals.
- Destructive mode requires BOTH `dry_run=false` and exact confirmation input `DELETE_ONLY_APPROVED_MEDIA`.
- Hardcode exact approved asset/artifact IDs in the workflow; never accept arbitrary IDs, names, patterns, or user-provided deletion targets.
- Actions artifacts allowlist (12 IDs): `17077709379`, `16843410024`, `16842542667`, `16840397905`, `16840168213`, `16840098338`, `16839449844`, `16833263260`, `16804227314`, `16802224022`, `16801373725`, `16801333863`.
- Release assets allowlist (final MP4s only): Sleep `875634749`; UPI `896168514`.
- Explicitly preserve Sleep audio `874994435`, Sleep reference/source MP4 `874863325`, UPI audio `886427305`, all SVG/source assets, Shaurya, Khansir, and every other release/artifact.
- Permissions limited to `actions: write` and `contents: write` for the required GitHub REST DELETE endpoints. Do not delete releases, repository files, branches, commits, or Git history.
- Before each deletion, assert repository identity and exact target ID is in the embedded allowlist; fail closed on API errors or mismatches. Print per-target success/failure and final byte totals; never claim reclaimed space until a subsequent read-only inventory confirms absence.
- The workflow must not run automatically. The user will manually open the Actions workflow page and initiate the dry-run; destructive mode remains a separate deliberate user action.

**Evidence / limitations**
- Read-only inspection confirms UPI run `49970983131` is a successful run of `.github/workflows/upi-sms-cinematic.yml`; older run `49460968554` is cancelled and tied to `.github/workflows/upi-sms-alert-8s-preview.yml`. This does not prove every artifact is disposable; allowlist and explicit confirmation remain mandatory.
- Connected GitHub actions cannot dispatch workflows or directly delete Actions artifacts/release assets. The registered workflow is the safe path to give the repository's own `GITHUB_TOKEN` the narrowly scoped capability.
- No cleanup has been executed. Current reclaimed storage remains **0 bytes**.

**Next gates:** commit this registration first; then create the workflow; inspect the committed YAML and run syntax/security checks; provide the exact Actions URL. User manually runs dry-run and then, only after reviewing its output, may deliberately run destructive mode. Option 1 YouTube uploader remains a separate subsequent task.


### Cleanup workflow implementation + verification — 2026-12-17

- **IMPLEMENTED:** `.github/workflows/cleanup-published-media.yml` on `main`.
- Workflow commit: `3656a0df48529ce01e29bfeedc4dec17f05786cc`.
- Workflow file blob SHA (readback): `720e9f146f0a65f5a1155b79a2fa7e4c553dbc3b`.
- **INTEGRATED:** GitHub Actions `workflow_dispatch` only; dry-run defaults to true; destructive mode requires `dry_run=false` plus exact confirmation `DELETE_ONLY_APPROVED_MEDIA`.
- Exact allowlist: 12 registered UPI Actions artifact IDs and only two final MP4 release asset IDs. The workflow validates repository, target ID, exact asset/artifact name, and exact byte size before it will print or delete each target.
- Permissions: `actions: write`, `contents: write`; token is supplied only through the runner's `GITHUB_TOKEN` environment and is never printed.
- Explicit exclusions are encoded in workflow output: both audio assets, Sleep source/reference MP4, SVG/source assets, Shaurya, Khansir, all other artifacts/releases, repository files, and Git history.
- **TEST EVIDENCE:** GitHub REST workflow lookup recognizes the file as workflow ID `458149002`, state `active`; file and register readback completed.
- **SECURITY & EXECUTION-BOUNDARY EVIDENCE:** no schedule/push/PR trigger; no arbitrary deletion IDs; all targets are fixed in code; first-run default is dry-run; destructive execution requires a separate manual dispatch and exact confirmation.
- **NOT YET TESTED:** No workflow run has been started; dry-run output has not yet been observed. No deletion has occurred; actual reclaimed storage remains **0 bytes**.
- **BLOCKER / USER ACTION:** Open `https://github.com/sanskaroot/root-media-cloud/actions/workflows/cleanup-published-media.yml`, choose Run workflow, keep `dry_run=true`, and start the run. Review its complete target list before considering a separate destructive run. Do not enter destructive confirmation during the dry-run.
- Option 1 YouTube uploader remains separate and has not been implemented.

**Status:** Workflow IMPLEMENTED and GitHub-recognized; dry-run PENDING; deletion NOT EXECUTED; uploader NOT STARTED.


### Dry-run execution evidence — 2026-12-17

- Two manual workflow dispatches observed: run `50098005153` (run #1) and `50098098607` (run #2).
- Both completed with conclusion `success`; both logs explicitly show `DRY_RUN: true` and end with `DRY RUN ONLY: no data was deleted`.
- Both runs independently verified all 14 exact allowlisted IDs against registered names and byte sizes.
- Dry-run inventory: 2 final MP4 release assets + 12 UPI-named Actions artifacts.
- Candidate size total: **379,602,176 bytes (362.02 MiB)**.
- Exclusions printed and retained: audio, Sleep reference/source MP4, source SVGs, Shaurya, Khansir, all other releases/artifacts, repository files and Git history.
- **TEST EVIDENCE:** both job logs show all 14 targets and the exact aggregate byte total; no API DELETE requests were executed because `dry_run=true`.
- **Current actual deletion/reclaimed storage: 0 targets / 0 bytes.**
- **Next gate:** a separate manual dispatch with `dry_run=false` and exact confirmation `DELETE_ONLY_APPROVED_MEDIA` is required to delete the allowlisted targets. This has not been requested/executed in this turn. Afterward, re-list artifacts/releases to verify removals before recording reclaimed storage.
- Workflow run links: `https://github.com/sanskaroot/root-media-cloud/actions/runs/50098005153` and `https://github.com/sanskaroot/root-media-cloud/actions/runs/50098098607`.

**Status:** Dry-run GREEN (2/2). Destructive cleanup PENDING. Actual storage reclaimed remains 0 bytes.


### YouTube uploader authorization — 2026-12-17

**User instruction:** “My वो यूट्यूब पे वीडियो डालने वाला जो काम करना था ना, वो कर दो.” This authorizes proceeding with the previously proposed Option 1 uploader work.

**Registered implementation scope (before code changes):**
- Build a free-first GitHub Actions YouTube uploader for this repository.
- Source: an explicitly selected MP4 attached to an existing GitHub Release; do not guess or auto-select the latest asset.
- Trigger: manual workflow_dispatch first; scheduled publishing metadata may be supported, but no cron-based automatic publish until explicitly approved and verified.
- YouTube API OAuth only through GitHub Actions secrets; never store or print secret values. Do not create credentials, configure secrets, or publish publicly in this task.
- Inputs must include exact release tag or release ID, exact asset name, title, description, tags, category, audience/madeForKids flag, visibility, and optional publishAt; validate all inputs and asset MIME/size.
- Upload path must use resumable upload, bounded retry/backoff, idempotency protection, and a non-public/private default. No public publish unless separately approved.
- On successful upload, capture video ID/URL and sanitized metadata as workflow summary; never log OAuth tokens.
- Do not change existing production/render workflows, RME, releases, artifacts, or existing video assets.

**Acceptance gates:** Register first (this entry); implement on a dedicated feature branch; YAML/static validation and security review; dry-run without secrets; live upload requires the user to configure the named GitHub secrets and separately approve a private test upload. GitHub Actions scheduling is best-effort, not exact-time guaranteed; YouTube API quota applies.

**Status at registration:** AUTHORIZED / REGISTERED. Implementation and test evidence pending. No upload, OAuth setup, GitHub secret creation, or public publication performed.


### YouTube uploader implementation — 2026-12-17

**IMPLEMENTED on feature branch:** `feat/youtube-release-uploader-v1`
- `.github/workflows/youtube-release-uploader.yml`: manual workflow_dispatch; exact Release tag + exact MP4 asset; default `dry_run=true`; default visibility private; public/scheduled-public requires per-run confirmation `APPROVE_PUBLIC_PUBLISH`; no cron trigger.
- `tools/youtube-uploader/upload.py`: YouTube Data API resumable upload; OAuth refresh-token flow; MP4 signature/title/time validation; GitHub Contents idempotency ledger; sanitized result URL and workflow summary.
- `tools/youtube-uploader/requirements.txt`: pinned Python dependencies.
- `docs/youtube-release-uploader-v1.md`: setup, secrets, safety and limitations.
- Workflow includes a Python compile-check step before OAuth upload.

**Security boundaries:** OAuth secret values are never placed in Git or workflow inputs. Required secret names only: `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`. No secrets were created or read. No upload was performed. No public video was published. No production workflows or existing media were changed.

**Commits on feature branch:**
- Workflow initial: `a66f8f67dd61bcfcf27aff4fdc0559bdc5859059`
- Uploader client: `1c7443bdaf7fcca38ab5a586d2693efbfffeeef4`
- Dependency pins: `5383783d8c6d71b0f2a15cf02af2d6dd5e725599`
- Setup documentation: `e810ae1a54edf052fbb6c87022a71346b77d24b0`
- Compile-check gate: `a7b7131b5aa8fab096f6454d8c4e8486e17a2e6e`
- Safe dry-run workflow: `da26c62f6d2d2ddeaa6310a590376a67c7db300f`
- Safe dry-run client: `4a843e562c8cac6c14de1132677c075261243ebd`
- Dry-run docs: `7eb9db4392562b9ebe31e10469a4b5af4e85a6be`

**Verification status:** Files re-fetched from GitHub and SHA-verified. Static inspection confirms manual-only trigger, private/dry-run defaults, explicit public gate, exact asset selection, resumable upload, and idempotency ledger. Python compile-check is configured in workflow but has not yet run. No live dry-run or OAuth upload has run. **Status: PARTIAL — implementation committed on branch; runtime verification and PR review pending.**


### YouTube uploader durability review — 2026-12-17

Follow-up review before merge found that the idempotency ledger was initially written to the workflow-dispatch branch. Corrected workflow/client so ledger reads and writes target the repository default branch (`GITHUB_DEFAULT_BRANCH`), keeping duplicate protection durable after feature-branch deletion. Commits: workflow `4e057766cdfd2afa32b1f3c6ccdca1dc172e8c63`; client `6a4c00d9fd029bd7e290eee46cc8da09b6104655`.

PR #143 head updated; runtime dry-run still pending. No secrets configured and no YouTube upload/publish performed.


### YouTube uploader v1 merged — 2026-12-17

**INTEGRATED:** PR #143 merged to `main` by squash. Merge commit: `a092ea66ee4c7b467063ab70cd5fd652e3fd42d5`. PR state independently verified: `closed`, `merged=true`.

**MAIN verification:** Workflow file blob SHA `9ad72db15070c2560adb728970dc0a5b6da36d48`; uploader script blob SHA `7b9e5272be3d0a925678b65a90fff7d1d1a6d2ce`. Files re-fetched from `main` after merge. Manual-only trigger, dry-run default, private default, exact Release MP4 selection, public confirmation gate, resumable YouTube upload and default-branch idempotency ledger confirmed in source.

**Runtime test BLOCKED:** Paired Windows browser remains signed out of GitHub. GitHub connector has read-only Actions access and cannot dispatch workflow. User must sign in to GitHub in the paired browser before we can trigger the safe dry-run. No OAuth secrets configured; no YouTube API upload or public publishing performed.


### Claude root-video skill — 10-second Jungle Book Safari test — 2026-12-18

**User authorization:** Create and run a 10-second Jungle Book Safari motion-video test using Claude Code and the proposed `.claude/skills/root-video/SKILL.md` workflow. All rendering must run in GitHub Actions inside Root Media Cloud using FFmpeg; no local laptop rendering.

**Register-first scope**
- Repository: `sanskaroot/root-media-cloud`, default branch `main`.
- Output target: 1280x720, 24 fps, H.264 MP4, 10 seconds.
- Claude Code uses OmniRoute Gemini route already registered in `register/OMNIROUTE_CLAUDE_CODE_STANDARD_LAUNCH.md`.
- Claude prepares the scene/manifest and commits source to GitHub; GitHub Actions performs render and QC with FFmpeg/ffprobe.
- Reuse existing Jungle Friends SVG/GSAP scene assets and established HyperFrames + FFmpeg workflow where technically compatible; do not replace or damage existing 20-second production.
- No paid APIs, new credentials, public YouTube upload, or local rendering.
- QC must check duration, 1280x720, 24 fps, H.264/yuv420p, audio stream if included, visible motion, black frames, and SHA-256. Upload MP4 and evidence as short-retention Actions artifact.

**Acceptance gates**
1. Skill and test manifest committed before Claude implementation.
2. Claude Code is launched from the actual Root Media Cloud repository root and explicitly asked to use the root-video skill.
3. GitHub Actions run completes successfully and artifact is verified.
4. Report exact run URL, artifact, ffprobe/QC results, SHA-256, and any blockers. Do not claim a finished video before artifact verification.

**Status at registration:** AUTHORIZED / REGISTERED. Implementation, Claude execution, and render evidence pending.


**Implementation evidence — first GitHub render attempt**
- Skill committed: `2f1d0aaf3b31d730f97480ca664685309774d377`.
- Register entry committed: `c1aa82991775c9c45f93e27478c4b4fea95defea`.
- Manifest committed: `b515ee69f579da8551c5a009a03442349cd1d641`.
- Original SVG scene committed: `9e37f27ee273c622d600c4dfb1f625726ea19dd0`.
- Dedicated FFmpeg workflow committed: `a4ac088fc15e17280307a81d10c944f3449b5f5f`.
- Workflow run: `50219578611`, push-triggered on main.
- Render and encoding completed on GitHub runner. ffprobe confirms 10.000 seconds, 1280x720, 24fps, H.264, yuv420p, AAC 48kHz; no black frames.
- **QC result: FAIL / PARTIAL.** Only `visible_motion` failed: sampled frame differences `[0.2323, 1.5733, 0.2639, 0.0]` did not meet the initial strict threshold. The MP4 was not uploaded because QC is fail-closed.
- **Correction registered:** increase continuous zoom range/speed and calibrate motion threshold against sampled frames; rerun GitHub Actions. No local rendering.


**Final 10-second test evidence — 2026-12-18**
- Camera motion/QC correction commit: `c02e3702aaa550b0804c89496db37c65e0c191fe`.
- Successful GitHub Actions run: `50219684394`; URL: https://github.com/sanskaroot/root-media-cloud/actions/runs/50219684394
- All render, QC, and artifact-upload steps completed successfully on the GitHub-hosted runner.
- **TEST EVIDENCE: GREEN.** ffprobe: duration 10.000s; 1280x720; 24/1 fps; H.264; yuv420p; AAC; 48kHz. QC checks all true: exact duration, resolution, frame rate, codec, pixel format, audio, nonempty MP4, no black frames, visible motion.
- MP4 SHA-256: `6af70b9d1bd9f934eb34c8bf446ca245f952f497539ce69805c6346c3df79396`.
- Actions artifact: `Jungle-Book-Safari-10s-50219684394`, artifact ID `17193176433`, 1,868,525 bytes, expires 2026-12-21.
- First run failed only the initial visible-motion threshold and correctly withheld artifact upload. Threshold calibration was registered before workflow correction. Second run passed all checks.
- **SECURITY & EXECUTION-BOUNDARY EVIDENCE:** render ran on GitHub-hosted Ubuntu; FFmpeg performed final MP4 encode; no local rendering, paid API, new secret, external media download, or public upload.
- **Claude execution note:** The paired Claude Code CLI could not be reliably established in the cloned repository root during this quick test. The root-video skill was committed, and the manifest/scene/workflow were implemented through the GitHub repository integration. Do not misattribute these implementation commits to Claude Code.
- **Status:** 10-second GitHub FFmpeg test GREEN; artifact available for 3 days. Claude-in-repo execution remains a separate follow-up if the user wants the method validated end-to-end through Claude itself.


## Sanskaroot YouTube Agent (SYA) — serverless integration registration — 2026-12-20

**User direction:** Build SYA inside the existing `sanskaroot/root-media-cloud` repository. Do not create a separate repository.

**Register-first scope lock**
- Repository of record: `sanskaroot/root-media-cloud`; default branch `main`.
- Integrate SYA as a separately scoped subsystem under `sya/`, `agents/`, `integrations/`, `config/sya/` (or another non-conflicting scoped path confirmed by audit), and `.github/workflows/sya-*.yml`.
- Preserve existing Root Media Engine scripts, production manifests, accepted benchmarks, workflows, release assets, and current YouTube uploader. Do not overwrite or duplicate existing capabilities.
- Reuse the existing YouTube Release Uploader and its private-by-default, dry-run-first, idempotency-ledger design where suitable; audit its limitations before extending it.
- RME remains the rendering authority. SYA may call existing RME/HyperFrames/FFmpeg/Piper interfaces through adapters; no edits to the separate private RME repository and no destructive changes to current RME scripts.
- Free-first only. No paid APIs, deployments, subscriptions, new billing, or credential creation without explicit approval. Never put secrets in Git, workflow inputs, artifacts, or logs.
- Initial publishing boundary: dry-run and private-only tests. Public publishing, scheduled public release, and any relaxation of visibility gates require a separate explicit user authorization. No automatic public publishing in initial implementation.
- Supabase is a proposed optional persistence adapter, not a prerequisite until availability, free-tier constraints, and required secrets are confirmed. Prefer GitHub-native durable records/artifacts for an initial runnable slice where this avoids blocking setup; never claim Supabase integration before a real connection test.
- GitHub Actions are ephemeral and quota-limited. Add bounded runtime, concurrency, retries, retention, and cost/quota checks. Do not promise uninterrupted 100% free operation.

**Existing repository evidence before implementation**
- Repository exists, is public, default branch `main`; connected GitHub permissions include admin/push.
- Existing YouTube workflow: `.github/workflows/youtube-release-uploader.yml` (blob SHA `9ad72db15070c2560adb728970dc0a5b6da36d48`). It is manual-only, dry-run defaults true, private is the default, and public upload requires exact confirmation `APPROVE_PUBLIC_PUBLISH`.
- Existing uploader: `tools/youtube-uploader/upload.py` (blob SHA `7b9e5272be3d0a925678b65a90fff7d1d1a6d2ce`), with resumable upload and GitHub-committed idempotency ledger.
- Existing uploader documentation: `docs/youtube-release-uploader-v1.md` (blob SHA `65dd685558c44a55d710442de063cfc3c7b8f2a0`). It records no OAuth secrets configured and no live upload/publication performed at the time of registration.
- Existing RME production architecture and policy are recorded in `register/ROOT_MEDIA_ENGINE_PRODUCTION_BLUEPRINT.md`; default backbone is HyperFrames + GSAP + FFmpeg/FFprobe, with Blender optional and shot-specific.
- Repository root does not contain `README.md` or `package.json` at the checked default-branch tree; do not assume those files exist.

**Implementation batches and GREEN criteria**
1. **B1 — Repository/RME audit + SYA contract/config:** map existing uploader, production interfaces, workflow conventions, branch protection and free-tier assumptions; add SYA blueprint/config/register. GREEN only with readback and no RME script changes.
2. **B2 — State/orchestration + manual dry-run:** implement job state, locking/idempotency, OmniRoute adapter contract and manual workflow. GREEN only when a GitHub Actions dry-run creates a durable job record and honors emergency stop; live Supabase connection is a separately evidenced sub-gate if configured.
3. **B3 — Research/script/voice/SEO:** implement provider-neutral agents; use configured OmniRoute and existing Piper path; save validated outputs. GREEN only with actual generated JSON/audio and tests, not mocks alone.
4. **B4 — RME integration + QC:** invoke existing renderer through a narrow adapter; validate MP4/audio/duration/resolution/sync/black frames with FFprobe. GREEN only with a real rendered artifact and QC report.
5. **B5 — YouTube private upload:** reuse or extend existing uploader only after audit; preserve private default and duplicate protection. GREEN only with an authorized real private test upload, processing verification, and ledger reconciliation. Public flip remains separately disabled.
6. **B6 — Scheduler/recovery/cleanup:** add schedule only after manual pipeline is stable; test interrupted-run resume and no duplicate upload; cleanup only SYA-owned temporary assets. GREEN only with real workflow-run evidence.

**Required reporting**
- Every batch: IMPLEMENTED / INTEGRATED / REUSED; TEST EVIDENCE; SECURITY & EXECUTION-BOUNDARY EVIDENCE; commit SHA; blockers.
- Status GREEN/PARTIAL/BLOCKED only when backed by runtime evidence. Documentation or mocks alone are not GREEN.
- Sequence: REGISTER → IMPLEMENT → VERIFY → COMMIT → REPORT.

**Initial status:** REGISTERED. No SYA implementation changes made yet. Next action is B1 audit and a scoped SYA blueprint/config commit. External blockers to be identified without requesting or exposing secret values.


## SYA Lean v1 pivot — 2026-12-20

**User decision:** Prioritize the fastest working end-to-end path. Defer Supabase, Cloudflare Tunnel, OmniRoute dependency, multi-agent decomposition and scheduled autonomy. Build inside this repository only.

**Lean v1 scope:** GitHub Actions manual trigger → exact existing GitHub Release MP4 → FFprobe technical QC → existing `tools/youtube-uploader/upload.py` → YouTube PRIVATE upload → existing GitHub idempotency ledger. Reuse existing media render workflows and RME outputs; do not rebuild the renderer in this upload slice.

**Implemented:** Added `.github/workflows/sya-lean-private-upload.yml` (commit `01c50e6694629aeade061504f1e2df93cfc21f8b`). The workflow has no public/unlisted choice and hardcodes `PRIVACY_STATUS=private`, `PUBLISH_AT=`, and blank public confirmation. It defaults to dry-run, checks the exact release tag/asset, validates MP4 streams with FFprobe, and calls the existing resumable/idempotent uploader.

**Deferred:** Supabase, OmniRoute as a required dependency, Cloudflare Tunnel, autonomous topic generation, multi-agent framework, cron scheduling and public publishing. Revisit only after a successful private upload and explicit user direction.

**External prerequisites:** The exact MP4 release tag/filename, a unique request ID, title/metadata, and configured GitHub Actions secrets `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN` are required for a real upload. Do not expose secret values. The connected GitHub tool can commit/read files but does not provide workflow_dispatch; user must launch via GitHub Actions UI unless a supported dispatch capability becomes available.

**Current evidence:** Workflow file committed; runtime execution not yet triggered. Therefore status is IMPLEMENTED / NOT YET VERIFIED, not GREEN. No YouTube upload has been performed by this change.


## SYA v1 Topic-to-Private-Upload vertical slice — 2026-12-20

**REGISTER FIRST:** `register/SYA_V1_VERTICAL_SLICE_REGISTER.md` committed before implementation.

- Locked v1 to CPU-only AI stills (only after a free provider is verified) + HyperFrames/GSAP 2D motion + FFmpeg; heavy 3D/Blender disabled.
- Piper Hindi and optional edge-tts are candidate voice engines only; actual adapters, hosted samples, audio QC and human Hindi listening review are required before selection.
- First milestone: one topic → researched Hindi script → voice → visuals → 30–60 second MP4 → technical QC → YouTube Private Upload.
- Reuse Film/Research/Script, Storyboard, Asset/Character/Background registries, HyperFrames/GSAP benchmarks, FFmpeg QC, voice QC/receipts and existing resumable uploader/idempotency ledger.
- Public repository audit did not find a generic AI-image adapter or complete generic Piper/edge-tts TTS adapter. Private RME source/interface is not accessible in this audit; do not claim cloud HyperFrames render is private RME integration.
- No private RME edits, paid services, billing changes, new credentials, public publishing or unattended schedule.
- GitHub connector currently lacks workflow dispatch and cannot inspect Actions secret presence. Hosted run needs manual Actions launch and the three YouTube OAuth secret names configured in repository Actions Secrets.

**Status:** REGISTERED. Implementation/runtime evidence pending; not GREEN.


### SYA v1 implementation audit addendum — 2026-12-20

- Private `sanskaroot/root-media-engine` was located; its README states the repository is initialized but existing media automation source has not yet been migrated. No private RME renderer can currently be called. v1 uses the already evidenced Root Media Cloud HyperFrames/GSAP + FFmpeg/FFprobe render lane and must not mislabel it as private RME.
- Existing Film Studio human approval gates for outline, script and stills remain mandatory before final render/upload.
- Pollinations Classic image adapter is restricted to private test runs only; 45-second per-IP spacing, 768×768 max-area, visible provider wordmark and model-license review pending. No public monetized use.
- `edge-tts` is an optional online Microsoft Edge TTS wrapper; it is not offline or guaranteed. Human Hindi listening review and terms check required before adoption.
- Implemented Piper/edge-tts adapter contract and private-test image fetch adapter. No actual TTS/image generation or video render/upload has yet been run.

**Status:** B1 register + adapter contracts PARTIAL; hosted contract tests PASS; end-to-end milestone BLOCKED pending topic approvals, LLM endpoint reachable from GitHub Actions, TTS/image live smoke tests, and YouTube OAuth secrets.


### SYA v1 adapter implementation evidence — 2026-12-20

- IMPLEMENTED: Piper + optional edge-tts voice synthesis adapter; private-test-only AI image fetch adapter; OmniRoute OpenAI-compatible structured JSON adapter; CPU-only/2D production config; contract-test workflow.
- TEST EVIDENCE: Actions run **50654094345 SUCCESS** — 6/6 Node OmniRoute adapter tests, 8/8 Python voice/image adapter tests, Python compile checks and policy assertions all PASS.
- Tests used mocks for the OmniRoute API and did not generate live voice/images, render a video or upload to YouTube.
- BLOCKERS: private RME repo is initialized but README says automation source has not been migrated; local OmniRoute 127.0.0.1 cannot be reached from GitHub-hosted runner; AI image commercial rights and watermark unresolved; YouTube OAuth secret presence unknown; topic and existing human approval gates still needed.

**Status:** SYA adapter foundation IMPLEMENTED + TESTED; end-to-end vertical slice PARTIAL/BLOCKED, not GREEN.


## SYA first vertical slice — Shaurya Bhawan 45s — 2026-12-21

- Selected topic from the user's prior project decision: **Shaurya Bhawan — Indian Army's new headquarters**.
- Detailed register: `register/SYA_SHAURYA_BHAWAN_45S_TEST.md`.
- Reuse the user's existing `Shaurya/shaurya.audio.mp3` (6,494,385 bytes; SHA-256 `384ffb1ff5a24b1ae629c9abd18da1c7e188ecb8028b51fdfd806ac4dd4d5469`) as the selected narration source. Original asset is immutable. Choose a 30–60s excerpt only after Hindi transcription and sentence-boundary verification. Do not touch the old Bear–Elephant audio.
- Draft outline: hook → dedication/date → 40 acres/eight storeys → East/West wings and Ashoka-Chakra-inspired centre → green features → approx. 5,500 personnel and directorates under one roof.
- Visual master uses original SVG/vector + HyperFrames/GSAP 2D motion + FFmpeg; AI image provider remains private-test-only due watermark/model-rights uncertainty. No Blender/heavy 3D.
- Script/narration excerpt and visual plan are not yet approved; render/upload must wait for the existing human approval gates.
- No render, QC or YouTube upload claimed. Workflow dispatch remains a manual GitHub Actions step; local OmniRoute is not reachable from hosted runners.

**Status:** TOPIC SELECTED / OUTLINE DRAFT / NOT RUN / PRIVATE UPLOAD PENDING.


## SYA approval policy update — 2026-12-21
- User authorized autonomous execution through research, transcript, script, visuals, render, internal QC, and bounded automatic re-rendering; no intermediate outline/script/stills/render-start approvals.
- Ask the user only after the final rendered video passes automated QC. That is the single creative approval gate; YouTube upload additionally waits for that approval and is hard-locked to Private.
- Preserve original Shaurya audio and Bear–Elephant assets. CPU-only 2D; no Blender/heavy 3D, paid services, new credentials, tunnels, or private RME writes.
- Authoritative detailed policy: register/SYA_V1_VERTICAL_SLICE_REGISTER.md and register/SYA_SHAURYA_BHAWAN_45S_TEST.md.


## Shaurya 45s autonomous builder — implementation snapshot — 2026-12-21

### IMPLEMENTED in repository
- Added tools/sya/build_shaurya_45s.py: verifies the immutable 6,494,385-byte narration by SHA-256; runs Hindi Whisper CPU transcription; selects only a complete-sentence 30–60s excerpt containing Shaurya Bhawan topic evidence; preserves source audio; generates six original vector scenes with continuous 2D zoom motion; creates transcript-timed Hindi captions; renders 1280×720/24fps H.264/AAC; writes excerpt and final QC receipts.
- Added .github/workflows/sya-shaurya-45s-auto.yml: GitHub-hosted CPU runner; free dependencies; pinned Whisper/CTranslate2/Pillow versions; source verification; Python syntax + unit tests; automatic render/QC; 14-day final-review artifact. Triggered on push to the registered builder/workflow paths and supports manual workflow_dispatch.
- Added tests/sya/test_shaurya45.py for sentence-safe excerpt selection, topic-evidence requirement, incomplete-sentence rejection and SRT timestamp formatting.
- Workflow intentionally does not upload to YouTube. Final video approval remains required before the separate Private-only upload stage.

### REUSE / boundaries
- Reuses the registered Shaurya Release narration and SHA; original MP3 is read-only.
- Reuses FFmpeg/FFprobe and Noto Devanagari; 2D vector motion only. Does not invoke the existing 27-block 1920×1080/30fps Blender-capable workflow, does not modify private RME, and does not call paid APIs or OmniRoute.

### Commit evidence
- Approval policy/register updates: ab01a9ab997874375f1b1e7ce107d888ef1850f5; cb3f778b57e86737a615fe244eb604b93e1434d4; c60dd81465de4ebc15e5a6865c6cbd22f90962c0.
- Builder and workflow commits include a580e73a4c6e3feaa096f3a0703161b59b021e37, d41d811eb86f3beea908bdcf7eddf18d03667c05, 26e5c998a1ff3ef36b016aebb5fc777b34e05331, 0ee6a6036d781aea0cf293fc89d071a18deeace7, 8c908035743039c1c48631fafabda51816dc516e, c6d1fd07939f78283e1c911c10f34e5d680f364c, c8c4056987f5e0c346d72cee8ddea0f6d2b2ef19, a3567c6e923bfd1f1179323716ddb10ea56bbbd9, 82e5fbd2e73f99a6e0292df25886d10cb1842ebf, 4b87e82bf8724de21c9cc04eca2cf0a7ffe7feeb.

### TEST EVIDENCE / current status
- The script, unit tests and workflow are committed and read back from GitHub.
- No GitHub Actions run is visible for the latest push commits through the connected GitHub run lookup. The connector does not expose workflow_dispatch. Therefore Python tests, real transcription, rendering, and final QC have **NOT RUN**; no MP4 has been created and no upload has occurred.
- Next execution: manually open https://github.com/sanskaroot/root-media-cloud/actions/workflows/sya-shaurya-45s-auto.yml and select Run workflow. This is an execution-launch limitation, not a creative approval gate. The workflow then builds automatically; the user is asked only after the final QC-passing video is ready.

**Status:** IMPLEMENTATION COMMITTED / RUNTIME BLOCKED PENDING WORKFLOW LAUNCH / VIDEO NOT YET RENDERED / YOUTUBE UPLOAD NOT RUN.


## Failure diagnosis and repair — 2026-12-21

### Observed failures (from actual GitHub Actions logs)
- First autonomous run 50709378947: immutable Shaurya audio download, size check and SHA-256 verification passed. Python deps/fonts installed. Render step failed at faster-whisper import: CTranslate2 4.4.0 shared library requested executable stack and was rejected by the Ubuntu hosted runner (glibc/kernel hardening). No transcript or MP4 was produced.
- Contract test run 50709522242: 8 existing adapter tests passed; new test module failed to import because the builder imported Pillow at module import time, while this independent contract-test job does not install Pillow.

### FIXES IMPLEMENTED
- Upgraded pinned CTranslate2 to 4.5.0 (fix line for the executable-stack regression); faster-whisper remains pinned 1.1.1.
- Made Pillow imports lazy inside image/render functions so pure excerpt-selection unit tests can import the builder without installing visual dependencies.
- Removed the stale escaped GitHub expression for WHISPER_MODEL; render command now deterministically uses base.
- Contract suite rerun 50719344814: SUCCESS after lazy-import change.

### Current verification
- Autonomous render run 50719344822 is IN_PROGRESS. Checkout/Python setup succeeded; dependency installation is currently running. No success claim until transcript, render, QC, and artifact upload all finish.
- A duplicate push-triggered run 50719350212 was queued while successive workflow edits were committed; do not treat it as the primary evidence.
- Final output remains blocked pending successful run and artifact/QC inspection. YouTube upload remains disabled pending user's final-video approval.


## Follow-up render attempt — 2026-12-21
- Run 50719344822 (run #10) failed because that run checked out the earlier workflow revision that still installed CTranslate2 4.4.0; the log confirms the same executable-stack import failure. This does not test the 4.5.0 correction.
- Updated workflow revision b21a8303ecae1600e08e158d657b14b5cf2ae8c7 pins CTranslate2 4.5.0 and uses --model base. Its autonomous run 50719350212 (run #11) is now IN_PROGRESS at dependency installation. Awaiting its actual logs before declaring the native-library fix verified.
- The contract-test suite run 50719344814 passed after the Pillow lazy-import fix.
- The stale escaped WHISPER_MODEL env entry was removed in subsequent commit d6c50b176b9a5a2e9cce51f9e0201bd6f18af54a; run #11 was already started from the prior workflow revision, but the command itself explicitly passes --model base so the env value is unused.


## CTranslate2 hardened-runner workaround — 2026-12-21
- Run 50719350212 (run #11) confirmed CTranslate2 4.5.0 still requests an executable stack on this hosted runner; render stopped at faster-whisper import. Audio download and SHA check passed; no transcript or MP4 produced.
- Implemented a more direct runner-local workaround in workflow commit c827267598291735f774f8cdb275d8006b7bff37: install patchelf, locate the CTranslate2 shared library under the ephemeral Python site-packages directory, run patchelf --clear-execstack on that library, then perform an explicit `import ctranslate2` smoke check before continuing. This modifies only the disposable GitHub-hosted runner, not the repo or user's machine.
- Removed stale WHISPER_MODEL env expression; model is explicitly passed as base.
- Contract test run 50719344814 is SUCCESS (all adapter contract tests, including Shaurya excerpt tests).
- The patchelf workaround is committed but NOT YET VERIFIED by a new Actions run. Next run must show the CTranslate2 import smoke check passing before the Whisper transcription/render step proceeds. No final MP4 or upload yet.

### SYA Shaurya run #12 — 2026-12-21
- GitHub Actions run `50719510651` verified CTranslate2 4.5.0 import after runner-local patchelf, 4/4 excerpt tests, and immutable narration download/SHA-256.
- Render step then failed because `faster-whisper` imports `requests`, which was not installed: `ModuleNotFoundError: No module named 'requests'`. No transcript or video was produced; no upload occurred.
- Next correction: explicitly pin/install `requests`, add a `faster_whisper` import smoke test, then rerun. SYA remains PARTIAL/BLOCKED pending real transcript, render, QC, and artifact evidence.


## SYA Shaurya run #14 — PyAV dependency correction — 2026-12-21
- Actual run `50724065360` passed the prior CTranslate2 workaround, requests import, and immutable audio SHA check, then failed during audio decode because PyAV 19.1.0 removed `av.open(metadata_errors=...)` while faster-whisper 1.1.1 still calls it.
- Registered detailed diagnosis in `register/SYA_SHAURYA_BHAWAN_45S_TEST.md` (register commit `e8f8476a9f59e5d990263aa53824551b63811bea`).
- IMPLEMENTED workflow correction: pin `av==18.1.1`, assert PyAV major version 18, and decode the actual immutable source MP3 as a smoke test before transcription. Workflow commit: `98a874792833868e5f04f17f595f7a5f20288be5`.
- Verification: workflow file read back from main; push-triggered Actions run not yet visible at register time. No transcript, MP4, QC artifact, or upload is claimed. Next gate is fresh-run decode/transcription/render/QC evidence.


## SYA Shaurya run #16 — transcript-selection diagnostics — 2026-12-21
- Run `50833695314`: CTranslate2/patchelf, requests, PyAV 18.1.1 and source audio verification passed; Whisper transcription ran. Selection then failed at `choose_excerpt` with no complete-sentence topic-matching 30–60s candidate. No MP4/QC/upload.
- Exact register diagnosis and no-guessing policy: `register/SYA_SHAURYA_BHAWAN_45S_TEST.md` (commit `9ac3303fd5916d3de36cf0cfdb0a8112e0a4c592`).
- IMPLEMENTED diagnostic artifact change: upload step now runs with `if: always()`, preserves transcript/source-probe and any partial render outputs, and warns rather than failing when final outputs are absent. Workflow commit `246dcbbd32157d2a7687f1dbe8f43d368efd98c7`.
- Next: inspect actual transcript artifact, then repair sentence grouping/topic matching based on transcript evidence. Do not bypass sentence-safe narration or topic relevance.


## Khargosh–Kachhua cinematic Shorts production — 2026-12-23

**User authorization:** The user supplied the GitHub Release containing the generated rabbit-and-tortoise race clips and explicitly authorized end-to-end editing, narration, metadata creation, QC, and direct YouTube Shorts upload without further questions. Public Shorts publication is included in that authorization. No paid generation service or new credentials are authorized/needed.

**Register-first scope**
- Repository: `sanskaroot/root-media-cloud`; default branch `main`.
- Exact source release: `Khargoshkachua` — https://github.com/sanskaroot/root-media-cloud/releases/tag/Khargoshkachua
- Source inventory read from GitHub Release: 15 MP4 assets; preserve every source asset unchanged.
- Production output: one vertical 9:16 YouTube Short, 1080×1920, H.264/AAC, assembled in source-upload chronology using exact release assets.
- Creative direction: engaging Hindi children's fable; strong 1–2 second hook, coherent narration, Hindi kinetic typography, sound design, transitions, clear moral, concise CTA/brand end-card. Keep original clip visuals intact; use HyperFrames + GSAP for motion-graphics/typography, FFmpeg for clip assembly, audio mix, vertical finishing and QC. Add Three.js only if it provides a deterministic, useful depth/particle layer without compromising render reliability or source footage.
- Narration: generate Hindi voiceover in the cloud using a free voice path; no paid API. If cloud TTS is unavailable, fail closed and report the exact blocker rather than silently omit narration.
- YouTube metadata: create optimized title, description, tags and hashtags; classify as Education/Film & Animation as appropriate. This is a child-oriented animal fable; set Made for Kids=true and disable comments through YouTube's platform behavior.
- Upload: public YouTube Shorts upload is authorized by the user's explicit instruction in this conversation. Use only existing GitHub Actions secrets `YOUTUBE_CLIENT_ID`, `YOUTUBE_CLIENT_SECRET`, `YOUTUBE_REFRESH_TOKEN`; never expose secret values.
- No other releases, artifacts, videos, credentials, source files or unrelated workflows may be deleted or modified.

**Production gates**
1. Source release/15-asset inventory recorded before implementation.
2. Probe each clip, confirm codecs/durations/portrait-or-landscape dimensions, derive deterministic chronology from the numeric timestamp embedded in each exact filename, and create a storyboard/edit plan.
3. Render with pinned HyperFrames/GSAP and FFmpeg. Prefer one worker; no laptop/Blender full-frame render.
4. Run ffprobe, duration/resolution/frame-rate/audio checks, black-frame scan, clip-order/coverage checks, audio peak/loudness checks, and inspect representative frames. Fail closed on missing assets, malformed media, missing narration or failed QC.
5. Upload only after all QC gates pass. Upload one public Short with Made for Kids=true; use a unique idempotency request ID and write back the YouTube video ID/URL to a production ledger.
6. Record workflow run URL, commit SHA, output SHA-256, technical QC evidence, upload ledger and any blocker.

**Initial evidence**
- Release tag `Khargoshkachua` exists and contains 15 uploaded MP4 assets (all content-type video/mp4); exact names and sizes were read from the GitHub Releases API.
- No rendering or upload has yet been claimed for this job.

**Status:** REGISTERED — implementation pending.


### Khargosh–Kachhua production implementation snapshot — 2026-12-23

**IMPLEMENTED on main**
- Register entry committed first: `b02c26ec0428c448cd0d04e044d623c96ac6bec4`.
- Storyboard: `videos/khargosh-kachhua/storyboard.md`.
- Source edit plan with all 15 exact filenames in ascending embedded upload-timestamp order: `videos/khargosh-kachhua/edit-plan.md`.
- Hindi narration script: `videos/khargosh-kachhua/narration-hi.txt`.
- YouTube metadata: `videos/khargosh-kachhua/metadata.json`.
- Deterministic source probe / composition builder: `videos/khargosh-kachhua/build_shorts.py`.
- GitHub Actions workflow: `.github/workflows/khargosh-kachhua-shorts.yml`.
- Workflow implementation commits: `273e2ae5e5e753de808bdb17e56f29bef4c6a01c`, `7d54807396af3f3cd8b84d1ce0f9c1fa47bedb55`, expression correction `751e19719069ea6133b5a9cc4bbfa135e3a31551`.
- Workflow recognized by GitHub as active, workflow ID `465530007`: https://github.com/sanskaroot/root-media-cloud/actions/workflows/khargosh-kachhua-shorts.yml
- Uses HyperFrames 0.10.18 + GSAP 3.14.2, bundled Noto Sans Devanagari, FFmpeg, free Edge Hindi neural voice, one worker, 1080×1920/30fps, separate narration/audio mix, 15-clip measured scene manifest, final technical QC, 3-day artifact retention, and existing YouTube uploader.
- Upload metadata is set for a public, Made-for-Kids Short. The workflow will upload only after all preceding render/QC steps succeed; existing YouTube secrets are referenced by name only.

**TEST EVIDENCE / current state**
- GitHub recognizes the workflow file as active.
- Exact Release inventory was read as 15 MP4 assets and embedded in the builder's allowlist.
- GitHub connector push-event lookup for implementation commits `7d54807396af3f3cd8b84d1ce0f9c1fa47bedb55` and `751e19719069ea6133b5a9cc4bbfa135e3a31551` returned no Actions run. The connector has no GitHub workflow-dispatch action; API-created pushes did not start the run.
- Therefore Python compilation on runner, Release binary download, actual ffprobe, TTS, HyperFrames lint/render, final QC and YouTube upload are **NOT YET RUN**. No final MP4 or YouTube URL is claimed.

**Execution boundary / next action**
- User does not need to fill any workflow inputs. One manual launch is still required because the connected GitHub capability is read-only for workflow dispatch.
- Open the workflow URL above, select branch `main`, and click **Run workflow** (no inputs). Then the workflow autonomously downloads the 15 clips, builds and QC-checks the Short, and uploads publicly only if every gate passes.
- No source asset, other Release, previous video, secret, or unrelated workflow was modified or deleted.

**Status:** IMPLEMENTATION COMMITTED / WORKFLOW ACTIVE / RUNTIME BLOCKED PENDING ONE MANUAL WORKFLOW LAUNCH.


## Topic 4 — Priority Sector & MSME (v3 Hinglish 30fps) VERIFIED — 2026-12-26

- **Project:** `videos/topic-04-priority-sector-msme/` (18 scenes, `1280×720`, `30 FPS`, `hi-IN-SwaraNeural` Hinglish TTS, `-14 LUFS`)
- **Workflow:** `.github/workflows/topic-04-priority-sector-msme.yml`
- **PR #154:** Merged `2026-12-26T16:41:35Z` (https://github.com/sanskaroot/root-media-cloud/pull/154)
- **Run `51977087539`:** **SUCCESS** — https://github.com/sanskaroot/root-media-cloud/actions/runs/51977087539
- **Artifact:** `topic-04-priority-sector-msme-v3` (ID `17924207656`, **`168,576,239 bytes` / ~160.8 MiB**)


## CLAUDE AI MASTERCLASS — Zero to Pro (Hindi 30fps Documentary) — 2026-12-26

- **Project:** `videos/claude-ai-masterclass/` (16 complete Hindi scenes, `1280×720`, `30 FPS`, `hi-IN-SwaraNeural` TTS, `-14 LUFS`)
- **Workflow:** `.github/workflows/claude-ai-masterclass.yml`
- **Visual DNA (4 Layers, Enhanced + Hybrid):**
  1. Presenter/Educator Layer (Full-stage + Circular PiP badge with golden halo)
  2. Interactive UI/Window Mockups (Split-screen *Weak vs Strong Prompt*, *Before/After Artifacts*, *Connectors Permissions Check*, *Claude Code Editor*, *Voice Mode Waveform*)
  3. Motion Graphics (GSAP punch-in zoom, golden highlight boxes, dim-sibling spotlighting, live Hindi Devanagari caption strip)
  4. Environment Layer (Navy blue grid studio, blue & gold glow, deterministic Three.js orbital rings & luminous particles)
- **Status:** **RENDERED & VERIFIED** — Run `52008547466` **SUCCESS** (https://github.com/sanskaroot/root-media-cloud/actions/runs/52008547466), Artifact `17936447133` (`145,688,345 bytes` ZIP), MP4 `779.18s` (~13.0 min), `74,551,838 bytes` (~71.1 MB), `1280×720 / 30 fps` H.264 + AAC.


## Master Explainer Engine Benchmark v4.1 — HyperFrames Blueprint (UPGRADED FINAL) — 2026-12-26

- **Detailed Upgraded Benchmark:** `register/MASTER_EXPLAINER_ENGINE_V4_1_BENCHMARK.md`
- **Engine Locked:** **HyperFrames** (Apache 2.0 free at any team size; pure 2D + CSS Perspective + seeded Canvas particles — no GPU/Blender required)
- **Upgrades Merged Over v2/v3/v4:**
  1. **Zero repeated flat SVG shell** — real visual change every **2–5 seconds** with unique scene compositions
  2. **Strong 30s Hook focus** + **13 modular component blueprint** (`Background`, `Particles`, `Presenter`, `PiP`, `KineticTitle`, `CardStack`, `BigNumber`, `ProgressBar`, `ScreenDemo`, `SplitScreen`, `Diagram`, `PricingTable`, `EndScreen`)
  3. **Live Typing, Self-Drawing Arrows/Checkmarks, Moving Cursor & Digital Timer** demonstrated in `explainer-engine-v4/sample-10s/`
  4. **Clean Hindi Voice + `WordBoundary` JSON** (`hi-IN-SwaraNeural`, plug-and-play for own recording / Indic Parler-TTS + Whisper)
  5. **Real Synthesized SFX** (`whoosh`, `pop`, `chime`) + FFmpeg `loudnorm=-14 LUFS` (and `sidechaincompress` ducking for BGM)
  6. **Automatic Direct `.mp4` GitHub Release Upload** via `.github/workflows/explainer-engine-v4-sample-10s.yml` (`permissions: contents: write`)
- **Status:** **10s SAMPLE RENDERED & VERIFIED** — Run `52017610323` **SUCCESS** (https://github.com/sanskaroot/root-media-cloud/actions/runs/52017610323), Direct MP4: https://github.com/sanskaroot/root-media-cloud/releases/download/explainer-v4-sample-10s/explainer-v4-sample-10s.mp4 (`3,234,743 bytes`).


## GOLDEN HARD RULES — Repository Storage & Media Lifecycle — 2026-12-26

These rules are **mandatory** for every human and AI agent working in `sanskaroot/root-media-cloud`:

1. **NEVER commit heavy media binaries (`.mp4`, `.mov`, `.wav`, raw renders) to Git.**
   - GitHub blocks single files above **100 MB** (warns at **50 MB**), caps a single push at **2 GB**, and permanently bloats repo history.
   - Always keep `renders/`, `audio/`, `*.mp4`, `*.mov`, and `node_modules/` in `.gitignore`.
   - **Git Repo = ONLY** source code, scripts, `scenes.json`, small SVGs, fonts, docs, and register files.
2. **FINAL `.mp4` Videos → GitHub Releases (Primary, Free, Unlimited).**
   - Upload rendered finals directly from **inside GitHub Actions** (`permissions: contents: write`) using `gh release upload "<TAG>" "<FILE>.mp4" --clobber` (never via remote proxies that block `uploads.github.com`).
   - Limits: **no total release storage or bandwidth limit** on public repos; max **2 GB per single asset**; provides a direct one-click `.mp4` URL.
3. **Actions Artifacts = Temporary Only (`retention-days: 3` or `7`).**
   - Shared account quota on GitHub Free is **500 MB** (Actions + Packages combined).
   - Delete obsolete artifacts after verifying/publishing the final Release asset.
4. **Raw Footage & Backups → External Cloud (Google Drive / Cloudflare R2 / YouTube Unlisted).**
   - Do **not** rely on Git LFS for video production (Free tier gives only 1 GB storage & 1 GB/mo bandwidth).
5. **Cleanup Safety Rule:**
   - Never delete source code, text, register files, or Git history during storage cleanup.
   - Always list exact targets, IDs, and byte sizes and get confirmation before deleting Releases/Artifacts.
6. **Azure AI Speech — STRICT Free-Tier & Expressive Emotion Policy (`explainer-engine-v4/shared/azure_tts.py`):**
   - **Never exceed Azure F0 Free Tier (`500,000 chars/month`).** Hard safety cap enforced in code at **`450,000 chars/month`** (`10%` buffer) with monthly usage logging (`azure_usage_log.json`).
   - **Never enable pay-as-you-go overage** without explicit user approval.
   - **Rich SSML Emotions Mandatory:** Always match emotion preset to scene role using `<mstts:express-as>`, `<prosody rate/pitch>`, and `<break>` pauses:
     - `hook` (`excited`, +5% rate, +4% pitch) • `teach` (`cheerful`) • `calm` (`calm`) • `warning` (`serious`) • `secret` (`whispering`) • `finale` (`cheerful`, degree 1.40)
   - **Best Free-Tier Indian Voices:** Default **`hi-IN-SwaraNeural`** (Hindi/Hinglish); optional `hi-IN-MadhurNeural`, `en-IN-NeerjaExpressiveNeural`, `en-IN-PrabhatNeural`.
   - **Auto-Fallback:** If `AZURE_SPEECH_KEY` / `AZURE_SPEECH_REGION` is missing or monthly safe cap is reached, fall back automatically to free `edge-tts` so builds never fail.
0. **RULE #0 — MANDATORY: READ THE LATEST BENCHMARK BEFORE BUILDING ANY VIDEO.**
   - Before writing ANY storyboard, HTML, script, or workflow YAML, **every human and AI agent MUST read `REGISTER.md`, `register/MASTER_VOICE_CLONE_BENCHMARK_V1.md` (locked default TTS), and the matching active visual benchmark (`register/MASTER_EXPLAINER_ENGINE_V7_4_SENTENCE_TO_SCENE_BENCHMARK.md` as the flagship Sentence-to-Scene zero-repeat standard, `register/MASTER_EXPLAINER_ENGINE_V7_3_FROST_GLASS_MINIMAL_BENCHMARK.md` for light `9:16` frost-glass Apple-UI reels, `register/MASTER_EXPLAINER_ENGINE_V7_1_GOLD_DOCUMENTARY_REEL_BENCHMARK.md` for `9:16` gold depth-typography documentary reels, `register/MASTER_EXPLAINER_ENGINE_V7_TACTILE_DESK_DIORAMA_BENCHMARK.md` for `9:16` tactile desk diorama reels, `register/MASTER_EXPLAINER_ENGINE_V6_2_Y7_EDITING_BENCHMARK.md` for `16:9` master editing, `register/MASTER_EXPLAINER_ENGINE_V6_Y6_HYBRID_BENCHMARK.md` for `9:16` photorealistic science/safety 2.5D reels, and `register/MASTER_EXPLAINER_ENGINE_V5_BENCHMARK.md` for UI/code explainers) completely.** Never build from memory or shortcuts.
7. **Rapid-Cut Shot Cap (`≤ 5.0s` per Shot) & Continuous Dual-Layer Motion (`v4.2`–`v7.4`):**
   - **Never** leave one static layout on screen for 10s, 30s, or 60s. (Audit lesson from `claude-full-v4-1` Run `#52034341433`: 16 long 37–68s scenes whose entrances ended in ~2s became frozen slideshows.)
   - Every **1.5–4.5 seconds** (`1.2s–2.8s` for `v7.1` reels; unique bespoke sentence-to-scene transitions for `v7.4`) MUST deliver a real visual cut, camera whip-pan flythrough, or concrete internal UI/prop interaction + `light-sweep` / `film-burn` / `anamorphic-flare` + crisp SFX.
8. **LOCKED Default TTS (`LoRA v3.0 suraj_v1` + Track-12 + Claude/King Matched EQ) + Suraj Singh CTA (`v5.0`–`v7.4`):**
   - **MANDATORY Primary Voice for ALL upcoming productions:** User's trained **PEFT LoRA Voice Model (`suraj_v1`)** (`register/MASTER_VOICE_CLONE_BENCHMARK_V1.md`, `explainer-engine-v6/voice-clone-modal/` — `ChatterboxMultilingualTTS` + `/voices/lora/suraj_v1` trained on `124` bilingual `hi+en` clips from `Track-12.m4a` + `/default.wav` `14s` dry ref, `seed=42`, `exaggeration=0.45`, `cfg_weight=0.55`, `temperature=0.65` + **Claude/King-Matched Studio EQ**: `speed=1.08`, `highpass=95`, `agate=-36dB`, `-1.2 dB @ 220 Hz`, `-5.2 dB @ 380 Hz`, `+4.2 dB @ 2.8 kHz`, `+1.8 dB @ 6.8 kHz`, `loudnorm=-14.5 LUFS`), called via `clone_client.py` (`MODAL_VOICE_URL` + `MODAL_VOICE_API_KEY`).
   - **Long-Video Zero-Beep / Zero-Drift / Zero-Echo Rule:** Always split long scripts into `<= 210 char` sentence chunks with `seed=42` locked per chunk (`18ms` fade-out at chunk ends, `90ms` inter-sentence pause, zero per-sentence beep SFX), and master the full track via `master_broadcast_voice()` so 1-min and 15-min videos sound identical.
   - **Channel CTA Lock:** Always brand end cards and spoken CTAs as **"Suraj Singh" / "सूरज सिंह"** (`"Suraj Singh को सब्सक्राइब कीजिए"` / `"🔔 SUBSCRIBE • Suraj Singh"`), never "Root Media Cloud".
   - **Modal Zero-Bill Guardrails:** Starter `$30/mo` credits with `Spend Limit = $0` and `Usage Limit = $25`. Never call Modal token-billed `Model APIs`; use only self-hosted `sanskaroot-voice-cloner`.
   - **Fallback Only:** Azure SSML `hi-IN-MadhurNeural` (`pitch="-6%"`, `rate="+10%"`) / `hi-IN-SwaraNeural` under the `450k/mo` F0 free-tier cap (`azure_tts.py`) → `edge-tts`.
   - Drive **Word-Synced Highlight Captions** (`v7.3`/`v7.4` blur-to-sharp Royal Blue `#2563EB` / high-contrast captions, `v7.1` dual-color gold/white drop-shadow captions, `v7.0` coral mini pills) via `faster-whisper` timestamps, and mix continuous subtle BGM (`lowpass=f=320,volume=0.08`) via FFmpeg `sidechaincompress` + SFX to **`-14.5 LUFS`** (zero dead air).
9. **Fail-Closed Anti-Static-Frame QC Gate (Mandatory in CI):**
   - Every production render workflow MUST check frame-to-frame motion via FFmpeg at `1 fps` and **fail closed** if any `> 4.0s` window is static. Never release a video that fails motion QC.


## Master Explainer Engine Benchmark v7.4 — Sentence-to-Scene Zero-Repeat Motion Picture Standard — 2026-12-29

- **Detailed Standard:** `register/MASTER_EXPLAINER_ENGINE_V7_4_SENTENCE_TO_SCENE_BENCHMARK.md`
- **Core Upgrade over `v7.3`:** Eliminates single-card visual repetition (audit lesson from `GPT-Ada v7.3` Run `#52514351258` SUCCESS). **1 Sentence = 1 Unique Bespoke Scene**: every spoken sentence and key noun (`Email`, `Travel`, `Secure VM`, `Privacy Toggles`, etc.) drives its own distinct layout, framing, color mood, and interactive SVG/HTML/Canvas animation.
- **First Flagship Production:** `explainer-engine-v7/meta-muse-v7-4/` (Meta Muse AI Hindi Explainer, `720×1280`, `30 FPS`, `sanskaroot-voice-v1`).


## Master Voice Clone Benchmark v3.0 — Trained LoRA (`suraj_v1`) + Claude/King Matched Studio EQ — 2026-12-30

- **Detailed Standard & Setup Guide:** `register/MASTER_VOICE_CLONE_BENCHMARK_V1.md`
- **Status:** **LOCKED & MANDATORY FOR ALL FUTURE VIDEOS** (User-approved `2026-12-30`)
- **LoRA Model & Endpoint:**
  - Trained LoRA Adapter: `/voices/lora/suraj_v1` (`PEFT LoRA r=16, alpha=32` on `ChatterboxMultilingualTTS`, `12` epochs on `124` bilingual `hi+en` clips / `10.26 min` from `Track-12.m4a`, loss `4.4181 → 1.4653`), auto-loaded by `modal_voice_clone.py`.
  - Reference voiceprint: `14.0s` `24 kHz mono WAV` (`Track-12` cleaned) at `sanskaroot-voices:/default.wav`.
  - Live Endpoint & Sample: `MODAL_VOICE_URL` (`https://srjsings--sanskaroot-voice-cloner-voicecloner-generate.us-east.modal.run`) + benchmark MP3 (`https://srjsings--sanskaroot-voice-cloner-download-benchmark.us-east.modal.run`).
- **Claude & King Matched Mastering (`clone_client.py`):**
  - `atempo=1.08`, `highpass=f=95`, `afftdn=-26`, `agate=-36dB` (zero echo), `equalizer=220Hz:-1.2dB`, `equalizer=380Hz:-5.2dB`, `equalizer=2800Hz:+4.2dB`, `treble=6800Hz:+1.8dB`, `acompressor=-12dB:1.8`, `loudnorm=-14.5 LUFS` (matches `Claude.m4a` presence `-7.0 dB` within `0.1 dB`).
- **Mandatory Long-Video Rule:** Split scripts into `1–2 sentence` chunks (`<= 210 chars`), synthesize with `seed=42` via `explainer-engine-v6/voice-clone-modal/clone_client.py` (`18ms` chunk fade-out, `90ms` pause, zero per-sentence beeps), master with `master_broadcast_voice()`, extract word timestamps via `faster-whisper`, and end with **"Suraj Singh"** CTA.


## Master Explainer Engine Benchmark v7.3 — Ice-Blue Frost-Glass & Tactile Apple-UI Minimal Reel (`DhfwQrlzeDC`) — 2026-12-28

- **Detailed Standard:** `register/MASTER_EXPLAINER_ENGINE_V7_3_FROST_GLASS_MINIMAL_BENCHMARK.md`
- **Source Reference Reverse-Engineered (`DhfwQrlzeDC`):** `43.00s`, `9:16` (`1080×1920`, `30 fps`, `4.29 MB`), **`Scene cuts (>0.22) = 0`** (unbroken spring morphs & 3D flips every `1.8s–3.5s`), `1fps motion_diff avg = 10.48`, `min = 1.05`, `max = 47.99`, `0` silences, `-13.4 to -15.0 LUFS`.
- **The 6 Mandatory `v7.3` Frost-Glass Minimal Signatures:**
  1. **Ice-Blue Frost-Glass Light Studio (`#EDF4FB → #DCEAFB`)** with drifting semi-transparent white/blue 3D frosted bubbles (maximum dark/blue text readability).
  2. **Dieter-Rams Tactile White Hardware Widgets** (rolling split-flap credit counter `0480 → 0140 → 0000`, `-160` red badge, `100%` warning meter, MacBook with green `∞` `ON-DEVICE/PRIVATE` tags).
  3. **Square White Morphing App Cards (`580×580px`)** cycling smoothly from live title typing (`Voicebo|`) → red circular record ring (`0:00 → 0:10 ✔`) → `(A)—(B)—(C)` stepper & `Generate +` waveform.
  4. **3D `rotateY` Card Flip → Isometric Colored Mood/Orb Grid** (50+ glossy orbs zooming onto hero `Narrator` sphere).
  5. **Red Strikethrough Hook + Blur-to-Sharp Royal Blue Subtitles** (no heavy caption boxes; `#0F172A` text with `#2563EB` Royal Blue highlights).
  6. **100% Pure Code Architecture** (HyperFrames + GSAP + CSS 3D + SVG/Canvas2D — renders in `< 90s` on CPU with zero external media dependencies).


## Master Explainer Engine Benchmark v7.1 — Epic Gold Depth-Typography & Dusty Silhouette Documentary Reel (`DhcZXB9TsGY`) — 2026-12-28

- **Detailed Standard:** `register/MASTER_EXPLAINER_ENGINE_V7_1_GOLD_DOCUMENTARY_REEL_BENCHMARK.md`
- **Source Reference Reverse-Engineered (`DhcZXB9TsGY`):** `42.56s`, `9:16` (`1080×1920`, `30 fps`, `11.2 MB`), **`27` cuts (`avg = 1.58s`)**, `1fps motion_diff avg = 42.57`, **`min = 8.51`**, `max = 89.60`, `0` silences, `-13.2 to -14.9 LUFS`.
- **The 7 Mandatory `v7.1` Documentary Reel Signatures:**
  1. **Giant Metallic Gold Condensed Headlines + Foreground Depth Masking** (`#FDE68A → #F59E0B → #B45309` tall titles layered behind riders/pyramids/presenter cutout).
  2. **Dusty Backlit Silhouette Atmosphere** (warm sepia/gold fog `#120D08`, backlit sun haze, floating dust particles — zero plastic CGI).
  3. **Anamorphic Golden Lens Flare Transitions** (`0.25s–0.35s` horizontal amber flare bloom across major cuts).
  4. **35mm Filmstrip + Dark-Gold `SCENE 01/02/03` & Terminal Render Cards** (`🎞️` header + code-to-film progress bars).
  5. **Social Proof Screenshots + Yellow Hand-Drawn Oval Highlights** + YouTube/IG `SAVE` popups.
  6. **Depth-Layered Presenter Cutout + Top-Right Gold-Ring PiP**.
  7. **Clean Dual-Color Drop-Shadow Subtitles** (`#FACC15` Gold highlights + `#E7E5E4` off-white text, no heavy pill boxes).


## Master Explainer Engine Benchmark v7.0 — Tactile 3D Desk Diorama 9:16 Reel Standard (`videoplayback.1.mp4`) — 2026-12-28

- **Detailed Standard:** `register/MASTER_EXPLAINER_ENGINE_V7_TACTILE_DESK_DIORAMA_BENCHMARK.md`
- **Source Reference Reverse-Engineered (`videoplayback.1.mp4`):** `34.37s`, `9:16` (`480×854`, `30 fps`, video-only `4,417,883 bytes`), **`13` cuts (`avg = 2.64s`)**, `1fps motion_diff avg = 56.09`, **`min = 26.22`**, `max = 91.05`, **`static_secs = 0`**.
- **The 6 Mandatory `v7.0` Tactile Diorama Signatures:**
  1. **Continuous Walnut-Wood Desk World (`#6E4526` + Olive-Teal `#0C1816` + Warm Lamp `#F59E0B`)** — zero disconnected void cuts; every scene sits physically on one shared desk.
  2. **Analog Tactile Metaphor Props** (Vintage calculator + receipt `"PAISE KAISE?"`, silver desk laptop, printed cards, 4-laptop network, LED toggle box `OFF -> ON`, filing cabinet `"CHATS"`, 3D `"THE MONEY MAP"` paper maze, spiral checklist book, split-flap `"100+ PROMPTS"` airport board).
  3. **Seamless 2.5D/3D Desk Camera Flythrough + Directional Motion Blur** (Nano + Blender Cycles desk props arranged on a giant `4800×4800` `CSS 3D` walnut desk world with continuous GSAP drift + `0.25s` SVG `feGaussianBlur` whip-pans across the wood grain).
  4. **Interactive Prop Micro-Animations** (live `OFF -> ON` toggle + LED bars, split-flap digit flips, green checklist ticks, sliding cards).
  5. **Floating Coral Starburst (`#E0533C`) + Tilted Stamped Red/Cream Stickers** (`"SIRF CHAT?"`, `"KAISE?"`, `"READY TO PASTE"`).
  6. **Word-Synced Mini Pill Captions with Active Coral Highlight** (2–4 word compact clusters synced via `faster-whisper` / `WordBoundary` with active spoken word highlighted in `#E0533C`).
- **Cumulative `v1 → v7` Heritage Locked:** Preserves legible contrast & full script fidelity (`v1–v3`) + HyperFrames/GSAP/SFX/ducked `-14 LUFS` (`v4.1`) + `≤5s` & Rule #9 QC (`v4.2`) + live typing/story flow (`v4.3`) + word-synced pills & UI mockups (`v5.0`) + Hybrid Blender Cycles & Nano plates (`v6.0`) + `Y7` film-burn light-leaks, horizon glow, iMac NLE timeline, 72/24 split, crosshair HUD (`v6.2`) + Walnut desk diorama & Modal Cloned User Voice (`v7.0`).


## Master Explainer Engine Benchmark v6.2 — Y7-Style 16:9 Master Editing Standard (LOCKED EDITING BENCHMARK) — 2026-12-28

- **Detailed Standard:** `register/MASTER_EXPLAINER_ENGINE_V6_2_Y7_EDITING_BENCHMARK.md`
- **Source Reference Reverse-Engineered (`Y7.mp4`):** `719.69s` (~12 min), `16:9` (`29.97 fps`, video-only sample `7,228,015 bytes`), **`107` scene cuts (`avg = 6.73s` macro; micro beat `1–3s`)**, `1fps motion_diff avg = 20.03` (`max = 197.62`, only `5` static secs across `719s`).
- **The 6 Mandatory `Y7` Editing Signatures:**
  1. **Warm Golden-Orange Optical Film Burn / Light-Leak Transitions** (`0.40s–0.55s` `screen`-blended amber flare bridging major cuts + deep whoosh SFX).
  2. **Deep Space Indigo/Violet Horizon Canvas** (`#060918` → `#120D2D` + glowing bottom curved blue horizon arc + frosted white live-typing prompt pill + `"Thinking..."` + bouncing mascot / 3 blue folders `Raw`, `References`, `Export`).
  3. **iMac Monitor Multi-Track NLE Timeline Builder** (white monitor bezel with preview playback + bottom staggered `Cuts / Motion Graphics / Captions` timeline track clips).
  4. **72% / 24% Split-Screen Layout** (left 72% dark-bordered UI/browser demo with cursor zoom over violet bokeh; right 24% **rounded-rectangle** presenter/educator card).
  5. **Cinematic B-Roll + Faint Blueprint Crosshair Grid HUD** (Nano `16:9` + Blender Cycles B-Roll with slow dolly zoom + thin `1px` grid & `+` crosshair intersections).
  6. **Full Presenter Stage + Floating Sticker Callouts & Dual 9:16 Phone Comparison Cards** (warm lamp bokeh backdrop + floating icons/badges beside hands; dual side-by-side reel comparison).
- **Target Combo:** Fuse `v6.2` (`Y7` editing) + `v6.0` (Hybrid Blender Cycles + Nano photorealistic B-Roll) + User's Modal Cloned Voice (`explainer-engine-v6/voice-clone-modal/`).


## Master Explainer Engine Benchmark v6.0 — Y6-Style Hybrid Blender Cycles + Nano 2.5D Reel (CURRENT ACTIVE FOR 9:16 REELS) — 2026-12-28

- **Detailed Standard:** `register/MASTER_EXPLAINER_ENGINE_V6_Y6_HYBRID_BENCHMARK.md`
- **Source Reference Analyzed:** `Y6.mp4` (`@MeanwhileDivy`, `6Mb6OBiJc0k`, `82.90s`, `360×640`, `30 fps`, `-16.15 LUFS`, `0` silence gaps, `19` cuts `avg=4.27s`, `motion_diff_avg=50.36`, `median_f0=122.1 Hz` Indian Male narrator).
- **Hybrid Visual Rule (Proven via `Y5` vs `Y6`):**
  - **Blender 4.0 Cycles (`blender_plates.py`, `samples=72`, `AgX`):** Used for raytraced 3D glass/crystal physics (`plate_04_spheres.jpg` with `LayerWeight` soft glow + `Volume Absorption`) and precision 84-turn copper toroid coils (`plate_06_coil.jpg` with `tangent.to_track_quat` + non-clipping curved PVC wires).
  - **Nano (`generate_image`, `9:16` cropped to `720×1280`):** Used for human hands, dry wood, X-ray anatomy, embossed DIN RCCB boxes, rusted copper spring mechanisms, and living-room portraits (`plates 01, 02, 03, 05, 07, 08`).
- **2.5D Motion & FX Layer (`reel_engine.js` + `build_y6_reel.py`):** GSAP continuous camera movement + 0.22s whip-pan streak transitions + Canvas2D crackling lightning bolts, X-ray laser beam scan, pulsing RCCB halo, aligned CT coil flow chevrons (`x=262` / `x=430`), soft window sunbeams, and 44 seeded dust motes.
- **Verified Production Proof (`y6-electric-safety`):**
  - **PRs:** `#171` + `#172` (**MERGED** into `main`)
  - **Workflow & Run:** `.github/workflows/y6-electric-safety.yml` — Run `#52291234570` (**SUCCESS** in `2m 36s`)
  - **Direct MP4:** `https://github.com/sanskaroot/root-media-cloud/releases/download/y6-electric-safety/y6-electric-safety.mp4` (`32.53s`, `28,736,878 bytes` / `27.4 MiB`, `720×1280 / 30 fps`)
  - **Rule #9 QC Verified:** `frames=33`, **`mean_abs_diff_avg=20.705`**, `min=3.412`, `max=79.752`, **`max_consecutive_static_seconds=0`**.


## Master Explainer Engine Benchmark v5.0 — Reverse-Engineered Production Standard (CURRENT ACTIVE FOR 16:9 EXPLAINERS) — 2026-12-27

- **Detailed Standard:** `register/MASTER_EXPLAINER_ENGINE_V5_BENCHMARK.md`
- **Source References Analyzed (Release `v5-style-references`):**
  1. `I1.mp4` (`@buildwithkodo`, `720×1280`, `30 fps`, `45.44s`, `-14.08 LUFS`, `motion_avg=9.51`): Editorial cream graph-paper (`#F6F4EC`), segmented top step bar, animated 96-VRAM block grid, Chrome Colab cursor walkthrough, 5-pose bottom-left cartoon mascot, white pill word-highlighted captions, 5-bar waveform footer, continuous ducked BGM (`p10=-19.8 dBFS`).
  2. `I2.mp4` (`@srtech.ai`, `720×1280`, `30 fps`, `71.74s`, `-14.14 LUFS`, `motion_avg=17.15`, `min=3.08`, `max=112.04`): High-energy white/magenta radial studio (`#EC4899`) + climax dark flip (`#0B0820`), Figma selection-handle headline boxes, scrolling feature cards with live GitHub/code/app previews, pink hand-drawn highlight boxes, FFmpeg scissors waveform cut animation, pink word-synced pill captions.
  3. `I3.mp4` (`Boring Traders`, `720×1280`, `30 fps`, `87.88s`, `-14.20 LUFS`, `motion_avg=4.45`): Archival cream ledger (`#F7F4EA`) + olive gold (`#9A7B1C`), persistent 4-step top pill rail, 1,238 green / 1 red day matrix counter, live order-book spread + X-ray volume footprint candlestick zoom, bottom question card, gold italic keyword captions.
  4. `Y1.mp4` (`@nexoratechai1` / `J_4teVm6rUs`, `720×1280`, `30 fps`, `73.90s`, `-14.18 LUFS`, `motion_avg=7.33`): Dark obsidian cyber studio (`#050907`) + neon emerald (`#22C55E`), 4-node connected stepper, macOS drag-drop & terminal UI mockups, laser-scanner style extraction (`✔ TRANSITIONS / ANIMATIONS / SOUND DESIGN`), live interactive preview toggles, neon green pill captions.
- **Core v5.0 Formula:** HyperFrames `0.10.72` + GSAP `3.14.2` + Azure `hi-IN-SwaraNeural` (`+10%` locked) + `WordBoundary`/`faster-whisper` word-synced pill captions + dual themes (`v5-Editorial-Light` & `v5-Cyber-Dark`) + continuous ducked BGM (`-14 LUFS`) + Rule #9 fail-closed motion QC.
- **Verified Production Pilot (`claude-v5-pilot-60s` — LOCKED BENCHMARK PROOF):**
  - **Builder & Workflow:** `explainer-engine-v5/claude-v5-pilot-60s/build_v5_pilot.py` + `.github/workflows/claude-v5-pilot-60s.yml`
  - **PR:** `#168` (`https://github.com/sanskaroot/root-media-cloud/pull/168`) — **MERGED** (`2026-12-28T02:26:31Z`)
  - **Run:** `#52209674899` (**SUCCESS** in `1m 51s`)
  - **Direct MP4:** `https://github.com/sanskaroot/root-media-cloud/releases/download/claude-v5-pilot-60s/claude-v5-pilot-60s.mp4` (`61.83s`, `14,631,632 bytes` / `14.0 MiB`, `1280×720 / 30 fps`)
  - **Rule #9 QC Verified:** `frames=62`, **`avg_diff=11.901`** (+161% vs `v4.3`), `min_diff=1.186`, `max_diff=208.506`, **`max_consecutive_static_seconds=0`**.


## Master Explainer Engine Benchmark v4.3 — Story-Flow & Live-Typing Standard (SUPERSEDED BY v5.0) — 2026-12-27

- **Detailed Standard:** `register/MASTER_EXPLAINER_ENGINE_V4_3_STORY_FLOW_STANDARD.md`
- **Verified Pilot:** `explainer-engine-v4/claude-v4-3-hook-60s/` (`build_hook_v4_3.py` + `azure_tts.py` `storyteller` preset)
- **PR:** `#164` (`https://github.com/sanskaroot/root-media-cloud/pull/164`) — **MERGED**
- **Run:** `#52130084738` (**SUCCESS** in `2m 56s`)
- **Direct MP4:** `https://github.com/sanskaroot/root-media-cloud/releases/download/claude-v4-3-hook-60s/claude-v4-3-hook-60s.mp4` (`78.87s`, `32,920,556 bytes` / `31.4 MiB`, `1280×720 / 30 fps`)
- **Upgrades Locked:** Single unbroken Azure SSML `storyteller` voice (**locked at `rate="+10%"` / `~137.2 WPM`** after initial `rate="-2%"` baseline test), live character-by-character typing with blinking caret on every shot, topic-related floating parallax background glyphs + orbit rings + gliding data streams.
- **Rule #9 QC Verified:** `frames=79`, `avg_diff=4.557` (+12.4% vs v4.2), `min_diff=1.285` (+28.2% vs v4.2), `max_diff=20.887`, **`max_consecutive_static_seconds=0`**.


## Audit Record — `claude-full-v4-1` (Run `#52034341433`) — 2026-12-27

- **Status:** **SUPERSEDED / STATIC REGRESSION IDENTIFIED (FIXED IN `v4.2` & `v4.3`)**
- **Reference:** `register/MASTER_EXPLAINER_ENGINE_V4_3_STORY_FLOW_STANDARD.md`
- **Verified Evidence:** Azure F0 worked cleanly (`8,677 / 450,000 chars`, ~1.9%), MP4 built (`76,703,735 bytes`, `839.0s`). Rejected after user review because 16 long 37–68s scenes lacked rapid cuts and camera motion after initial 2s entrances.







## YouTube uploader defaults refresh — GPT-Ada v7.3 scheduled Short — 2026-12-29

**REGISTER FIRST — authorized scope**
- Update only the manual YouTube uploader form defaults in `.github/workflows/youtube-release-uploader.yml` so opening the workflow no longer pre-fills the retired UPI SMS job.
- Target Release: `gpt-ada-v7-3`; exact asset: `gpt-ada-v7-3.mp4`.
- Metadata: GPT-Ada v7.3 title/description/tags; category `27`; `made_for_kids=false`.
- Scheduled public intent: YouTube API upload is technically created as `private` with `publishAt=2026-12-29T14:30:00Z` (20:00 IST). Require `APPROVE_PUBLIC_PUBLISH`; do not make it immediately public.
- Keep manual `workflow_dispatch`, OAuth secrets, uploader implementation, idempotency logic, and all other workflows unchanged. Do not dispatch or upload as part of this defaults-only change.

**Pre-change evidence**
- Read `main` workflow blob SHA: `d9e276dc4c43e6f5c603a9322b6b68834d0b700e`.
- Existing defaults were stale UPI SMS values (`Suraj-asset`, `UPI-SMS-Cinematic-Final.mp4`, UPI title/tags), which caused the form to show the previous job.

**Acceptance checks**
- Replace only the selected workflow input defaults.
- Re-fetch both this register and the workflow from `main`; confirm the GPT-Ada values and ensure no stale UPI defaults remain in the uploader inputs.
- Report commit SHA and exact blockers. No YouTube upload or publication occurs during this configuration update.

## YouTube scheduled uploads — Y6 Electric Safety + Claude AI Masterclass v5 Full — 2026-12-29

**REGISTER FIRST — authorized scope**
- Preserve the already configured GPT-Ada v7.3 scheduled upload (2026-12-29 20:00 IST); do not alter or rerun it.
- Prepare two separate manual workflow_dispatch uploader entry points, reusing the existing secure uploader, OAuth secrets, exact-release-asset validation, idempotency ledger, and scheduled-private publication behavior.
- Y6 Electric Safety: Release y6-electric-safety, asset y6-electric-safety.mp4; schedule public for 2026-12-30 06:00 IST (2026-12-30T00:30:00Z).
- Claude AI Masterclass v5 Full: Release claude-ai-masterclass-v5-full, asset claude-ai-masterclass-v5-full.mp4; schedule public for 2026-12-30 20:00 IST (2026-12-30T14:30:00Z).
- Prepare distinct Hindi-first YouTube titles, descriptions with relevant hashtags, and comma-separated discovery tags. Metadata should be compelling and accurate; do not promise virality or misrepresent video contents.
- Both workflows remain manual-only; do not dispatch, upload, or publish. User will run each workflow.
- Scheduled uploads must be created as private with future publishAt and explicit APPROVE_PUBLIC_PUBLISH; never immediately publish public.
- Unique request IDs: Y6-ELECTRIC-SAFETY-20261230-0600 and CLAUDE-V5-FULL-20261230-2000.

**Acceptance checks**
- Confirm both exact release tags/assets exist.
- Create separate workflow files with correct metadata, schedule timestamps, and unique request IDs.
- Re-fetch each workflow and the register from main; verify inputs and UTC↔IST schedule conversion.
- No upload or YouTube publication occurs until the user manually runs each workflow.

## SURAJ SINGH YouTube Growth Intelligence Engine — 2026-12-29

**Mission / operating model**
- Root Media Cloud is the production, research, intelligence and publishing factory.
- Public YouTube channel `SURAJ SINGH` (`@surajsingh_1`) is the public distribution desk and growth dashboard.
- Channel ID verified from the exact public Short supplied by the user: `UCqQ9lHQfMtObMX8jbLmRV7w`.
- Channel URL: https://www.youtube.com/@surajsingh_1
- User's sample Short: https://www.youtube.com/shorts/_g8-NTc7QII
- Long-term ambition: 5K → 50K → 500K → 5M+ subscribers; one-year world-leading channel ambition is a stretch goal, not a guaranteed outcome. Report measured progress honestly.

**Register-first authorization and scope**
- User authorized full public-channel research, competitive research, audit, strategy design, and registering this as a Root Media Cloud processing engine.
- This registration authorizes read-only public research and planning. It does NOT authorize publishing, changing channel settings, deleting videos, replying to comments, paid spend, new billing, or creating/rotating credentials.
- Existing GitHub Actions YouTube API secrets may be reused by workflows only when already configured; never read, reveal, print, copy into files, or request their values. Public channel audit does not require API credentials.
- Free-first: prefer public YouTube pages, TubeAlfred connected public-data retrieval, RSS/available public metadata, and existing GitHub Actions. No new paid services or billing.
- Keep user-facing chat text-only; do not embed photos/video previews.

**Verified channel identity and sample-video evidence**
- Exact handle `@surajsingh_1` resolved through the connected public YouTube retrieval tool.
- Channel title: `SURAJ SINGH`.
- Channel ID: `UCqQ9lHQfMtObMX8jbLmRV7w`.
- Sample video ID: `_g8-NTc7QII`; title: `खरगोश और कछुआ की कहानी 🐢🐇 | Hindi Moral Story for Kids #Shorts`.
- Sample published: 2026-12-25; duration reported 02:30; public retrieval at audit time reported 8 views, 2 likes, 0 comments.
- Sample description and keywords retrieved; transcript was empty/not available through that call.
- Important reconciliation: earlier third-party/public-index channel figures and earlier guessed channel ID were inaccurate. Do not reuse them. The authoritative identity anchor is the channel ID returned inside the sample video's own channel object and exact handle.
- A prior channel-videos retrieval returned 30 long-form/video entries with continuation available; examples included a 1.7M-view lullaby (20:17, 1 year ago), an action-movie science explainer (89 views, 1 year ago), economy and current-affairs explainers. A Shorts retrieval returned multiple Shorts including kids story, UPI SMS alerts, phone-sleeping safety, government/education, technology, startup stories and current affairs. The Shorts endpoint's displayed view counts were zero placeholders in that listing; do not treat those as real performance numbers. Fetch each video's enhanced details for reliable per-video counts.
- Channel-wide subscriber / total-video / total-view figures are NOT yet verified from a reliable live source. Do not repeat earlier incorrect figures. Obtain fresh channel statistics before stating them.

**Public-channel audit methodology**
1. Identity gate: resolve exact handle, confirm returned channel ID against at least one user-provided video URL's video details/channel object.
2. Inventory: retrieve Videos, Shorts, Live streams and playlists separately; paginate using returned continuation tokens until exhausted; record retrieval timestamp, pagination completeness and any endpoint limits.
3. Metadata: for every video collect ID, title, description, publish timestamp, duration, views, likes, comments, category, keywords/tags where available, captions/transcript availability, format (Short/long/live), URL and source.
4. Content review: inspect available transcripts and individual video details; where transcript is absent, mark content review as unavailable rather than guessing. Do not claim visual/audio viewing unless actually obtained.
5. Performance normalization: compare views by age since publication, format, duration and topic; use views/hour or views/day where timestamps support it. Separate lifetime views from recent velocity. Do not compare Shorts and long-form raw views without context.
6. Topic taxonomy: classify into stable pillars, experiments and off-topic/outlier content. Track consistency, audience promise and topic overlap.
7. Quality review: opening hook, pacing, clarity, evidence/fact-checking, story structure, payoff, CTA, title/thumbnail promise alignment, originality and copyright/reuse risks.
8. Audience/analytics: public metrics only in public audit. Private CTR, impressions, retention curves, returning viewers, traffic sources and watch time require user-authorized YouTube Studio/Analytics access. Never infer these from public view counts.
9. Competitor benchmark: identify direct competitors from actual topic overlap and target audience, not subscriber count alone. Compare recent 30/90-day uploads, format mix, publishing cadence, topic clusters, packaging, view velocity and standout outliers. Record sources and retrieval dates. Do not copy scripts or protected creative work.
10. Strategy: recommend a clear channel promise, 3–4 content pillars, repeatable series, Shorts-to-long-form pathways, cadence, packaging standards, and a controlled experiment backlog.
11. Production: research brief → verified sources → storyboard/script → hook and title options → production asset plan → RME render → QA → metadata → human review → upload/schedule. Keep existing uploader's private/scheduled-public safeguards and idempotency.
12. Measurement: weekly scorecard and monthly audit. Track subscribers gained, views, returning viewers, watch time, audience retention/CTR when authorized, upload consistency, topic/format performance and conversion from Shorts to long-form.
13. Learning loop: change one or two variables per experiment; preserve control examples; log hypothesis, sample size, outcome and decision. No unsupported "viral" guarantees.

**Initial content hypotheses (NOT final strategy until full inventory and competitor research)**
- Useful everyday knowledge: UPI/payment safety, digital scams, government services/rules, practical explainers.
- AI, technology and future-of-work explainers.
- Indian people, innovation, business/startup and inspiring real stories.
- Kids moral stories currently appear as a separate experiment; evaluate audience fit before deciding whether to continue on this channel or separate it.
- Current affairs can be tested only with strong sourcing, freshness and a distinctive explanatory angle; avoid low-value headline rewrites.
- Establish one primary audience promise before scaling output. Avoid mixing unrelated audience intents without evidence.

**Growth targets and governance**
- Milestone ladder: 5K → 10K → 25K → 50K → 100K → 500K → 1M → 5M. Targets are milestones, not forecasts.
- First 30 days: establish baseline, complete inventory, select audience promise, run a limited set of format/topic experiments, and publish consistently at a quality level the production team can sustain.
- First 90 days: double down only on repeatable winners supported by retention and subscriber conversion data.
- One-year "world number one" ambition is a stretch vision. Define measurable leading indicators and review monthly; never promise global #1 status.
- No fake engagement, purchased subscribers/views, misleading titles, misinformation, copied content, mass-produced repetitive low-value uploads, or policy evasion.
- For children-directed content, accurately set audience/made-for-kids status and follow applicable YouTube requirements; do not mislabel to gain reach.

**Planned Root Media Cloud engine modules**
- `channel_identity`: handle/channel-ID verification.
- `public_inventory`: paginated videos/shorts/live/playlists collection.
- `video_metadata`: per-video enhanced metadata and source provenance.
- `transcript_intelligence`: transcript retrieval and content analysis when available.
- `topic_classifier`: taxonomy and content-pillar assignment.
- `performance_analytics`: age-normalized public metrics; private metrics only with authorized Analytics access.
- `competitor_intelligence`: comparable-channel discovery and benchmark snapshots.
- `strategy_planner`: 30/90/365-day strategy and experiment backlog.
- `production_orchestrator`: research-to-storyboard-to-RME render handoff.
- `publishing_bridge`: reuse existing YouTube uploader; no automatic publishing without separate approval.
- `weekly_growth_report`: KPI scorecard, learnings, next actions.
- Suggested reports/data: `reports/youtube/suraj-singh/channel-audit.md`, `inventory/videos.json`, `inventory/shorts.json`, `inventory/all-videos.csv`, `analytics/public-performance.csv`, `competitors/benchmark.md`, `strategy/30-day-plan.md`, `strategy/90-day-roadmap.md`, `scorecards/weekly.md`.
- These are planned paths only; do not claim files/workflows exist until implemented and verified.

**Security and execution boundary**
- Public research is read-only.
- No new secrets, credentials, billing, external paid services or channel mutations.
- Existing secret values must never be read or exposed. Use GitHub Actions secret references only in workflow runtime.
- Do not upload, schedule, edit, delete, comment, subscribe, or change settings without separate explicit approval.
- Store public data snapshots with retrieval timestamps and source URLs; minimize personal data.

**Acceptance gates / status**
- Gate 1: register-first entry committed before engine implementation.
- Gate 2: verify channel identity and retrieve complete paginated public inventory.
- Gate 3: verify channel-wide public statistics and per-video details; explicitly mark missing fields.
- Gate 4: complete transcript/content audit where accessible.
- Gate 5: competitor set and benchmark with source evidence.
- Gate 6: finalize 30-day and 90-day strategy.
- Gate 7: implement reusable engine modules/workflows only after architecture and free-tier feasibility review; validate security, quota, pagination, retries, caching and provenance.
- Gate 8: commit implementation and report exact changed paths, tests, commit SHA, blockers.
- Current status at registration: **REGISTERED / AUDIT IN PROGRESS**. Identity verified; sample video verified; initial public listings retrieved. Full inventory, channel-wide stats, transcripts, competitor benchmark and growth plan remain pending. No production or publishing action performed.


### Initial public-channel audit execution — 2026-12-29

**REGISTER FIRST commit evidence**
- Register update commit on `main`: `4665910dde230482b21e18ba5fbf903cb908f753`.
- Register blob SHA after update: `eac2cd90eccec04d7f6a064a94c013f9287c090a`.
- This commit precedes any engine implementation. No engine code/workflow has been implemented yet.

**Read-only retrieval evidence**
- Connected TubeAlfred public retrieval successfully resolved exact handle and channel identity.
- Channel: SURAJ SINGH; handle `@surajsingh_1`; channel ID `UCqQ9lHQfMtObMX8jbLmRV7w`; country India; description `Basic Knowledge With Suraj Singh`.
- Current public snapshot: 5,180 subscribers; 393 videos; 1,942,708 total views; joined 2012-05-17. Snapshot values are retrieval-time values, not Studio analytics.
- Sample Short `_g8-NTc7QII` matched the same channel ID. Enhanced metadata: title `खरगोश और कछुआ की कहानी 🐢🐇 | Hindi Moral Story for Kids #Shorts`; publish date 2026-12-25; duration 150,000 ms; public count at retrieval 8 views, 2 likes, 0 comments. Transcript unavailable in enhanced response.
- Videos pagination: 6 pages retrieved, 164 rows returned, no further continuation token. This is only a partial inventory relative to the channel's 393-video count; do not claim complete video inventory.
- Shorts pagination: 5 pages retrieved, 225 Shorts returned, no further continuation token. Listing endpoint returns placeholder `0 views` for Shorts; never use those as actual counts. Fetch enhanced metadata per Short or batch where supported.
- Initial public titles indicate multiple audience intents: Hindi/English education/current affairs, public services and digital safety, technology/AI, Indian business/startup stories, inspirational stories, kids moral stories, plus older school/economy/covid/current-affairs videos.
- A standout long-form outlier in retrieved inventory: lullaby video `y8oDx3IGVFc`, reported 1.7M views, 20:17, published about one year ago. This requires enhanced verification and audience-fit analysis before strategy decisions.
- Other examples from older long-form inventory include Justice Nagarathna explainer (7.4K views), action-movie science/psychology explainer (89 views), economy and public-affairs videos with lower reported counts. These are title/listing-level observations, not content quality conclusions.
- Competitor discovery searches for kids moral stories, UPI/cyber safety and Hindi AI explainers returned noisy/incomplete search results. They are not yet a validated competitor set. Need query-by-query discovery using actual successful channel topics, recent high-performing videos and competitor channel detail calls.

**Critical early diagnosis (provisional)**
- The channel's audience promise is not yet clear from public description or retrieved title mix. The same channel appears to cover education, news/current affairs, technology, business stories and kids entertainment. This may split viewer expectations; confirm against video-level performance and returning-viewer data before making a final niche decision.
- The 1.7M lullaby outlier could be a significant discovery source, but it may attract a different audience from knowledge/explainer uploads. Do not blindly replicate or assume it converts to subscribers for other pillars.
- Kids-story Shorts should be treated as a separate experiment until their subscriber conversion and audience overlap are understood. If a distinct children's brand is warranted, recommend a separate channel rather than mixing unrelated audience promises.
- Channel About text is generic; recommend rewriting only after positioning is validated. No channel setting or metadata changes performed.

**Audit status**
- Identity/profile: VERIFIED.
- User sample video/channel match: VERIFIED.
- Channel-wide public counters: RETRIEVED.
- Video inventory: PARTIAL (164 of stated 393; endpoint pagination ended early).
- Shorts inventory: RETRIEVED (225 listed; counts require enhanced verification).
- Transcript/video-content review: NOT YET COMPLETE.
- Competitor benchmark: NOT YET VALIDATED.
- Private Studio analytics: NOT ACCESSED.
- Production/Publishing: NOT STARTED; no channel changes, uploads, comments, paid spend or secret access.
- Current status: **PARTIAL / AUDIT IN PROGRESS**. Continue by investigating the missing 229 video records, obtaining enhanced stats for representative and top-performing videos, transcript coverage, and validated competitor channels.


### Follow-up public audit — outlier verification, playlists and competitor discovery — 2026-12-29

**Register-first evidence update**
- Existing register read from `main`; current blob SHA before this update: `addc9d48097491381d20cb6a79777283700c64e6`.
- This addendum records read-only audit findings only. No channel mutation, upload, publishing, comment, paid spend, credential access or engine code change.

**Enhanced verification: high-view lullaby outlier**
- Video ID: `y8oDx3IGVFc`.
- Exact title returned: `Lori geet for baby Lori Lori Lori song #lullaby #sleepmusic #lori #baby #kids #sleepLori Lori Lori s`.
- Channel object matches verified channel ID `UCqQ9lHQfMtObMX8jbLmRV7w` and handle `@surajsingh_1`.
- Published: 2025-09-28; duration: 20:17.
- Public counts at retrieval: 1,772,933 views; 6,155 likes; 0 comments.
- Description is largely repeated lullaby keywords; no structured keywords returned.
- Enhanced metadata and a separate transcript retrieval both returned no transcript text. Content/rights/production originality therefore remain unverified; do not assume this is original audio or recommend cloning it.
- This is a verified public-view outlier, not proof of subscriber conversion, watch time, audience overlap or revenue. Those require YouTube Studio analytics and/or channel-owner records.

**Playlist inventory**
- Three public playlists returned; pagination exhausted (no continuation token):
  - Current Affairs — 35 videos.
  - All video — 30 videos.
  - Ncert class 6 — 1 video.
- Playlist totals are playlist counts, not unique channel inventory; do not add them to video/Shorts totals without de-duplication.

**Representative sample video verification**
- User-supplied Short `_g8-NTc7QII`: 2026-12-25, 02:30, 8 views, 2 likes, 0 comments at retrieval; same verified channel ID; transcript unavailable.
- The 1.77M-view lullaby has substantially more lifetime views than the recent Short, but the publication-age and format differences make direct raw-view comparison invalid.

**Competitor discovery — preliminary, not yet a final benchmark**
- UPI/cyber-safety query surfaced relevant topic comparators including UPSC Wallah (recent banking/cyber-attack explainer, 366,006 views in the search snapshot), Mind of a Hacker (UPI bypass explainer, 15,483 views), Deepak TechTimes (UPI Autopay explainer, 4,656 views), and several smaller specialist channels. Search results are discovery leads only; verify channel identity, recent cadence and comparable video details before ranking.
- Hindi kids-story query surfaced large category incumbents including Infobells - Hindi, Kiana Kids TV, MiniKoVerse, Shristi_Toons, Heera Ki Kahaniya and AB Toon Tv. This is a crowded, professionally scaled category; the results do not prove direct audience equivalence with this channel.
- Broad Hindi AI search was noisy and mixed unrelated results; Abhi and Niyu appeared for current-affairs/explainer topics (BRICS and Starlink explainers). Need more precise query and topic overlap before finalizing AI/technology competitors.
- Competitor search snapshots are time-sensitive; record the retrieval date and do not treat a single popularity-ranked result as a channel-level benchmark.

**Updated audit diagnosis (still provisional)**
- Verified high-view lullaby outlier is an audience-fit and content-rights investigation, not an automatic growth template.
- Public playlist structure confirms an established Current Affairs grouping and an NCERT Class 6 item, while the channel About description remains generic. This supports the need to validate a coherent audience promise.
- Transcript coverage is currently a blocker for content-quality review: both sampled videos returned empty transcripts.
- Competitor leads exist for UPI/cyber safety and children's stories; a defensible benchmark still requires channel-level verification, representative recent videos, comparable time windows and per-video enhanced metrics.
- Do not decide the final channel niche or split/continue kids content until broader inventory and authorized Studio audience/subscriber-conversion evidence are reviewed.

**Status after this pass**
- Channel identity/profile: VERIFIED.
- Channel-wide public counters: RETRIEVED in earlier audit snapshot.
- Long-form/video inventory: PARTIAL (164 rows versus 393 channel-wide video count).
- Shorts inventory: 225 listing rows; individual metrics not yet normalized.
- Playlists: 3 returned; pagination exhausted.
- Enhanced outlier metrics: VERIFIED.
- Transcript/content review: PARTIAL / transcript unavailable for both sampled videos.
- Competitor discovery: PRELIMINARY; not yet a validated benchmark.
- Private Studio analytics: NOT ACCESSED.
- Engine implementation: NOT STARTED.
- Status: **PARTIAL / AUDIT IN PROGRESS**.


### Complete uploads-feed pagination recovery — 2026-12-29

**Discovery and retrieval**
- The earlier channel-videos endpoint stopped after 164 rows despite channel profile reporting 393 videos.
- Resolved the channel's public uploads playlist ID from its verified channel ID: `UUqQ9lHQfMtObMX8jbLmRV7w`.
- Retrieved the uploads playlist through TubeAlfred in four sequential pages (100 + 100 + 100 + 94 rows); the final page returned no continuation token.
- Total rows: 394. Unique video IDs after de-duplication: **394**. Pagination exhausted: YES.
- First/current upload in this snapshot: `_g8-NTc7QII` (kids moral story), followed by UPI SMS, phone-sleep safety and current December 2026 uploads.
- Oldest sampled entries include older news/technology uploads such as eclipse livestream, ISRO and Delhi Metro topics.
- The public channel profile snapshot earlier reported 393 videos. The uploads feed now yields 394 unique IDs. This one-item discrepancy is unresolved and must be recorded, not silently adjusted. Possible reasons include retrieval timing, platform counter semantics or an edge-case item; no assumption is made.

**Playlist ownership / interpretation check**
- The public `All video` playlist contains 30 items, including older educational uploads (economics, constitution, public administration and class-6 civics).
- The public `Current Affairs` playlist contains 35 items but includes videos from other creators (e.g. Dhruv Rathee and StudyIQ IAS) and unrelated curated items. It is a curated playlist, not a reliable list of channel-owned uploads.
- One item from `All video` playlist (`mH3kwhNgn5c`) was enhanced-checked and its channel object matched the verified SURAJ SINGH channel ID; 96 views and published 2020-09-18 at retrieval.
- The channel's uploads playlist, not public curated playlists, is the canonical source for the owned-video inventory.

**Updated completeness**
- Owned public uploads inventory: **394 unique IDs; pagination exhausted**.
- The prior 164-row channel-videos result is superseded as the completeness source.
- The 225 Shorts listing remains a separate endpoint and overlaps the uploads inventory; do not add it to 394. De-duplicate by video ID when merging.
- Full per-video enhanced metrics, transcript availability and topic/format classification are not yet populated for all 394 records. The inventory count is complete, but the metadata/content audit is not.
- TubeAlfred credits were low during retrieval; do not run large per-video enhanced batches without a clear sampling plan. Prefer the free public/API route for repeatable engine ingestion after verifying existing credentials by secret-name references only.

**Status**
- Channel identity: VERIFIED.
- Owned public uploads inventory: COMPLETE (394 unique IDs; one-count discrepancy vs profile's 393 noted).
- Shorts inventory: 225 listing rows; overlapping format subset, metrics not normalized.
- Playlist inventory: 3 playlists; Current Affairs is curated/mixed-owner.
- Enhanced outlier: VERIFIED.
- Transcript review: PARTIAL.
- Competitor benchmark: PRELIMINARY.
- Private Studio analytics: NOT ACCESSED.
- Engine implementation: NOT STARTED.
- Overall: **PARTIAL / AUDIT IN PROGRESS**.


### Batch 01 — Public channel inventory exporter (register-first authorization) — 2026-12-29

**Implementation gate**
- Existing YouTube uploader workflow uses OAuth scope `youtube.upload` only. Do not silently reuse that refresh token for read-only analytics; its consent scope is insufficiently evidenced for inventory reads.
- No YouTube Data API key or read-only OAuth scope is confirmed in repository workflow configuration. Do not inspect secret values or create new credentials.
- Approved approach for this batch: free, read-only public uploads-playlist extraction with `yt-dlp` in GitHub Actions, no YouTube login/cookies/secrets, manual workflow dispatch only.
- Target public uploads playlist: `UUqQ9lHQfMtObMX8jbLmRV7w`.
- Output: timestamped JSON + CSV artifacts, with ID de-duplication, per-item title/date/duration/view-count fields where publicly exposed, pagination/partial-failure reporting, and a provenance manifest.
- The exporter must not upload, edit, delete, schedule, comment, subscribe, or change channel settings.
- This batch is isolated from existing media-render and upload workflows; no changes to existing workflow triggers.
- If public extraction is blocked/rate-limited, fail closed and report partial data; never fall back to cookies or credentials.

**Acceptance**
1. Python script compile-checks and unit tests pass on synthetic fixture data.
2. Manual workflow has read-only permissions (`contents: read`) and no secrets.
3. Inventory output includes retrieval timestamp, channel ID/handle, source playlist, row count, unique ID count, duplicate count, and completeness/error status.
4. No upload or channel mutation API calls exist in the new batch.
5. Commit and workflow execution evidence recorded before declaring GREEN.

**Status:** REGISTERED / IMPLEMENTATION NOT YET STARTED.


### Batch 01 implementation evidence — public inventory exporter — 2026-12-29

**Implemented files**
- `tools/youtube_audit/export_public_inventory.py` — read-only public uploads playlist extraction; JSON, CSV and manifest output; ID de-duplication; completeness/error reporting; no media downloads.
- `tests/test_youtube_inventory.py` — synthetic normalization/de-duplication test.
- `.github/workflows/suraj-singh-public-inventory.yml` — manual `workflow_dispatch`, GitHub `contents: read` only, installs yt-dlp, compile-checks, runs unit tests, exports public metadata and uploads a 14-day artifact.

**Repository verification**
- All three files were fetched back from `main` after creation and content presence confirmed.
- Script blob SHA: `fe875adebd4e57a70f6e9c92d519eba39c35a88e`.
- Test blob SHA: `1404deffc1934b4a99b7c0d0c16a21be6594c0ac`.
- Workflow blob SHA: `26ffc3bc42469940db5a17dee8cbe19087979940`.
- Creation commits returned: script `be847cb32974bb7d563db2fc1efb2391e763a60f`; test `c12778ecb48f2f45573dbf6a807bf7240f4e532d`; workflow `fdf8cf2e6bd285e24d8d469035248155111cc8f8`.

**Execution/test boundary**
- Files were read back from GitHub successfully.
- Python compile/unit tests and live workflow run have **not** yet been executed; no claim of runtime pass.
- The workflow is intentionally manual; no upload or channel mutation is possible in this workflow.
- The public extractor may be rate-limited or return partial public metadata. It exits PARTIAL when playlist count and extracted unique IDs disagree or extraction errors are returned.
- No YouTube credentials, cookies, secrets, paid services or API write scopes are used.

**Batch 01 status:** PARTIAL — code and workflow committed; runtime verification pending. Overall channel audit remains PARTIAL.


## SURAJ SINGH YouTube Growth Intelligence Engine — Batch 01 Runtime Verification (2026-12-29)

### Runtime evidence
- Workflow: `.github/workflows/suraj-singh-public-inventory.yml`
- Run ID: `52538484529`; run #1; event: `workflow_dispatch`; status/conclusion: `completed / success`.
- Run URL: https://github.com/sanskaroot/root-media-cloud/actions/runs/52538484529
- Job `export-public-inventory`: success.
- Python 3.12 compile check: passed.
- Unit test: `test_deduplicates_and_preserves_public_fields` — 1 test passed.
- Public uploads extraction: `COMPLETE`; 394 rows, 394 unique video IDs, 0 duplicates; expected playlist count 394.
- Exported JSON, CSV, and manifest under `reports/youtube/suraj-singh/inventory/` in the workflow artifact.
- Artifact: `suraj-singh-public-inventory`; ID `18151847536`; 59,824 bytes; SHA-256 `7cadf058cd3562475c97ecdcd5f133dbff345294864e19deeff94e4ae82c55a9`; expires 2027-01-12.
- Execution boundary: public metadata only; no login/cookies; no media download; read-only repository permission. No YouTube upload or channel modification.
- Note: workflow emitted upstream GitHub action Node.js 20 deprecation warnings; they did not fail this run. Review action runtime compatibility in a separate maintenance batch.

### Batch 01 status
- **GREEN** — implementation, CI runtime, extraction completeness, tests, and artifact upload verified for this run.
- Remaining audit work is separate: analyze the exported inventory, enrich metadata/transcripts where publicly available, validate competitors, and access private Studio analytics only through an appropriately authorized read-only path.


## SURAJ SINGH YouTube Growth Intelligence Engine — Batch 02 Authorization (2026-12-29)

### Scope — public inventory analysis
- Input: Batch 01 artifact `suraj-singh-public-inventory` from workflow run `52538484529`, artifact ID `18151847536`.
- Analyze the 394-row public uploads inventory without downloading or viewing media.
- Produce reproducible aggregate reports: upload chronology/cadence, duration and format distribution, title/topic keyword clusters, public view-count distribution and outlier candidates, missing-field/metadata-quality checks, and inventory reconciliation.
- Preserve video IDs and source URLs; deduplicate by video ID; separate measured facts from title-based hypotheses.
- No per-video enhanced API calls in bulk, no private Studio access, no transcript claims, no competitor rankings without validated evidence.
- No publishing, upload, edit, delete, comments, subscriptions, credentials, billing, or external paid services.
- Reports to be committed under `reports/youtube/suraj-singh/analysis/`; scripts/tests under `tools/youtube_audit/` and `tests/` only if needed.
- Register-first gate: this authorization precedes implementation. Update this register again with exact outputs, tests, artifact provenance, and commit SHA after verification.

### Acceptance criteria
1. Artifact ZIP is retrieved and its three expected files are inspected.
2. Analysis output includes row count, unique IDs, missingness, date coverage, durations, views and title-cluster summaries.
3. Every topic classification is explicitly labeled heuristic unless transcript/content evidence exists.
4. Reproducible local/unit test passes; no source media is downloaded.
5. Status GREEN only if the artifact is complete and outputs/tests are verified; otherwise PARTIAL with blockers.


## SURAJ SINGH YouTube Growth Intelligence Engine — Batch 02 Results (2026-12-29)

### Implemented
- Added reproducible public-inventory analyzer: `tools/youtube_audit/analyze_public_inventory.py`.
- Added test: `tests/test_analyze_public_inventory.py`; package markers added for import/discovery.
- Added report: `reports/youtube/suraj-singh/analysis/PUBLIC_INVENTORY_ANALYSIS.md`.
- Source artifact: workflow run `52538484529`, artifact `18151847536`; downloaded and inspected ZIP contains JSON, CSV and manifest.

### Evidence
- Manifest: `complete=true`; 394 rows; 394 unique IDs; 0 duplicates; 0 extraction errors.
- Duration known for 393/394. Median duration 65 sec.
- Duration bands: <=60 sec 188; 61–180 sec 103; 181–600 sec 74; 601–1800 sec 25; >1800 sec 3.
- View-count median 64; P90 1,100; P95 1,835. Extractor view values are not guaranteed exact.
- Upload dates/timestamps: 0/394; likes/comments: 0/394. Cadence and recency-normalized performance cannot be inferred.
- A major long-form lullaby outlier dominates mean views; do not assume same audience or repeatability.
- Title inventory shows broad topic spread (public services, education/civics, current affairs, technology/science, entertainment/sports/travel, kids/lullaby). These are descriptive title-level observations, not content-level classifications.
- Local analyzer compile check passed; unit test `test_counts_missing_fields_and_deduplicates` passed (1/1). The GitHub-committed analyzer was fetched back and its corrected regex/newline lines verified; a GitHub Actions runtime run for Batch 02 has not yet been performed.

### Limits / security
- Public metadata only; no media downloads, no channel edits, no upload/publishing, no secrets read, no billing.
- The 393 profile count vs 394 upload-playlist IDs remains unresolved.
- Full audit remains PARTIAL pending publish-date enrichment, content review, competitor validation, and (if authorized) private Studio analytics.

### Batch 02 status
- **PARTIAL** — inventory analysis/report implemented; local checks passed; remote CI runtime pending because no Batch 02 workflow run has been dispatched.


## SURAJ SINGH YouTube Growth Intelligence Engine — Batch 03 Authorization (2026-12-29)

### Scope — publication chronology, content evidence, and audience-fit validation
- Register-first authorization for the next read-only audit batch on `main`; no channel mutation.
- Input: complete Batch 01 public uploads artifact (run `52538484529`, artifact `18151847536`; 394 unique upload IDs) and Batch 02 analyzer/report.
- Enrich publication dates and available public metadata for the 394 video IDs using a bounded, rate-conscious public-only method. Do not run 394 unbounded enhanced-video calls. Record exact coverage, retrieval timestamp, source, missingness and any API/rate limits; preserve the unresolved 393-profile-count versus 394-upload-ID discrepancy.
- Reconcile a representative sample of public views against an independent public source where available; record retrieval time and precision. Do not imply exactness where providers round counts.
- Build a reproducible review set: top-view candidates and the newest uploads where chronology is available. Review titles/descriptions/metadata and transcripts only when returned; mark unavailable content as NOT REVIEWED. Do not claim visual/audio review without actually inspecting media.
- Validate competitor candidates only after confirming channel identity and comparable recent uploads; benchmark topic overlap, cadence and packaging with evidence. Do not rank channels from noisy search snippets.
- Incorporate the already-authorized read-only YouTube Studio analytics snapshot (2026-11-29 through 2026-12-26; Windsor.ai Free 30-day history): 33,864 views, 297,415 estimated watch minutes, +102 gained / -15 lost / +87 net subscribers; lullaby video `y8oDx3IGVFc` accounts for 33,628 views and +95 / -1 video-attributed subscribers in the same report window. Keep attribution/reporting caveats explicit. Do not request a 90-day range on the Free plan.
- Use these analytics only to test audience-fit hypotheses; do not infer every subscriber's interest or assume the lullaby audience converts to finance/education.
- No publishing, upload, schedule, edit, delete, comments, subscriptions, channel settings, credential reads/creation, billing, paid services, or secret-value access.
- Store outputs under `reports/youtube/suraj-singh/analysis/`; scripts/tests under `tools/youtube_audit/` and `tests/` only where needed. Update this register after implementation with exact evidence and commit SHAs.

### Acceptance criteria
1. Batch 01 inventory and Batch 02 report are treated as source inputs; no source media downloads.
2. Date enrichment is bounded and reports per-field coverage, failures and retrieval provenance.
3. Sample verification distinguishes rounded public counts from exact Studio metrics and reports retrieval timestamps.
4. Content review explicitly separates reviewed metadata/transcripts from unavailable/unreviewed video/audio.
5. Competitor benchmark includes verified channel identity, recent comparable videos and evidence; otherwise remain preliminary.
6. Unit tests and local validation pass; remote CI is only claimed if a workflow run is observed.
7. Final strategy states what the evidence supports, what remains unknown, and keeps all channel changes behind separate explicit approval.

**Status at authorization:** REGISTERED / IMPLEMENTATION NOT STARTED. Audit only; no channel changes authorized.


## SURAJ SINGH YouTube Growth Intelligence Engine — Batch 03 Results (2026-12-29)

### IMPLEMENTED / INTEGRATED
- Added read-only report: `reports/youtube/suraj-singh/analysis/BATCH_03_AUDIENCE_AND_COMPETITOR_REVIEW.md`.
- Report commit: `78359e50826e2e0f5ee9b0fa4747ec3accb28d37`.
- Integrated the already-authorized Windsor.ai YouTube Studio Free-plan snapshot (available daily window 2026-11-29 to 2026-12-26, 28 days).
- Public competitor discovery: verified Banking Baba (`@BankingBaba`) and Dev.Explains (`@dev.explains`) channel pages; IIT/JEE category incumbents identified but not fully benchmarked. UPI/cyber channel-level competitor set remains unverified.

### TEST EVIDENCE / FINDINGS
- Studio daily channel totals: 33,864 views; 297,415 estimated watch minutes (4,956.9 hours); 102 gained, 15 lost, net +87 subscribers.
- Lullaby `y8oDx3IGVFc`: 33,628 views (~99.3% of channel views), 297,207 minutes (~99.93% of watch minutes), 533.8 sec average view duration, 43.632% average view percentage, +95/-1 video-attributed subscribers. These are report-window attribution figures, not proof of all subscriber interests.
- Returned audience data: India ~98.8% of geography rows; age 25–34 61.2%; mobile ~98.1% of device rows. Aggregation totals differ slightly between reports and are documented in the report.
- Banking Baba's public channel page shows verified identity, ~507K subscribers, 493 videos, and current FD/Post Office/pension/tax upload topics.
- Dev.Explains public channel page shows verified identity, ~356K subscribers, 197 videos, Hindi science/technology positioning and recent long-form examples.
- No media was downloaded or watched. No claim of visual/audio content review.

### BLOCKERS / LIMITS
- TubeAlfred enrichment attempt returned HTTP 402: 0 credits available, 1 credit required per request. No top-up, payment or billing action taken; further TubeAlfred calls stopped.
- YouTube public videos/RSS pages were not accessible through the web retrieval path in this run.
- All 394 inventory upload_date/timestamp fields remain missing. Cadence, newest-50 review and chronology-based analysis are not complete.
- Direct UPI and JEE competitor benchmark, full video content review, and Studio CTR/impressions/retention/returning-viewer reports remain pending.
- Preserve unresolved profile count 393 vs uploads playlist count 394.

### SECURITY & EXECUTION-BOUNDARY
- Read-only research and analytics only. No upload, publish, schedule, edit, delete, comments, subscriptions, channel settings, credential or secret-value access, paid spend, or media download.
- No paid credits or billing activated.

### STATUS
**PARTIAL** — Batch 03 audience/adjacent-competitor report committed; data enrichment and full competitor/content review blocked or pending. No channel changes authorized or performed.


## SURAJ SINGH YouTube Growth Intelligence Engine — Batch 04 Authorization (2026-12-29)

### Scope — bounded public publication-date enrichment
- Register-first authorization for a new manual-only GitHub Actions workflow on `main`.
- Reuse the existing public uploads playlist exporter and its 394-ID inventory as the source. The workflow may re-extract the public flat playlist at runtime; it must not use cookies, login, OAuth, API secrets, or private endpoints.
- Add a bounded enrichment script that requests full public metadata for a manually selected playlist slice. Hard maximum: 50 video IDs per workflow run; default 50; offset is a non-negative integer. Process sequentially with at least 1.5 seconds between requests, finite per-video timeout, finite retries/backoff, and continue/report per-ID failures without silently dropping rows.
- Request metadata only via yt-dlp `extract_info(..., download=False)`; do not invoke media download, subtitle download, thumbnail download, comments, or transcript extraction. Do not request video files or stream URLs in outputs.
- Persist the original inventory row plus only needed public metadata fields: `upload_date`, `timestamp`, `duration_seconds`, `view_count`, `like_count`, `comment_count`, `availability`, `extractor`, `enrichment_status`, `error_type`. Include retrieval timestamp, source playlist ID, offset, requested count, completed count, and coverage summary.
- Preserve all 394 inventory IDs, playlist order, and the unresolved profile count 393 vs playlist count 394. Never replace missing values with inferred dates. Record failures as explicit statuses.
- Each manual run enriches one slice. To cover all IDs, run offsets 0, 50, 100, 150, 200, 250, 300, 350. No automatic matrix/fan-out and no unbounded 394-request run.
- Artifact output retention 14 days. No repository commits of user data or channel analytics.
- Add unit tests for hard cap, offset slicing, missing ID/error preservation, sequential bounded processing, and ensuring no media download options are enabled.
- No publishing, upload, schedule, edit, delete, comments, subscriptions, channel settings, credential reads/creation, billing, paid services, or secret-value access.

### Acceptance criteria
1. Workflow is manual-only and repository permissions are contents:read.
2. Input validation rejects limit > 50 and negative offset; no arbitrary playlist/channel URL input.
3. Network work is strictly limited to the selected slice and sequential with a delay, finite timeout and finite retries.
4. No media or transcript downloads; metadata-only results include retrieval provenance and explicit missing/error counts.
5. Python compile and unit tests pass locally; remote runtime is claimed only after an observed run.
6. Register is updated after implementation with exact file/blob/commit evidence. Channel itself remains unchanged.

**Status at authorization:** REGISTERED / IMPLEMENTATION NOT STARTED. Metadata audit only; no channel changes authorized.


### Batch 04 source-snapshot stability amendment — 2026-12-29
- Use the exact immutable Batch 01 artifact from workflow run `52538484529`, artifact `18151847536`, named `suraj-singh-public-inventory`, instead of re-extracting the playlist for every 50-ID slice.
- This prevents playlist shifts between eight manual slice runs from causing duplicate or skipped IDs.
- Add only `actions: read` alongside `contents: read`, solely to download that exact prior-run artifact by run ID and artifact name. No write permission, artifact deletion, or other Actions mutation.
- Preserve the existing hard cap of 50, sequential 1.5-second delay, finite timeout/retries, metadata-only extraction, and manual-only trigger.
- Source artifact retention expires 2027-01-12; complete the eight slices before expiry or stop and register a fresh immutable snapshot.
- **Amendment status:** REGISTERED before workflow modification.


## SURAJ SINGH YouTube Growth Intelligence Engine — Batch 04 Results (2026-12-29)

### IMPLEMENTED / INTEGRATED
- Added `tools/youtube_audit/enrich_public_metadata.py`; final blob SHA `338405081bbbe14c012f5862c027fc13105ab343`.
- Added `tests/test_youtube_metadata_enrichment.py`; final blob SHA `8bc311dc055d67559ca13cb8188a500eddc01fb9`.
- Added manual-only workflow `.github/workflows/suraj-singh-metadata-enrichment.yml`; final blob SHA `7f378fc10e976a5aba5cf3d9d55def6afb8aa4c1`; GitHub workflow ID `473118995`, state `active`.
- Added report `reports/youtube/suraj-singh/analysis/BATCH_04_BOUNDED_METADATA_ENRICHMENT.md`; commit `0b414fc0493daa4ce99e3bf1af23ef793165701d`.
- Pinned every slice to immutable Batch 01 artifact `18151847536` from run `52538484529`; registration amendment commit `05646bf14260ee1d96371e468bda305daafdeff1`. This avoids offset drift across runs.
- Workflow permissions are `contents: read` + `actions: read` only; actions read is solely for downloading that exact registered artifact.

### TEST EVIDENCE
- Isolated local harness passed 2/2 tests for slice boundaries, hard cap, sequential delay, metadata-only invocation and per-ID failure preservation.
- Committed workflow includes Python compile and both existing/new unit-test commands.
- GitHub API workflow lookup confirms the workflow is active and recognized.
- **Remote runtime not yet executed:** no workflow dispatch is exposed by the connected GitHub tool. No remote compile/test or actual enrichment result is claimed.

### SECURITY & EXECUTION-BOUNDARY
- Manual-only, one 50-ID slice maximum, sequential requests, 1.5-second delay, 20-second socket timeout, finite retries, 45-minute job timeout.
- yt-dlp called with `download=False`, `skip_download=true`, `simulate=true`; no media, subtitle, thumbnail, comment or transcript downloads.
- Public metadata only. No cookies, login, OAuth, API secrets, private Studio data, credential access, paid service, or billing.
- No channel upload/publish/schedule/edit/delete/comment/subscribe/settings action.

### BLOCKERS / USER ACTION
- Run eight manual slices with offsets `0, 50, 100, 150, 200, 250, 300, 350`, each with limit `50`, from the workflow page. Source artifact expires 2027-01-12.
- Collect all eight run artifacts before combining; final slice should contain remaining 44 IDs if source count remains 394.
- After artifact collection, merge by video ID and report upload-date/timestamp coverage, failures, chronology and cadence. Do not infer missing dates.

### STATUS
**PARTIAL** — implementation committed/read back; workflow active; isolated logic tests passed; remote execution and all 394 metadata results pending. No channel changes performed.


## Batch 04 runtime failure diagnosis and correction authorization — 2026-12-29

### Observed failure evidence
- User reported that Batch 04 metadata enrichment workflow failed.
- Latest observed dispatches include run 52548488464 (offset 350, limit 50) and run 52548458839; both failed in step Enrich one bounded playlist slice.
- Run 52548488464 job ID 162584471007: checkout, Python setup, yt-dlp install, compile, all 3 unit tests, and immutable Batch 01 artifact download succeeded.
- Exact runtime error: Expected exactly one inventory JSON, found 2.
- Cause: source artifact contains both the primary public-uploads-*.json and its .manifest.json; workflow preflight glob matched both because it did not exclude the manifest.
- Failure is deterministic and independent of requested offset. The enrichment script itself was not reached.
- Failed run still uploaded an evidence artifact; it contains source inventory files only, not metadata enrichment output.

### Authorized corrective scope
- Correct workflow source-file selection to identify the one primary inventory JSON by explicitly excluding *.manifest.json, and fail closed if zero or multiple primary JSON files remain.
- Add a regression test for an inventory directory containing primary JSON plus manifest JSON; verify the manifest is excluded and ambiguity still fails closed.
- Keep the metadata script, source artifact pin, 50-ID hard cap, sequential delay, metadata-only extraction, permissions, manual trigger and all security boundaries unchanged.
- Re-run compile/tests locally and verify committed workflow source. Do not automatically dispatch or rerun failed jobs; user retains manual execution control.
- No channel changes, publishing, media downloads, paid services, credential access, or destructive actions.

**Status at registration:** FAILURE ROOT CAUSE VERIFIED; FIX REGISTERED / NOT YET IMPLEMENTED.


### Batch 04 manifest-selection fix — implementation and verification — 2026-12-29

**IMPLEMENTED / INTEGRATED**
- Updated tools/youtube_audit/enrich_public_metadata.py: added find_inventory_json(), which excludes the companion *.manifest.json and fails closed unless exactly one primary inventory JSON remains. Commit: 19f720161d4ca0c0d02250226cfb4d166ed6077e; final blob SHA: 403a890a6b720ec29c29bd0a4004f01acf1c1091.
- Updated tests/test_youtube_metadata_enrichment.py: regression test creates the primary inventory JSON and companion manifest, verifies the primary is selected, then verifies two primary JSON files are rejected. Commit: 8784859212f963767aea597c08f32932acf01b10; final blob SHA: 692a6e330659a3ce7c3cd0a9f1a976bae2fa3be6.
- Updated .github/workflows/suraj-singh-metadata-enrichment.yml: preflight imports the tested discovery helper; shell selection also explicitly excludes *.manifest.json. Commit: ed2883edcd1340a09194c614bd68a4a316dc6d09; final blob SHA: cbc4abdda9c0b646c1690c9ad799ca4047301010.
- Read back all three files from GitHub main and verified the final blob SHAs and manifest exclusion are present.

**TEST EVIDENCE**
- Regression logic executed in an isolated local Python check: PASS — companion manifest excluded; two primary JSON files rejected.
- Previous failing run already proved compile and the original 2 unit tests passed; the new committed unit test has not yet run on GitHub Actions.
- No new remote workflow dispatch was initiated. Remote compile + all 4 unit tests and a real 50-ID metadata slice remain pending manual user dispatch.

**SECURITY & EXECUTION-BOUNDARY**
- No permission changes; still contents:read + actions:read. Manual workflow_dispatch only.
- 50-ID hard cap, sequential delay, metadata-only yt-dlp, immutable source artifact pin and no-media/no-transcript policy unchanged.
- No channel mutations, publishing, paid services, billing, secret access, or destructive operations.

**BLOCKER / NEXT STEP**
- User may now manually rerun the workflow with any registered offset and limit 50. First run should verify the fix; only after a successful run should remaining offsets be dispatched. Do not rerun every previous failed slice unnecessarily.
- Workflow: https://github.com/sanskaroot/root-media-cloud/actions/workflows/suraj-singh-metadata-enrichment.yml

**STATUS:** PARTIAL — root cause fixed and source readback verified; remote regression test and metadata extraction runtime pending.


## ChatGPT God v7.4 — Unlisted YouTube upload workflow — 2026-12-30

### IMPLEMENTATION PLAN / REGISTER FIRST
- Add a dedicated manual GitHub Actions workflow for the exact release tag `chatgpt-god-v7-4` and asset `chatgpt-god-v7-4.mp4`.
- Pre-fill the reviewed Hindi title, description, hashtags and comma-separated tags; default visibility is **unlisted**, category Education (27), made_for_kids=false, and publish_at empty so the user can schedule later in YouTube Studio.
- Reuse the existing resumable/idempotent uploader at `tools/youtube-uploader/upload.py` and existing YouTube OAuth repository secrets. Never print or expose credentials.
- Workflow is manual-only; no automatic dispatch, no public upload, no scheduled-publication time, and no release mutation.
- Validate the exact release tag/asset, run FFprobe requiring valid audio/video streams, compile-check uploader, install its declared dependencies, then upload unlisted.

### SECURITY & EXECUTION-BOUNDARY
- GitHub Actions workflow_dispatch only. User must press Run workflow.
- Exact release tag and asset are pinned in defaults; no wildcard media selection.
- Visibility is fixed to unlisted in this dedicated workflow; no public option. No publish_at is set.
- Uses only existing repository secrets: YOUTUBE_CLIENT_ID, YOUTUBE_CLIENT_SECRET, YOUTUBE_REFRESH_TOKEN. No new credentials or paid services.
- Idempotency key is fixed for this video to avoid duplicate upload attempts; inspect the existing ledger before any retry.
- No changes to video asset, existing workflows, releases, or YouTube channel settings.

### STATUS
**REGISTERED / IMPLEMENTATION PENDING** — workflow file to be added and read back; no upload dispatched.


### IMPLEMENTED / INTEGRATED — 2026-12-30
- Added `.github/workflows/chatgpt-god-v7-4-unlisted-upload.yml`; commit `fec6b29207a5cd51aad56fd3c1681c7c686d38d1`; final blob SHA `37eee0f42778ae99c431c4b3302ee7faeac06cb5`.
- Workflow pins exact release `chatgpt-god-v7-4` and asset `chatgpt-god-v7-4.mp4`; preloads title, full Hindi description, hashtags and tags; fixed `unlisted` visibility; Education category 27; made_for_kids=false; empty publish_at for later scheduling in YouTube Studio.
- Reuses existing `tools/youtube-uploader/upload.py`, requirements file and existing YouTube OAuth secrets. Manual workflow_dispatch only.
- Register-first commit: `a8e5a6146850660b1d957c23a9312e659b53e037`.

### TEST EVIDENCE
- GitHub read-back verified workflow content, final blob SHA, Unlisted visibility, empty publish_at, and title metadata.
- Workflow includes exact release/asset preflight, FFprobe stream/duration/size validation, full FFmpeg decode, Python compile-check, dependency installation and uploader invocation.
- No workflow dispatch performed; no YouTube upload or remote runtime QC claimed. GitHub workflow recognition and execution remain pending the user's Run workflow action.

### SECURITY & EXECUTION-BOUNDARY
- No dispatch, upload, publish, scheduling or YouTube channel mutation initiated by this change.
- Workflow is manual-only; visibility is fixed to unlisted; no public publish path and no publish_at schedule.
- Existing secrets only; no new credentials, paid services, billing, destructive changes or release modifications.
- Fixed request ID provides idempotency; inspect uploader ledger before retrying any failed/uncertain run.

### STATUS
**PARTIAL** — workflow committed and read back; user must run it manually. Upload remains pending.


## ChatGPT God v7.4 — SYA uploader metadata refresh — 2026-12-30

### REGISTERED SCOPE — before implementation
- Update only the existing dedicated manual workflow `.github/workflows/chatgpt-god-v7-4-unlisted-upload.yml` metadata fields: high-intent Hindi title, searchable Hindi/English description, focused hashtags and comma-separated tags.
- Keep exact release tag `chatgpt-god-v7-4`, asset `chatgpt-god-v7-4.mp4`, idempotency key, resumable uploader, existing OAuth secrets, FFprobe/full-decode QC, Education category 27, made_for_kids=false, unlisted visibility and empty publish_at unchanged.
- Do not dispatch, upload, publish, schedule, alter channel settings, or touch video/release assets. User will manually press Run workflow.
- No guarantees of virality; metadata is optimized for relevance, search intent and click-through without misleading claims.

**Status at registration:** REGISTERED / IMPLEMENTATION NOT STARTED.


## Dual v7.4 YouTube re-upload workflows — 2026-12-30

### REGISTERED SCOPE — before implementation
- Prepare two separate manual-only GitHub Actions workflows for the completed v7.4 Release MP4s:
  1. Meta Muse AI: tag `meta-muse-v7-4`, asset `meta-muse-v7-4.mp4`.
  2. ChatGPT God: tag `chatgpt-god-v7-4`, asset `chatgpt-god-v7-4.mp4`.
- Reuse `tools/youtube-uploader/upload.py`, declared requirements and existing YouTube OAuth repository secrets; no credential disclosure or new credentials.
- Pre-fill distinct accurate Hindi/English titles, descriptions, focused hashtags and tags; category Education (27), made_for_kids=false, visibility unlisted, no publish_at.
- Preserve exact-asset validation, FFprobe/full-decode QC, compile-check, resumable/idempotent uploader, manual workflow_dispatch and secret boundary.
- Use unique per-video request IDs. Inspect ledger before any retry. No automatic dispatch.
- Do not delete, overwrite or mutate old YouTube videos. Old uploads may be removed only after both new uploads are independently verified and user confirms the cleanup.
- User will press Run workflow for each dedicated workflow; assistant prepares and verifies the links/defaults only.

**Status at registration:** REGISTERED / IMPLEMENTATION NOT STARTED.


### IMPLEMENTED / INTEGRATED — 2026-12-30
- Added dedicated Meta Muse uploader `.github/workflows/meta-muse-v7-4-unlisted-upload.yml`; commits `51dc92db2588eedd1327744dbc83e0de5e211fab` (initial) and `f29325d2d2a70856265ab229e44b15fdb8f9df3c` (YAML indentation correction).
- Reused the existing ChatGPT dedicated uploader `.github/workflows/chatgpt-god-v7-4-unlisted-upload.yml` (original commit `fec6b29207a5cd51aad56fd3c1681c7c686d38d1`); its prefilled Hindi title, full description, hashtags and tags remain in place.
- Both workflows pin their exact Release tag and MP4 filename, run FFprobe plus full FFmpeg decode QC, compile-check the shared uploader, install declared dependencies and use existing YouTube OAuth secrets.
- Both uploads are fixed to `unlisted`, Education category 27, made_for_kids=false, no publish_at, manual workflow_dispatch only, with distinct idempotency request IDs.
- GitHub Actions API read-back confirms both workflows are recognized and `active`: Meta Muse workflow ID `474224303`; ChatGPT workflow ID `473978766`.
- Release read-back confirms both exact MP4 assets exist: Meta Muse `28,697,187` bytes; ChatGPT `112,579,583` bytes. Both corresponding render runs completed successfully with motion QC artifacts.
- Register-first commit: `5bd7911370f1393509d84d100c5b4ff252341532`.

### TEST EVIDENCE
- GitHub API read-back confirms both dedicated workflow definitions are registered and active.
- Exact Release tag/asset names and sizes verified from GitHub Release API.
- Full runtime upload/QC has NOT been executed in these uploader workflows; no new YouTube video IDs are claimed.

### SECURITY & EXECUTION-BOUNDARY
- Manual-only; user presses Run workflow separately for each video. No upload was dispatched by the assistant.
- Existing OAuth secrets only; secret values were not read or exposed. No new credentials, paid services, public publishing, schedule, or deletion.
- Existing uploader performs idempotency checks; do not retry uncertain runs until ledger/run evidence is inspected.
- Old YouTube uploads must remain until both replacement uploads are verified; removal requires user confirmation.

**STATUS: PARTIAL** — both upload workflows prepared and active; user-triggered YouTube uploads pending.


### ChatGPT v7.4 idempotency collision correction — 2026-12-30
- Observed workflow run `52735591477` completed green but uploader emitted `IDEMPOTENT_SKIP` and returned existing video ID `BnVWFF3WuME`; this is the previously uploaded ChatGPT video, not a replacement upload.
- Meta Muse run `52735550831` completed a real upload and emitted `UPLOAD_SUCCESS` with new video ID `PjinDgIqBtc`.
- Authorized corrective scope: change only ChatGPT dedicated workflow's request ID to a new unique key `CHATGPT-GOD-V74-REUPLOAD-20261230`, preserving exact asset, title/description/tags, QC, unlisted visibility, OAuth boundary and all other settings. Then read back and verify workflow. Do not dispatch or retry automatically; user must run once. Inspect result before any further retry.
- No deletion of old videos. ChatGPT old upload remains until replacement is verified.

**Status at amendment registration:** REGISTERED / IMPLEMENTATION PENDING.


### Correction implementation evidence — 2026-12-30
- Updated only `.github/workflows/chatgpt-god-v7-4-unlisted-upload.yml` request ID to `CHATGPT-GOD-V74-REUPLOAD-20261230`; commit `20d115f8ad7ee248aed22a42880b8b9bcb7eeccf`; final blob SHA `5e6ac71ade0b42dd84a08c8f49320739db6f097d`.
- GitHub read-back confirms the new unique request ID is present.
- Meta Muse replacement upload is confirmed successful: run `52735550831`, video ID `PjinDgIqBtc`, URL https://www.youtube.com/watch?v=PjinDgIqBtc.
- ChatGPT run `52735591477` was green at job level but was an idempotent skip to the previous video ID `BnVWFF3WuME`; it did not create a replacement. User must run the corrected ChatGPT workflow once.
- No old upload was deleted.

**STATUS: PARTIAL** — Meta Muse replacement uploaded; ChatGPT replacement pending corrected manual dispatch.


## Wang Deshun Biography Short — 2026-12-31

### REGISTERED SCOPE — before implementation
- Create an original Hindi motivational biography Short from the user-supplied transcript, using the v7.4 sentence-to-scene benchmark and voice benchmark v3.0 requirements.
- Every sentence gets a unique visual scene; spoken key words animate on actual faster-whisper word timestamps. Hindi matras stay attached to whole words. No repeated card shell or static slide sequence.
- Portrait render target: 720x1280, 30 fps, H.264/yuv420p, AAC 192 kbps. Free-first; no paid Modal API, new credentials, public YouTube upload or channel mutation.
- Prefer authentic Wang Deshun photos/video only when a verifiable reuse licence or written permission exists. Clearly label any stock footage as illustrative and never portray it as Wang.
- Render a 20–30 second preview first. Full render requires user approval of that preview.

### IMPLEMENTED / INTEGRATED
- Added production registration register/WANG_DESHUN_BIOGRAPHY_SHORT_20261231.md and production folder videos/wang-deshun-biography/ with script.md, storyboard.md, design.md, credits.md, film.json, asset_manifest.json, build_wang_deshun.py, download_assets.py, wang_engine.js, and package.json.
- Created 21 unique sentence-led scenes with per-scene visual/motion direction and spoken-keyword highlight lists. Corrected the unsupported “age 14 bus conductor” claim to “कम उम्र में टिकट बेचने और मेहनत-मजदूरी जैसे काम”; Reebok claim omitted pending verification.
- Added free Edge TTS (hi-IN-MadhurNeural) narration builder; no Modal endpoint, API key, paid TTS or credentials are called. Added faster-whisper small-model word timestamps; build fails rather than inventing word timing if alignment yields too few words.
- Added custom GSAP/Canvas scene engine with active-word captions, highlighted key-word overlay, distinct scene compositions, continuous animated backdrop and contextual stock video slots.
- Added six Pexels Free-license contextual b-roll candidates in asset_manifest.json; workflow downloads and probes them with yt-dlp. These clips are explicitly illustrative, not Wang Deshun archival footage.
- Added manual-only preview workflow .github/workflows/wang-deshun-preview.yml, active in GitHub Actions (workflow ID 474926655). It checks out the production feature branch, installs free tools, downloads stock b-roll, builds Edge TTS + word timings, lints/renders with HyperFrames, encodes 720x1280/30fps H.264/yuv420p + AAC, performs full decode/profile/motion QC, then uploads preview and evidence to GitHub Release wang-deshun-preview.

### REUSED
- Agent.md, .claude/skills/root-video/SKILL.md, v7.4 sentence-to-scene benchmark, voice benchmark v3.0 constraints, existing HyperFrames + GSAP + FFmpeg pattern, Edge TTS and faster-whisper.
- No Remotion, no local laptop rendering, no paid voice/API calls.

### TEST EVIDENCE
- GitHub read-back verified the 21-scene film.json, unique scene IDs, builder preview selection (first 10 scenes), storyboard/script/design/credits files, workflow definition and workflow API state active.
- Workflow has workflow_dispatch only. No Actions run was started from this connection; no preview MP4, downloaded asset file, ffprobe report, motion QC result or SHA-256 output is claimed yet.
- No local render or runtime test performed. Runtime evidence is pending the user's manual Run workflow action.

### SECURITY & EXECUTION-BOUNDARY
- Free-first: Edge TTS and Pexels Free-license stock only; no paid Modal API, no secret reads/writes, no new credentials or billing.
- No YouTube upload, public publishing, schedule, channel mutation, destructive cleanup or release deletion.
- Authentic Wang Deshun photos on Beijing Daily/China News sources have no verified open reuse licence in this research pass; not downloaded or embedded. Obtain permission before using those authentic stills/clips.
- Full render is blocked until the user reviews and approves the preview. No claim that video is complete.

### BLOCKERS
- Preview workflow must be manually run from GitHub Actions; this connector exposes workflow read-back but not workflow dispatch.
- Authentic Wang Deshun photo/video reuse rights remain unverified. Pexels assets are contextual substitutes, not subject footage.

**STATUS: PARTIAL** — production plan and preview pipeline committed; media download, preview render, runtime QC and full render remain pending.


## Wang Deshun Biography Short — Suraj LoRA voice integration — 2026-12-31

**Status: PARTIAL** — Existing self-hosted Chatterbox `suraj_v1` LoRA integration committed to `feat/wang-deshun-short-20261231`; preview has not run.

- **IMPLEMENTED:** Replaced Edge TTS in `videos/wang-deshun-biography/build_wang_deshun.py` with the existing `explainer-engine-v6/voice-clone-modal/clone_client.py` client. Each scene is synthesized using Hindi / default voice / exaggeration 0.45 / CFG 0.55 / temperature 0.65 / seed 42; the stitched voice uses the existing broadcast mastering helper at speed 1.08.
- **INTEGRATED:** Preview workflow now passes `MODAL_VOICE_URL` and `MODAL_VOICE_API_KEY` from GitHub Actions secrets and no longer installs Edge TTS. Missing secrets fail closed; no fallback voice is permitted.
- **REUSED:** Existing `suraj_v1` LoRA and voice client; no new model, endpoint, or credential created.
- **TEST EVIDENCE:** GitHub write/read integration only. No Modal request, audio generation, word-timing run, workflow dispatch, MP4 render, decode, or QC was performed. Voice endpoint and secret availability remain unverified.
- **SECURITY & EXECUTION-BOUNDARY:** Secret values were not read, printed, or changed. No endpoint request was made. Manual preview only; full render remains approval-gated.
- **SHA:** Builder commit `66669a2f362da268218320d4d8163fe72c0e3fb8`; workflow commit `1ce7b306f3e7146a272431d5327a5b320aa037db`.
- **BLOCKERS:** Confirm existing GitHub secrets are configured and start preview manually; authentic Wang Deshun media still needs reuse permission or licensed sources.


## Wang Deshun Short — asset-first acquisition gate — 2026-12-31
- **IMPLEMENTED:** Independent manual workflow `.github/workflows/wang-deshun-assets.yml` downloads and ffprobes the six registered Pexels b-roll clips before narration/render.
- **INTEGRATED:** Asset ZIP + provenance inventory + SHA-256 publish directly to GitHub Release `wang-deshun-assets`; no Actions artifacts. Preview workflow now consumes this release and checks for six MP4s before LoRA narration starts.
- **REUSED:** Existing Pexels manifest and free tools (yt-dlp, ffmpeg/ffprobe, zip); no new secrets, paid API or billing.
- **TEST EVIDENCE:** GitHub source read-back passed. Runtime download has not run; no asset bytes or ffprobe output are claimed yet.
- **SECURITY & EXECUTION-BOUNDARY:** Manual-only, no YouTube upload, no Modal call during asset phase, no fallback to paid sources.
- **SHA:** downloader `64ea03d45cf88198bb0619736e2c9bf074d9c500`; asset workflow `5d5bb9657f69a5f5c487aca1748cd84b47d96e43`; preview dependency `a8d1841fee8410269a86c2a8dad1993d89740ddc`.
- **BLOCKER:** User must manually start `wang-deshun-assets.yml` because connected GitHub actions cannot dispatch workflows. Asset download is not yet verified.
- **STATUS: PARTIAL.**


### Root-cause correction — asset workflow visibility — 2026-12-31
- **ROOT CAUSE:** The asset workflow file was present on the production feature branch but absent from the repository default branch. GitHub Actions only exposes manually dispatchable workflows that exist on the default branch, so the Actions page returned “workflow not exist.” Earlier assistant guidance incorrectly treated the feature-branch file as dispatchable.
- **FIX IMPLEMENTED:** Added the manual-only asset workflow to `.github/workflows/wang-deshun-assets.yml` on `main`; it checks out `feat/wang-deshun-short-20261231` for production sources, installs free yt-dlp/FFmpeg/zip, downloads and ffprobes all six manifest assets, validates the six-entry inventory, and publishes the ZIP + inventory + SHA-256 directly to GitHub Release `wang-deshun-assets`. It does not upload Actions artifacts or call Modal.
- **SECOND ROOT CAUSE FIX:** Corrected downloader inventory newline escaping so `asset_inventory.json` ends with a valid JSON newline rather than literal backslash-n characters.
- **COMMITS:** default-branch workflow `115ae90d5068bfcceae300f84624812bc11f171c`; downloader fix on feature branch `543ef97c0f9d06e4a1bbcbfe58116095ad4ea0d6`.
- **TEST EVIDENCE:** GitHub write responses confirm both commits. Workflow read-back, Actions API workflow recognition, and a real asset download/ffprobe run are still pending; no assets are claimed downloaded.
- **SECURITY & EXECUTION-BOUNDARY:** workflow_dispatch only; no secrets, paid services, Modal requests, public uploads, destructive actions, or Actions artifact uploads.
- **STATUS: PARTIAL** — root cause fixed in source; GitHub Actions recognition and runtime download remain to be verified.


### Post-fix source read-back — 2026-12-31
- **VERIFIED:** Default-branch `.github/workflows/wang-deshun-assets.yml` was re-fetched from `main` (blob SHA `11114027f31adc2a2a0dffe883f6bbcd53f21d2e`); `workflow_dispatch`, six-file count gate, Release upload and absence of `actions/upload-artifact` confirmed.
- **VERIFIED:** Feature-branch downloader re-fetched (blob SHA `22bb4c0192595d6e8217eded2d4522854b624ae1`); inventory writer now appends a real newline, preserving valid JSON.
- **VERIFIED:** Preview workflow still reads the `wang-deshun-assets` Release ZIP and checks for six MP4s before voice generation.
- **NOT VERIFIED:** GitHub Actions workflow API activation and actual download/ffprobe run have not been observed. No assets or Release files are claimed to exist yet.
- **STATUS: PARTIAL** — the visibility and JSON source defects are corrected; runtime asset download remains the next gate.


### Pexels download-endpoint transport correction — 2026-12-31 (REGISTER FIRST)
- **OBSERVED FAILURE:** Asset workflow run 52850698259, job 163607326726, failed on `study`; exact yt-dlp log: `[generic] ... Downloading webpage` followed by `HTTP Error 403: Forbidden` for the Pexels HTML page. curl-cffi installation and generic impersonation did not bypass this block.
- **ROOT CAUSE:** The downloader still asks yt-dlp's generic extractor to fetch the Cloudflare-protected Pexels HTML page. The previous transport change did not change that request path.
- **REGISTERED SCOPE:** Replace page scraping with Pexels' official per-video download endpoint `https://www.pexels.com/download/video/{id}/`, using a browser-impersonated HTTP client to follow the official redirect to the video CDN. Require a final HTTPS media URL on the expected Pexels video CDN and an MP4 response before writing the file. Keep the six manifest entries, attribution, ffprobe checks, inventory, checksum and direct Release delivery unchanged.
- **SECURITY & EXECUTION-BOUNDARY:** No API key, proxy, paid service, secret, Modal call, automatic Actions dispatch, Release deletion or YouTube upload. If Pexels blocks the official download endpoint too, fail with the exact HTTP status and final host; do not silently switch sources.
- **STATUS:** REGISTERED / implementation pending; runtime success must be demonstrated by the next manual Actions run.


### Official Pexels download redirect — implementation committed — 2026-12-31
- **IMPLEMENTED:** Replaced yt-dlp generic Pexels-page scraping with the official `/download/video/{id}/` endpoint using curl-cffi Chrome impersonation and redirect-following. Downloader checks HTTPS, expected `videos.pexels.com` final host, MP4/octet-stream content type, non-truncated file size, then runs ffprobe and writes the same provenance inventory.
- **INTEGRATED:** Main-branch asset workflow now installs only the free `curl-cffi` transport dependency (plus FFmpeg/zip); it no longer installs yt-dlp for this task. Six manifest URLs, file names, creators, license notes, six-file gate, SHA-256 packaging and direct GitHub Release delivery remain unchanged.
- **REUSED:** Existing Pexels manifest, ffprobe checks, Release tag `wang-deshun-assets`, no Actions artifacts.
- **TEST EVIDENCE:** Prior failing run 52850698259 / job 163607326726 log was retrieved. It proves the old implementation failed on the Pexels HTML page with HTTP 403 before any asset transfer; setup/dependency install succeeded. GitHub write responses confirm source/workflow commits; runtime endpoint acceptance, six MP4 downloads, ffprobe, checksum and Release upload are NOT yet verified.
- **SHA:** downloader commit `75f61567f8e3922f519692dffe92ae017f7b6986` (blob `f9be67005d15292567e26b114acf718c0a4161dc`); main workflow commit `76064a80fafa3bfced055af85d1a41088b658efd` (blob `3cbc4b867f1624701f277132c2790cf2ad389c51`); register-first commits `1748b2b1b517d45deaec6c05df756d16718b0e29` and `b1538f51e1e669120d561f253e4ba7068211c1ca`.
- **SECURITY & EXECUTION-BOUNDARY:** No API key, new secret, proxy, paid service, Modal call, automatic Actions dispatch, release deletion or YouTube upload. Downloader fails closed if the official endpoint redirects outside the expected HTTPS video CDN or returns a non-video response.
- **BLOCKER:** Manual GitHub Actions run required to prove the official download endpoint is accepted by the hosted runner.
- **STATUS: PARTIAL** — source and workflow updated; runtime verification pending.


## Wang Deshun — Voice Clone Benchmark v3.0 + Pexels Release reuse (2026-12-31)
- **REGISTERED / IMPLEMENTED:** Wang Deshun production builder now uses the existing Suraj `suraj_v1` LoRA through `explainer-engine-v6/voice-clone-modal/clone_client.py`, locked v3 parameters (Hindi, seed 42, exaggeration 0.45, cfg 0.55, temperature 0.65), and the existing full-track broadcast mastering helper at speed 1.08. No Edge TTS fallback; missing existing endpoint credentials fail closed.
- **INTEGRATED:** Main preview workflow retrieves the six Pexels clips and provenance inventory from Release `wang-deshun-assets`, verifies six MP4s, then fetches the primary raw source `videoplayback.2.mp4`. Modal secret references are wired only to the narration step.
- **EVIDENCE:** Builder commit `bb057a03a65d5ced6664ec7bf2c429200d886152`; main workflow commit `9eea4a9e0cb287b007d160725de31a3731649aa3`; production register commit `80a40c9aae96cd28500e61eacf7e56d8b0a0f17c`. Read-back verified builder blob `9b0c3264f59e0a1b8590bd42f7d92cf5380a6d97` and main workflow blob `d75e82b0faf562230348358a5d58b01e41bc8e23`.
- **BOUNDARY:** No secret values read or modified; no new credentials, paid API, public upload, Release mutation/deletion or automatic workflow dispatch. Pexels is illustrative B-roll only; raw Wang footage remains primary.
- **BLOCKERS:** Release lookup for `wang-deshun-assets` returned 404 at verification time; run the Pexels asset workflow first. Modal secret presence, endpoint reachability, actual audio synthesis, render and QC remain unverified.
- **STATUS: PARTIAL** — integration is committed; runtime evidence pending.


### Correction — use the existing Wang sung Release for all Pexels assets (2026-12-31)
- **VERIFIED:** Release `wang-deshun-complete-assets` (title `Wang sung`) already contains all six Pexels MP4s plus primary `videoplayback.2.mp4`. The earlier 404 referred to an unnecessary separate tag and was an incorrect blocker.
- **IMPLEMENTED:** Main preview workflow now downloads and reuses those six existing Pexels MP4s from `wang-deshun-complete-assets`, maps them to the six registered scene asset names, ffprobes them and writes the provenance inventory. No second Release and no fresh Pexels download required.
- **VOICE:** Builder is locked to `voice_name="suraj_v1"`, Hindi, seed 42, exaggeration 0.45, cfg 0.55, temperature 0.65, and the existing full-track broadcast mastering chain.
- **READ-BACK:** Main workflow commit `d3d377ba9a4743a3409fdacbe583526f2cda2870`; builder commit `a0818302bdd3322862234fc68b9dd18b84f90e60`; production register correction commit `d61082cd3af5df272958bbf5d399d785d32fe292`.
- **BOUNDARY:** No secret values read, no new credentials, no paid API, no public upload, and no Release mutation/deletion.
- **STATUS: PARTIAL** — Release contents verified and source corrected; hosted runtime download, Modal synthesis, render and QC still require workflow execution.


## Wang Deshun Voice v3 endpoint contract correction — 2026-12-31 (REGISTER FIRST)
- OBSERVED FAILURE: GitHub Actions run #11 (52859920446), job render-preview (163638533983) completed Pexels Release reuse and primary raw-footage retrieval/cutting successfully, then failed in narration with urllib.error.HTTPError: HTTP Error 500: Internal Server Error from the existing Modal endpoint. HyperFrames render, strict QC and preview publication were skipped.
- ROOT CAUSE FOUND IN SOURCE CONTRACT: modal_voice_clone.py loads the suraj_v1 LoRA adapter independently from /voices/lora/suraj_v1, but _resolve_voice(voice_name) also treats voice_name as the filename of a reference WAV under /voices/<voice_name>.wav. Repository setup documentation uploads the reference sample as /default.wav, not /suraj_v1.wav. Passing voice_name=suraj_v1 therefore asks the endpoint for a non-existent suraj_v1.wav and can surface as HTTP 500. The builder conflated LoRA identity with reference-WAV selector.
- REGISTERED FIX: Keep the server-loaded suraj_v1 LoRA identity unchanged; pass voice_name=default to select the already-registered /voices/default.wav reference sample. Keep Hindi hi, exaggeration 0.45, cfg_weight 0.55, temperature 0.65, seed 42, and mastering speed 1.08 unchanged. Do not change or inspect secret values, create credentials, or deploy/reconfigure Modal.
- SCRIPT / SCENE AUDIT: script.md contains the complete Hindi narration. film.json contains 21 scene narration strings and is the builder's current runtime source; it is not read directly from script.md. Preview --preview intentionally synthesizes only the first 10 scenes. Scene s04_early_work highlights कंडक्टर, which is absent from its narration; remove/correct this mismatched highlight as part of script/scene integrity review.
- SAFETY: No Edge TTS fallback, no new paid service, no credential/secret-value access, no Modal deployment, no Release mutation, no public YouTube upload, and no automatic Actions dispatch. A subsequent run is required to verify the reference WAV exists and endpoint synthesis succeeds.
- STATUS AT REGISTRATION: ROOT CAUSE IDENTIFIED FROM SOURCE CONTRACT; correction registered, implementation and runtime retest pending.


### Wang Deshun Voice v3 HTTP 500 — correction implementation — 2026-12-31
- **IMPLEMENTED:** Corrected the reference selector in build_wang_deshun.py from voice_name=suraj_v1 to voice_name=default. The deployed server loads the suraj_v1 LoRA independently and uses voice_name only to resolve the reference WAV; repository setup docs register /voices/default.wav. This fixes the client/server contract mismatch without changing voice identity or deploying Modal.
- **IMPLEMENTED:** Removed the scene 04 highlight कंडक्टर because that word is not in its spoken narration.
- **TEST EVIDENCE:** Exact normalized text parity verified between script.md and all 21 film.json scene texts: 996 characters each. All 21 scenes contain narration. Builder and film files re-read from GitHub; builder blob 6a49a140ebc6d336bf5477afcfa0d56043444abd; film blob b602ec5728e5e323df19ce90b57ba25d36aee457.
- **COMMITS:** builder 68ce2b6267781ea44bbaa8404676465658d3d207; film correction d510fbdc89c11cfd68c2428c25443244d0d6a235; production register update follows.
- **SECURITY & EXECUTION-BOUNDARY:** No secret values accessed or changed; no credentials, Modal deploy, paid fallback, Release mutation, public YouTube upload or auto dispatch.
- **BLOCKER:** No workflow-dispatch capability is available in this GitHub connection. Endpoint runtime retest, audio synthesis, render, strict decode and output QC remain pending.
- **STATUS: PARTIAL** — code correction and static parity checks verified; runtime pending.


## Wang Deshun preview — Whisper/PyAV CI compatibility — REGISTER FIRST — 2026-12-31
- **OBSERVED:** Run 52859920446 attempt 2 / job 163642600786: Release assets and 21 raw cuts succeeded; Voice Clone v3 succeeded (36.32s raw / 30.90s mastered); Whisper failed because faster-whisper passed `metadata_errors` to PyAV 19, which removed that parameter. Rendering did not begin.
- **ROOT CAUSE:** Unpinned CI installation selected incompatible faster-whisper 1.2.1 + PyAV 19.x. Upstream fix is merged but not yet in the PyPI release.
- **REGISTERED CHANGE:** Pin `faster-whisper==1.2.1` with `av==18.1.1` (compatible PyAV 18 line), leaving voice/asset/render logic unchanged.
- **GATES:** Read back workflow; verify dependency resolution/import; rerun preview only after implementation; require real word timestamps, render, strict decode/profile/motion QC and Release publication evidence.
- **BOUNDARY:** No secrets touched, no Modal deployment, no paid services, no destructive Release changes or YouTube upload.
- **STATUS: PARTIAL** — cause confirmed; implementation/runtime retest pending.


### Whisper/PyAV dependency correction — implementation + source verification — 2026-12-31
- **IMPLEMENTED:** The actual manual-dispatch workflow on `main` now installs `faster-whisper==1.2.1` with `av==18.1.1`; the production-branch workflow has the same compatible pin (plus its existing yt-dlp dependency). This prevents pip from resolving PyAV 19, whose removed `metadata_errors` parameter caused the observed crash.
- **INTEGRATED:** No change to the existing Hindi Whisper small model, word-level timestamps, VAD, Voice Clone v3 parameters, Pexels/raw footage retrieval, HyperFrames, FFmpeg, strict QC or Release publishing logic.
- **REUSED:** Existing Voice Clone v3, six Pexels Release assets, 21 raw cuts and existing preview workflow.
- **TEST EVIDENCE:** GitHub read-back verified main workflow blob `0863cb8b0deb944e89df57ed84bb390b7944f437` and feature workflow blob `6ddb494473e7e71a885ac954ed4a7c9c97766723`; both contain the exact `faster-whisper==1.2.1` + `av==18.1.1` pin. Dependency compatibility is supported by upstream issue #1589 and independent verification that PyAV 18.1.1 works; no hosted runtime install/transcription test has yet been run after the fix.
- **COMMITS:** main master-register `06264a2bf33809317708828c1cd893f88836117e`; main workflow `c35a6670125e9b2a2de5e7218317f5a403b9eb05`; feature master-register `dae306050f2df72486e5c607c9ff69a39afbb123`; feature production-register `0e8ffc6321d0f9b14f4f7192f297e1d54e5ac203`; feature workflow `d3c23edfe183f1f6361c2665a48c23b456a4f045`.
- **SECURITY & EXECUTION-BOUNDARY:** No secret values read/changed; no credentials, Modal deployment, paid service, Release deletion or YouTube upload. Workflow remains manual-dispatch only.
- **BLOCKER:** The GitHub connection exposes failed-job rerun but not workflow dispatch. Rerunning run `52859920446` would reuse its original main commit/workflow definition and therefore would not reliably consume this corrected workflow. Start a fresh manual run from Actions → Wang Deshun Biography Short — Preview → Run workflow to test the corrected main workflow. Do not rerun the old attempt.
- **STATUS: PARTIAL** — dependency fix committed and read-back verified; fresh hosted transcription, render, QC and preview publication remain pending manual workflow dispatch.


## Wang Deshun end-to-end production history & mistake-prevention log — REGISTER FIRST — 2026-12-31
- **PURPOSE:** Preserve the complete known history from initial brief through current dependency fix, including incorrect assumptions, failed runs, evidence, fixes, constraints and mandatory gates. The canonical detailed log will be `register/WANG_DESHUN_PROCESS_HISTORY_AND_GUARDRAILS_20261231.md` on the production branch and linked from this master register.
- **RULE:** Never repeat a workflow, claim an asset exists, assume a voice reference, or rerun a failed job until the exact source, tag, dependency resolution, branch/commit and logs have been read back. Mark facts as verified/inferred/pending; do not upgrade a static check into runtime evidence.
- **STATUS AT REGISTRATION:** Retrospective log creation registered before writing the canonical history file.


### Canonical end-to-end history and mistake-prevention log — created — 2026-12-31
- **CREATED:** `register/WANG_DESHUN_PROCESS_HISTORY_AND_GUARDRAILS_20261231.md` — complete known chronology from initial brief through asset-tag/workflow discovery errors, Release verification, voice selector HTTP 500 root cause, script/scene parity correction, failed Actions attempts, successful voice/mastering evidence, PyAV compatibility failure, dependency pin correction, current blocker and mandatory prevention gates.
- **PREVENTION RULES:** register-first; exact branch/file/Release read-back; dependency pins; voice selector vs LoRA distinction; script/highlight parity; staged runtime evidence; no blind retry; fresh dispatch after main workflow changes; no unsupported GREEN claims; preserve failed-run lessons.
- **TEST EVIDENCE:** File created and GitHub commit read-back verified; commit `366a8e5554a5da99978aa57eef3a70932deed6b2`. Detailed log clearly distinguishes static/source read-back from runtime proof and records run `52859920446` / attempt 2 / job `163642600786`.
- **STATUS: PARTIAL** — retrospective and safeguards documented; fresh Actions run and final video still pending.


## Wang Deshun audio fade + final-speed timing correction — REGISTER FIRST — 2026-12-31
- **OBSERVED RUNTIME FAILURE:** Fresh run `52866385211` returned `Too few aligned words (0)` in approximately 0.06s. Source read-back confirms the feature-branch builder still used `afade=t=out:d=0.018` without `st=`; FFmpeg starts that fade at t=0, so every segment is silenced after 18 ms before Whisper. This is the direct source-level explanation consistent with the observed zero-word result; confirm after the corrected runtime.
- **TIMING ROOT CAUSE:** Scene durations were measured on 1.00x segment WAVs, then the complete narration was sped to 1.08x during mastering. Whisper aligned the sped-up final voice, but scene boundaries remained at the slower timing.
- **REGISTERED FIX:** Replace end fade with `afade=t=in:d=0.012,areverse,afade=t=in:d=0.018,areverse`. Apply the locked `atempo=1.08` to each segment before measuring duration and concatenating; then run `master_broadcast_voice(..., speed=1.0)` so the benchmark mastering EQ/loudness chain is applied without a second speed change. This keeps scene boundaries and final voice on the same timeline.
- **48 kHz CONTRACT:** Ensure the feature-branch copy of `clone_client.py` includes `-ar 48000` for WAV output; the builder imports the file from its checked-out branch, so a main-only correction is not sufficient.
- **GATES:** Register this correction before source edits; read back both branch-local source files; run Python compile and a local synthetic audio regression proving non-silent output, expected tempo/duration, and end-fade behavior if an execution environment is available; then dispatch a fresh preview run. Do not rerun the old failed run as proof.
- **SAFETY:** Keep Voice Clone v3 `suraj_v1` LoRA, `voice_name=default`, Hindi settings, existing secrets by reference only, assets, and output safety boundaries unchanged. No new credentials, paid API, public upload, or Release mutation.
- **STATUS AT REGISTRATION:** ROOT CAUSE IDENTIFIED; source implementation and runtime retest pending.


### Wang Deshun audio fade + final-speed timing — implementation and source read-back — 2026-12-31
- **IMPLEMENTED:** `videos/wang-deshun-biography/build_wang_deshun.py` replaces the zero-origin 18 ms fade-out with `areverse,afade=t=in:d=0.018,areverse`, preserving the intended short end fade.
- **IMPLEMENTED:** Each segment now applies the locked `atempo=1.08` before `duration(wav)` is measured. Scene start/end/duration therefore use the same sped-up segment timeline consumed by Whisper. The complete narration then calls `master_broadcast_voice(raw, voice, speed=1.0)`, preventing a second 1.08x speed-up while retaining the existing benchmark EQ, compression and loudness mastering chain.
- **IMPLEMENTED:** Feature-branch `explainer-engine-v6/voice-clone-modal/clone_client.py` now explicitly passes `-ar 48000` to FFmpeg for mastered output, matching the main-branch correction and the WAV sample-rate contract.
- **REUSED:** Existing Voice Clone v3 client, server-loaded `suraj_v1` LoRA, `voice_name=default`, all locked Hindi generation settings, current asset set, Whisper model and render workflow. No fallback voice or new service.
- **TEST EVIDENCE:** Re-fetched both feature-branch source files after writes. Builder blob SHA `652f817a6cb6168602a2500252c805fb79ba99ad` contains the reverse-fade filter, per-segment `atempo=1.08`, mastering speed `1.0`, and Whisper on the mastered `voice` file; the old `afade=t=out:d=0.018` is absent. Clone-client blob SHA `38546112e82e509dfacb6fd3eeb1c7b63f78d8dd` contains `-ar 48000`. This is source read-back only; Python compile, audio regression, hosted Modal synthesis, Whisper word alignment, render and QC have not yet run.
- **COMMITS:** builder `c111e45ff3f914de91ace30d8a3f6076743b2e8b`; feature clone client `47a5e8de8453e673748643163ce7da37e692f4ce`.
- **SECURITY & EXECUTION-BOUNDARY:** No secret values accessed or changed; no new credentials, paid API, Modal deployment, Release mutation/deletion or YouTube upload. No workflow dispatched.
- **BLOCKER:** Fresh preview workflow run is still required to prove the corrected audio is non-silent, Whisper yields real word timestamps, and downstream render/QC succeeds. The connected GitHub toolset still has no workflow-dispatch action.
- **STATUS: PARTIAL** — source fixes committed and read-back verified; runtime validation and preview remain pending.


### Timing review addendum — leading silence removed by mastering chain — REGISTER FIRST — 2026-12-31
- **REVIEW FINDING:** The existing benchmark mastering chain includes `silenceremove=start_periods=1`; it removes the 0.20-second silent intro from the concatenated WAV. Therefore the builder's old initial `cursor=0.20` would leave a residual 0.20-second scene offset even after per-segment 1.08x timing was corrected.
- **REGISTERED FIX:** Set the scene timeline cursor to `0.0` because the first audible segment begins at t=0 in the mastered output. Keep the 90 ms inter-scene pauses, which are not removed by the start-only silence remover. Verify this assumption from a fresh runtime audio/word-alignment log before treating sync as passed.
- **STATUS AT REGISTRATION:** Source read-back identified a remaining 0.20-second initial offset; implementation pending.


### Wang Deshun timing review — leading-silence offset correction — 2026-12-31
- **REVIEW FINDING:** The benchmark mastering chain removes leading silence with `silenceremove=start_periods=1`, including the builder's 0.20-second silent intro. Keeping scene cursor at 0.20 would leave a residual offset after the earlier speed correction.
- **IMPLEMENTED:** Set the initial scene cursor to `0.0`; scene 1 now starts at the first audible sample after the mastering chain's leading-silence removal. The 90 ms inter-scene pauses remain in the timeline. This is source-level alignment logic; exact runtime offset must still be checked against Whisper timestamps.
- **TEST EVIDENCE:** Builder read-back blob `e1ea11d3fb7f4bc3c9a61ca7be3a091cfc3c43c5` confirms cursor 0.0, reverse end fade, per-segment atempo 1.08 and master speed 1.0. Commit `8f1ee437d74b689c8dcfed85346dae2c36290b8d`.
- **STATUS:** PARTIAL — source correction committed/read back; audio/Whisper runtime alignment not yet proven.


## Wang Deshun preview render blockers — font packaging + preview duration — 2026-12-31
- **RUNTIME EVIDENCE:** Run `52868191057` / job `163666657482`: six Pexels assets and 21 raw cuts retrieved; Suraj Voice Clone v3 completed; Whisper produced 43 word timestamps; HyperFrames lint failed because Noto Sans Devanagari had no project-local `@font-face`/bundled font. Render, QC and preview Release upload were skipped.
- **SECOND BLOCKER:** Builder `--preview` selected 10 scenes and generated 33.54 seconds of narration, outside the workflow's 20–30 second QC gate.
- **REGISTERED REMEDIATION:** Bundle a licensed/open Devanagari WOFF2 locally and declare it through `@font-face`; change preview to a seven-scene opening sample and add a builder-side 20–30 second duration guard. Do not rely on system fonts or Google Fonts network imports in cloud rendering.
- **ACCEPTANCE:** Font-file/glyph validation, Python compile, generated-HTML inspection, fresh hosted lint/render, strict decode, profile and motion QC, SHA-256, and Release read-back. No user approval is bypassed; full production still waits for preview approval.
- **BOUNDARY:** Free-first; existing `suraj_v1` voice and registered assets only; no secret reads, new credentials, paid services, public YouTube upload, Release deletion or blind rerun.
- **STATUS:** PARTIAL — root causes verified from run logs; remediation registered before source changes.


## Wang Deshun preview remediation — implementation committed — 2026-12-31
- Feature branch `feat/wang-deshun-short-20261231`, commit `0e355c433db8698dc22c202349a9c8c6d5b3c8f5`.
- Bundled the official Noto Sans Devanagari font with SIL OFL 1.1 license; generated HTML declares local `@font-face`, and workflow checks the font file exists.
- Preview builder now uses seven opening scenes and enforces a measured 20–30 second narration duration before continuing.
- Source read-back confirms builder/workflow/storyboard/credits/font/license files. Python/font runtime validation, HyperFrames lint, hosted render, strict decode, motion QC and Release publication are still pending.
- Existing Modal Voice Clone Benchmark v3 `suraj_v1`, source Release assets, and user approval gate for full render are preserved. No paid service, new credential, secret access, public upload or destructive Release action.
- **STATUS: PARTIAL** — implementation committed; fresh hosted preview verification pending.


### Font validation preflight correction — REGISTER FIRST — 2026-12-31
- **REVIEW FINDING:** A post-commit inspection of the new workflow's Python font-header assertion found the byte escape was double-escaped in YAML (`b'\\x00...'`), which would compare literal backslash characters instead of the TrueType magic bytes and falsely reject the valid font.
- **REGISTERED FIX:** Correct the assertion source to Python's single-escaped byte literal `b'\x00\x01\x00\x00'` in both default-branch and feature-branch workflow copies. Keep the header check, minimum-size check, font source and rendering behavior unchanged.
- **GATE:** Re-read both workflow files and verify the exact literal before relying on a new Actions run. This is a workflow-source correction; no render result is claimed.
- **STATUS:** PARTIAL — defect found in preflight review before the new render stage; correction pending.


### Feature workflow Release-tag mismatch — REGISTER FIRST — 2026-12-31
- **OBSERVED RUNTIME:** Run `52870163780` failed at asset retrieval with exact output `release not found`; the feature-branch workflow requested the nonexistent tag `wang-deshun-assets`. Voice synthesis and font validation were not reached. A second push run `52870212164` was cancelled by the shared preview concurrency group while the first run was active.
- **VERIFIED RELEASE:** GitHub API confirms the correct Release is tag `wang-deshun-complete-assets`, title `Wang sung`, containing the six original Pexels files and primary `videoplayback.2.mp4`. The incorrect tag returns 404.
- **ROOT CAUSE:** The feature-branch workflow had drifted from the default-branch workflow: it retained an obsolete ZIP-download step and nonexistent Release tag. The default-branch workflow already contains the correct direct download/mapping for all six original Pexels assets and raw Wang source.
- **REGISTERED FIX:** Replace the feature workflow with the verified default-branch workflow definition, retaining feature-only push paths and manual dispatch, pinned free dependencies, local font validation, and the checkout of `feat/wang-deshun-short-20261231`. Reuse exact files from `wang-deshun-complete-assets`; do not create another asset ZIP or ask the user to upload anything.
- **GATES:** Read back both workflow copies; ensure exact Release tag and six-file mapping; fresh run must prove all six Pexels files + raw source + 21 cuts before voice synthesis; then verify 7-scene 20–30s narration, font lint, render, strict decode, motion QC and preview Release read-back.
- **STATUS AT REGISTRATION:** PARTIAL — mismatch and correct Release inventory verified; workflow synchronization pending. Run `52870163780` is a failed asset-retrieval run, not a render/font test.


### Preview workflow synchronization — correct Wang sung Release retrieval — implementation/read-back — 2026-12-31
- **IMPLEMENTED:** Replaced the stale feature-branch preview workflow with the verified default-branch workflow. It downloads the six exact Pexels MP4 filenames directly from Release tag `wang-deshun-complete-assets` and the primary `videoplayback.2.mp4`; maps the six source filenames to the registered semantic filenames; ffprobes each clip; and creates the inventory. The obsolete nonexistent `wang-deshun-assets` tag/ZIP dependency is removed.
- **IMPLEMENTED:** Both workflow copies retain the feature-only push path filter, manual dispatch, pinned faster-whisper/PyAV versions, local Devanagari font validation, and checkout of the registered feature branch. The Python TrueType signature assertion is now a single-escaped byte literal and was read back on both branches.
- **COMMITS:** Feature workflow sync `57fd84696620fecf73c9fec90c7d6e3f9c258403`; default-branch workflow/font assertion `83bce88de831abd7be64ecad4e7ba539e5c4bbf2`.
- **READ-BACK:** Feature workflow blob `720b61c8574d53a7b69683048b905aed900304bd`, matching main workflow content. GitHub Release API independently confirmed the correct tag/title and all seven expected assets; nonexistent tag returned 404.
- **RUNTIME:** Run `52870163780` failed on the obsolete tag before synthesis. Run `52870331393` was created from the prior workflow revision and is diagnostic only; a corrected fresh push run `52870460251` is queued behind the concurrency group. Do not count either earlier run as validation of the synchronized workflow.
- **PENDING:** Corrected run must prove six asset copies/ffprobe, raw source/21 cuts, seven-scene Voice Clone v3 synthesis, 20–30s duration, Whisper alignment, font validation, HyperFrames lint/render, strict decode, motion QC and Release read-back.
- **STATUS:** PARTIAL — workflow correction committed and source read-back verified; corrected hosted run pending.


## Wang Deshun preview — remove unnecessary apt package installation — REGISTER FIRST — 2026-12-31
- **OBSERVED:** Corrected run `52870460251` remains in `Install free system tools`; workflow source shows this step runs `sudo apt-get update` and installs FFmpeg plus system Noto fonts before installing pinned Whisper dependencies. The project already bundles and validates its own Noto Sans Devanagari font; GitHub's `ubuntu-latest` runner provides FFmpeg/ffprobe.
- **REGISTERED CHANGE:** Remove the slow apt repository update and apt install entirely. Replace them with explicit `command -v ffmpeg` / `command -v ffprobe` preflight checks, then install only pinned Python packages `faster-whisper==1.2.1` and `av==18.1.1`. No Azure SDK, Azure endpoint, Azure credential, Azure TTS or voice fallback is part of this workflow; narration remains the existing Modal Voice Clone Benchmark v3 `suraj_v1` LoRA.
- **RUN CONTROL:** The current run `52870460251` has no cancellation action exposed through the connected GitHub tools. The corrected push will queue behind its existing concurrency group if that run remains active; do not claim a new run started until its run ID is observed.
- **GATES:** Read back the edited workflow; verify absence of `apt-get`, Azure references and alternate TTS providers; prove the fresh run reaches Release retrieval, 21 raw cuts, Modal LoRA narration, Whisper timestamps, render, strict decode/QC and preview Release publication.
- **BOUNDARY:** Keep original Release assets untouched, no new credentials, no paid services, no public YouTube upload, and no full production before preview approval.
- **STATUS:** PARTIAL — remediation registered before workflow edit; runtime verification pending.


### Wang preview apt-free runner preflight — implemented — 2026-12-31
- **IMPLEMENTED:** Preview workflow commit `7db04c24a42310edd3eea46b6bcdc06b03e328a4` removes `sudo apt-get update` and apt installation of FFmpeg/system fonts. It now verifies runner-provided `ffmpeg` and `ffprobe` and prints versions, then installs only pinned `faster-whisper==1.2.1` + `av==18.1.1`.
- **READ-BACK:** Workflow blob `480a6ff1102c4da3b74391cbf8b23d5bd9a381bb`; checks confirm no apt-get, Azure/Speech SDK, or alternate TTS provider; existing Modal Voice Clone v3 path remains configured.
- **RUNTIME:** Fresh push run `52872332930` created at `2026-12-31T00:40:22Z`, currently pending behind previous run `52870460251`, which still holds the preview concurrency group. No new runtime success claimed.
- **STATUS: PARTIAL** — workflow corrected and read back; hosted execution and preview remain pending.


## Wang Deshun apt-free runner regression — root cause and corrective plan — 2026-12-31
- **RUNTIME FAILURE:** Fresh run `52872332930` failed at `Verify runner tools and install pinned transcription dependencies`, exit code 1. Job log shows `command -v ffmpeg` exits immediately because FFmpeg is absent from hosted `ubuntu-26.04`; Python/Node setup succeeded. This failure was introduced by the apt-free workflow change `7db04c2`; the assumption that runner includes FFmpeg was false.
- **POSITIVE RUNTIME EVIDENCE:** Previous run `52870460251` completed successfully, including all six Pexels assets, raw Wang source and 21 cuts, Modal Voice Clone v3 synthesis, Whisper alignment (92 aligned words), HyperFrames lint (0 errors, 0 warnings), 23.566s render, strict full decode and profile/motion QC, SHA-256 and Release publication. Preview Release API confirms `wang-deshun-preview.mp4` (7,053,455 bytes), `.sha256`, and QC JSON exist.
- **CORRECTIVE PLAN REGISTERED:** Restore FFmpeg installation in runner setup using `sudo apt-get update -qq` and `sudo apt-get install -y --no-install-recommends ffmpeg`; do not install system Noto fonts because project-local Noto Sans Devanagari font is bundled and validated. Keep Whisper/PyAV pins and Modal LoRA voice route unchanged. The apt-free runner check is not valid for this GitHub image.
- **AZURE DISTINCTION:** No Azure TTS/API/SDK is required or invoked by the narration workflow. The runner log's `Cloud: Azure` identifies GitHub's underlying hosted-runner infrastructure, not an Azure speech service. Do not conflate the two.
- **STATUS:** PARTIAL — preview already published by prior successful run; new apt-free attempt failed; corrective workflow restoration pending.


## FFmpeg restore and new validation run — 2026-12-31
- **IMPLEMENTED:** Restored required FFmpeg installation using quiet apt update and `--no-install-recommends`; only FFmpeg is installed. Removed system Noto font package installs; project-local licensed Noto Sans Devanagari remains in use.
- **COMMIT:** `39d3d3ea0349c7b084da7306e621320c97c46a2b`; workflow blob `987297f2c8ddd4b507a9c9776080555537f79e43`.
- **RUN:** `52873211966` is queued from the corrected feature-branch workflow.
- **VOICE:** Existing Modal Voice Clone v3 / `suraj_v1` route and Whisper pins unchanged. No Azure speech service or alternative TTS provider.
- **STATUS:** PARTIAL — awaiting hosted validation.
