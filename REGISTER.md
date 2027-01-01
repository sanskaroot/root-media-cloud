# 🔒 ROOT MEDIA CLOUD — GOLDEN PUNCHLINE

> **REGISTER FIRST → WORK SECOND → RESULT THIRD.**
>
> **NO REGISTER CHECK → NO WORK → NO CLAIM.**

This is the mandatory operating rule for every human and AI agent working in Root Media Cloud. Before any implementation, edit, command, workflow run, retry, render, release, cleanup, or production decision:

1. **REGISTER FIRST:** Read the latest root `REGISTER.md`, the relevant project/production register, and the applicable benchmark/process instructions. Check the latest commits, workflow runs, failures, decisions, approved scope, and existing assets.
2. **WORK SECOND:** Only then act, following the registered process and approved scope. Prefer the smallest evidence-led correction; reuse verified work and never repeat completed or failed steps blindly.
3. **RESULT THIRD:** Verify the actual output and tests before reporting. State GREEN / PARTIAL / BLOCKED with links, commit SHA, test evidence, and blockers. Never claim a run, render, QC, release, or success that has not been observed.

**Hard stop:** If the relevant register has not been read, do not start work. If the register and live repository evidence disagree, stop and reconcile the discrepancy in the register before proceeding.

---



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
8. **LOCKED Default TTS (`Maya2 Native v4.0 suraj_maya2` + Track-12 + Claude/King Matched EQ) + Suraj Singh CTA (`v5.0`–`v7.4`):**
   - **MANDATORY Primary Voice for ALL upcoming productions:** **Maya2 Native (`maya-research/maya2-native`, Apache-2.0, 2.5B)** served on Modal A10G via `explainer-engine-v6/voice-clone-modal/maya2_voice_server.py` (`sanskaroot-maya2-cloner`, endpoint `https://srjsings--sanskaroot-maya2-cloner-maya2cloner-generate.us-east.modal.run`, auth `X-API-Key: MODAL_VOICE_API_KEY`). Registers locked `suraj_maya2` (`icl_spk` mode from `/voices/maya2_ref/ref.wav` `7.41s` Track-12 + exact verified Hindi `/voices/maya2_ref/ref.txt`) **once at startup** so 30s Shorts and 15+ min videos keep the exact same voice.
   - **Claude & King Matched Studio EQ (`clone_client.py`, `speed=1.0`, `-ar 48000`):** `highpass=130`, `afftdn=-26`, `agate=-38dB`, `185Hz:-3.8dB`, `420Hz:-0.8dB`, `2800Hz:+7.2dB`, `4300Hz:+2.8dB`, `treble=8200Hz:+0.5dB`, `acompressor=-14dB:2.0`, `loudnorm=-13.8 LUFS` (`Air -9.7 dB` = `0.0 dB` exact match to `Claude.m4a`; `Mud -7.6 dB` vs `-7.4 dB`; `Pres -7.9 dB`).
   - **Long-Video Zero-Beep / Zero-Drift / Zero-Echo Rule:** Server splits scripts into `<= 210 char` chunks with `15ms` end fade-out + `120ms` clean pause (zero per-sentence beep SFX). Never use bare `afade=t=out` without `st=`; always use `areverse,afade=t=in:d=0.025,areverse`. Verify `I > -30 LUFS` before `faster-whisper==1.2.1` + `av==18.1.1`.
   - **Channel CTA Lock:** Always brand end cards and spoken CTAs as **"Suraj Singh" / "सूरज सिंह"** (`"Suraj Singh को सब्सक्राइब कीजिए"` / `"🔔 SUBSCRIBE • Suraj Singh"`), never "Root Media Cloud".
   - **Modal Zero-Bill Guardrails:** Starter `$30/mo` credits with `Spend Limit = $0` and `Usage Limit = $25`. Never call Modal token-billed `Model APIs`; use only self-hosted `sanskaroot-maya2-cloner`.
   - **Fallback Only:** Azure SSML `hi-IN-MadhurNeural` (`pitch="-3%"`, `rate="+10%"`) under the `450k/mo` F0 free-tier cap → `edge-tts`.
   - Drive **Word-Synced Highlight Captions** (`v7.3`/`v7.4` blur-to-sharp Royal Blue `#2563EB` / high-contrast captions, `v7.1` dual-color gold/white drop-shadow captions, `v7.0` coral mini pills) via `faster-whisper` timestamps, and mix continuous subtle BGM (`lowpass=f=320,volume=0.08`) via FFmpeg `sidechaincompress` + SFX to **`-14.0 LUFS`** (zero dead air).
9. **Fail-Closed Anti-Static-Frame QC Gate (Mandatory in CI):**
   - Every production render workflow MUST check frame-to-frame motion via FFmpeg at `1 fps` and **fail closed** if any `> 4.0s` window is static. Never release a video that fails motion QC.


## Master Explainer Engine Benchmark v7.4 — Sentence-to-Scene Zero-Repeat Motion Picture Standard — 2026-12-29

- **Detailed Standard:** `register/MASTER_EXPLAINER_ENGINE_V7_4_SENTENCE_TO_SCENE_BENCHMARK.md`
- **Core Upgrade over `v7.3`:** Eliminates single-card visual repetition (audit lesson from `GPT-Ada v7.3` Run `#52514351258` SUCCESS). **1 Sentence = 1 Unique Bespoke Scene**: every spoken sentence and key noun (`Email`, `Travel`, `Secure VM`, `Privacy Toggles`, etc.) drives its own distinct layout, framing, color mood, and interactive SVG/HTML/Canvas animation.
- **First Flagship Production:** `explainer-engine-v7/meta-muse-v7-4/` (Meta Muse AI Hindi Explainer, `720×1280`, `30 FPS`, `sanskaroot-voice-v1`).


## Master Voice Clone Benchmark v4.0 — Maya2 Native (`suraj_maya2`) + Claude/King Matched Studio EQ — 2026-12-31

- **Detailed Standard & Setup Guide:** `register/MASTER_VOICE_CLONE_BENCHMARK_V1.md`
- **Status:** **LOCKED & MANDATORY FOR ALL FUTURE VIDEOS** (User-approved `2026-12-31`; supersedes Chatterbox LoRA `v3.0`)
- **Model & Endpoint:**
  - `maya-research/maya2-native` (2.5B, Apache-2.0, 12 languages, `2.05%` Hindi CER) served on Modal `A10G` (`scaledown_window=30`) via `explainer-engine-v6/voice-clone-modal/maya2_voice_server.py`.
  - Voiceprint: `/voices/maya2_ref/ref.wav` (`7.41s` Track-12 clip) + verified Hindi `/voices/maya2_ref/ref.txt`, registered **once at startup** in `icl_spk` mode (`suraj_maya2`) for identical voice across 30s Shorts & 15+ min videos.
  - Live POST Endpoint: `https://srjsings--sanskaroot-maya2-cloner-maya2cloner-generate.us-east.modal.run` (`X-API-Key: MODAL_VOICE_API_KEY`).
  - Live Sample MP3: `https://srjsings--sanskaroot-maya2-cloner-download-benchmark.us-east.modal.run`.
- **Claude & King Matched Mastering (`clone_client.py`):**
  - `highpass=130`, `afftdn=-26`, `agate=-38dB`, `185Hz:-3.8dB`, `420Hz:-0.8dB`, `2800Hz:+7.2dB`, `4300Hz:+2.8dB`, `treble=8200Hz:+0.5dB`, `acompressor=-14dB:2.0`, `loudnorm=-13.8 LUFS`, `-ar 48000` (`Air -9.7 dB` exact match to `Claude.m4a`).
- **Mandatory Long-Video Rule:** Split into `<= 210 char` chunks (`15ms` end fade-out, `120ms` pause, zero per-sentence beeps), master via `master_broadcast_voice(..., speed=1.0)`, extract word timestamps via `faster-whisper==1.2.1` + `av==18.1.1`, and end with **"Suraj Singh"** CTA.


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


## Wang Deshun asset downloader — Cloudflare 403 correction — 2026-12-31
- **ROOT CAUSE VERIFIED:** GitHub Actions run 52850041832 (run 2) failed at the first Pexels asset, `study`, because yt-dlp's generic extractor received HTTP 403 from Pexels Cloudflare anti-bot challenge. The previous run 52849693052 also failed. Failure occurred before asset inventory, packaging, or Release publication.
- **REGISTERED FIX SCOPE:** Adjust only yt-dlp's free transport/impersonation support (curl-cffi extra + generic extractor browser impersonation) in the downloader and workflow dependency installation. Preserve manifest URLs, six-file gate, ffprobe validation, Release-only delivery, and all no-Modal/no-secret/no-paid-service boundaries.
- **PRODUCTION REGISTER:** `register/WANG_DESHUN_BIOGRAPHY_SHORT_20261231.md`, registration commit `3c7e11607795dba85c6156990b15dc2b5163d520`.
- **EXECUTION BOUNDARY:** No paid proxy, credentials, secret access, Modal request, Release deletion, public upload, or automatic workflow rerun. Verify committed source before asking user to manually run the workflow again.
- **STATUS:** ROOT CAUSE VERIFIED / FIX REGISTERED — implementation pending.


### Wang Deshun Cloudflare 403 fix — implementation evidence — 2026-12-31
- **IMPLEMENTED:** Downloader now enables yt-dlp generic browser impersonation and reports asset-specific failure context. Feature branch commit `ade065bff320004a2a2dd5ec40f2bd2a3be5174e`; blob `bb5d0b29ab0a4104a7265ce36c02a5bfbc5af9d6`.
- **INTEGRATED:** Default-branch asset workflow installs `yt-dlp[default,curl-cffi]`. Main commit `ea5e4e344feac2d45a8a8d407af667e2c071a633`; blob `15e2edca0db5fe32c595c351d0b8110da762d0ad`.
- **TEST EVIDENCE:** Python syntax compile PASS; GitHub read-back confirms both changes; workflow ID 474943174 remains active. Runtime Pexels download and Release publication not yet verified; no rerun was initiated.
- **SECURITY:** Free dependency only; no credentials/secrets, Modal, paid proxy, external API key, release deletion, or public upload.
- **STATUS:** PARTIAL — targeted source correction committed; manual runtime verification pending.
- **DETAIL:** `register/WANG_DESHUN_BIOGRAPHY_SHORT_20261231.md`, evidence commit `0c2a58575a459096ca87bc67b8339e97a0f87479`.


## Primary raw-footage source correction — 2026-12-31
- User identified the already-published GitHub Release Wang sung (wang-deshun-complete-assets) as the authoritative delivery location and instructed production to use its uploaded videoplayback.2.mp4 as the primary raw footage source.
- Release URL: https://github.com/sanskaroot/root-media-cloud/releases/tag/wang-deshun-complete-assets
- Source asset: videoplayback.2.mp4, 19,850,495 bytes, SHA-256 1be1e8782ad2d33af67b617a8af132627cf0d50a378e366a8e85ed9d91e00856 (GitHub Release metadata).
- Implementation intent: download this exact release asset in the production workflow; inspect/probe it; select and cut relevant raw-footage intervals for the sentence-led Wang Deshun story. Preserve original source; do not alter or replace the Release asset. Use the six Pexels clips only where primary raw footage has no relevant visual coverage, and keep them labelled illustrative.
- Edit policy: source-footage cuts should be content-led, not arbitrary; preserve source aspect ratio through a deliberate 720x1280 crop/reframe; no speed-up unless needed for pacing and visually checked. User phrase playback 2 is interpreted as the exact file name videoplayback.2.mp4, not a request to double playback speed.
- Register-first gate: inspect current build engine and workflows, update scene-to-source mapping, then verify source download, ffprobe metadata, selected time ranges, full decode, output profile and final QC. Do not invoke Modal/LoRA or render a preview until separately authorized under the existing preview gate.
- Status: source asset existence and SHA are verified from Release metadata; binary download, content inspection, cut selection, rendering and decode are NOT yet verified.


## Wang sung raw-footage integration — 2026-12-31
- **IMPLEMENTED:** Preview workflow now downloads the exact `videoplayback.2.mp4` asset from Release tag `wang-deshun-complete-assets` into `videos/wang-deshun-biography/assets/raw/` before render.
- **IMPLEMENTED:** `prepare_raw_footage.py` validates source presence, probes metadata, creates 21 sequential equal-duration H.264 portrait cuts, fully decodes each cut, and writes `raw_footage_manifest.json`. Original source is preserved unchanged.
- **INTEGRATED:** `film.json` maps the selected biography scenes to their corresponding raw cuts; `wang_engine.js` displays these as primary source footage with sentence/keyword overlays. Pexels remains secondary illustrative footage for scenes without a raw mapping.
- **COMMITS:** workflow feature `4379e71c35a7818c05f3bb617cc5d1d6f2958c65`; cutter `1cff8a4258914b9fd0b985c8dc794018098725cd`; scene map `e191fa9c54b41764d6251ae4cdf7532f94501936`; engine `ae68e431507318a8fc8803dfb4c57d9dfa8eb849`; default-branch workflow `62409e87ad4644f9ff704a6e022c1898d1dc4771`.
- **TEST EVIDENCE:** GitHub write actions returned successful commit SHAs. Source code and workflow runtime have not yet been executed; actual release download, duration, 21 cuts, decode, preview and output QA remain pending a manual Actions run.
- **SECURITY & EXECUTION-BOUNDARY:** Source Release asset is read-only; original is not modified. No secret values read, no Modal/paid voice call, no YouTube upload or public publishing. The 21 cuts are sequential/equal-duration, not claimed to be content-aware; exact scene-level selection still requires viewing the source footage.
- **STATUS: PARTIAL** — integration committed; runtime download and editorial verification pending.


### Free preview path correction — 2026-12-31
- **IMPLEMENTED:** Preview builder now uses Edge TTS `hi-IN-MadhurNeural` and FFmpeg mastering; it no longer calls the Modal/LoRA endpoint or reads Modal secrets. This matches the default-branch manual preview workflow's free-first dependency set.
- **COMMIT:** builder `e03083180a9c5f18d5fcb73c0aeb44b1e796ac2d`.
- **INTEGRATED:** Default-branch workflow commit `0b346557582114246d07cbf15c1ee237a6f30c18` downloads `videoplayback.2.mp4` from the Wang sung Release, invokes the 21-cut validator, and checks the exact cut count before rendering.
- **TEST EVIDENCE:** GitHub read-back verified the default-branch workflow and feature-branch builder source. No workflow dispatch tool is available in this connection; no runtime download, TTS synthesis, render or QC is claimed.
- **SECURITY:** No Modal request, no paid API, no secret read, no credential change, no YouTube upload.
- **STATUS: PARTIAL** — committed and read-back verified; manual workflow execution remains required.


## Wang Deshun preview — Whisper/PyAV CI compatibility — REGISTER FIRST — 2026-12-31
- **OBSERVED:** Run 52859920446 attempt 2 / job 163642600786: Release assets and 21 raw cuts succeeded; Voice Clone v3 succeeded (36.32s raw / 30.90s mastered); Whisper failed because faster-whisper passed `metadata_errors` to PyAV 19, which removed that parameter. Rendering did not begin.
- **ROOT CAUSE:** The dispatchable workflow on `main` installs unpinned `faster-whisper`; the resolver selected the incompatible PyAV 19.x line. The upstream faster-whisper compatibility fix is merged but not yet in the PyPI release.
- **REGISTERED CHANGE:** Pin `faster-whisper==1.2.1` with `av==18.1.1` (compatible PyAV 18 line) in the actual dispatchable workflow on `main`; leave all asset, voice, rendering and QC logic unchanged.
- **GATES:** Read back both main and feature workflow definitions; verify dependency line; rerun the failed preview only after the main workflow is corrected; require real word timestamps, render, strict decode/profile/motion QC and Release publication evidence.
- **BOUNDARY:** No secrets touched, no Modal deployment, no paid services, no destructive Release changes or YouTube upload.
- **STATUS: PARTIAL** — cause confirmed; main workflow correction and runtime retest pending.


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


### Wang Deshun — master-register consolidated mistake-prevention controls — 2026-12-31

This is the mandatory top-level control record for the Wang Deshun Short. The complete chronological evidence and incident details remain in [WANG_DESHUN_PROCESS_HISTORY_AND_GUARDRAILS_20261231.md](register/WANG_DESHUN_PROCESS_HISTORY_AND_GUARDRAILS_20261231.md).

**MANDATORY BEFORE ANY NEXT EXECUTION**
1. **Register first:** add the intended change, exact branch/file, scope, acceptance gates and safety boundary to this master register and the production register before implementation.
2. **Verify exact source:** read back the real repository, branch, workflow path, commit SHA, Release tag and exact asset names. Never rely on remembered or guessed filenames/tags. The authoritative asset Release is `wang-deshun-complete-assets` (“Wang sung”); primary footage is `videoplayback.2.mp4`; six Pexels clips are secondary illustrative B-roll.
3. **Voice contract:** keep Voice Clone Benchmark v3 and the `suraj_v1` LoRA. The LoRA identity is not the WAV reference selector: builder uses `voice_name="default"`. Do not silently substitute Edge TTS/Piper or another voice. Confirm endpoint/reference-file availability through real runtime evidence, not source inference.
4. **Narration/scene parity:** verify normalized `script.md` exactly matches the concatenated narration in all 21 `film.json` scenes. Every highlight must be spoken in its own scene; never leave unsupported words such as the removed `कंडक्टर` highlight.
5. **Dependency compatibility:** pin `faster-whisper==1.2.1` with `av==18.1.1`. Do not allow an unbounded PyAV upgrade; PyAV 19 removed `metadata_errors`, causing the recorded Whisper crash.
6. **Stage gates:** do not proceed to render until assets are downloaded/probed, raw cuts are decoded and editorially checked, voice synthesis/mastering succeeds, and real Whisper word timestamps exist. Then require HyperFrames lint/render, FFmpeg mux, ffprobe profile, full decode, motion QC, SHA-256 and Release publication.
7. **Editorial integrity:** 21 sequential/equal-duration cuts are not automatically content-aware. Inspect footage and confirm each scene's selected interval actually supports the spoken sentence. Wang footage is primary; Pexels is illustrative only and must never be represented as Wang.
8. **Retry discipline:** after changing the main workflow, start a fresh manual `workflow_dispatch` run from the updated workflow. Do not rerun the old failed run because it may reuse its original workflow definition. Inspect exact attempt/job logs before retrying.
9. **Evidence discipline:** label each claim STATIC, SOURCE READ-BACK or RUNTIME. A successful commit/read-back is not a successful hosted render. Do not claim preview/full video, QC or publication until logs and actual output prove it.
10. **Safety and delivery:** free-first; no paid API, new credentials, secret-value access, billing, public YouTube upload, destructive Release changes or deletion of source assets. Preserve original Release assets. Preview only first; full production requires the user's preview approval.
11. **CRITICAL FFmpeg `afade=t=out` bug (Run `52866385211` root cause — `Too few aligned words (0)`):** NEVER use `afade=t=out:d=0.018` **without `st=<start_time>`** in `build_wang_deshun.py` (or any builder)! In FFmpeg, `afade=t=out` without `st=` defaults `st=0.0`, muting **100% of the audio after 18ms** into pure silence — which caused `faster-whisper` (`vad_filter=True`) to exit in `0.06s` with `0` words! **Exact fix:** always use `"afade=t=in:d=0.012,areverse,afade=t=in:d=0.018,areverse"` (never bare `afade=t=out`), and assert `ebur128` integrated loudness `I > -30.0 LUFS` before running Whisper.
12. **1.08x Tempo Timing Sync & 48 kHz Sample Rate:** In `build_wang_deshun.py`, `timed` (`start`, `end`, `duration`) was measured at `1.00x` BEFORE `master_broadcast_voice(..., speed=1.08)` sped the audio up (`36.32s → 30.90s`). Always apply `atempo=1.08` per segment before measuring `duration(wav)` (then call `master_broadcast_voice(..., speed=1.0)`), or scale `timed` timestamps by `master_dur / raw_dur`. (`clone_client.py` now also enforces `-ar 48000` so `loudnorm` never upsamples `.wav` to `192 kHz`.)

**CURRENT VERIFIED STATE**
- **IMPLEMENTED / SOURCE READ-BACK:** Voice selector correction (`default` with `suraj_v1` LoRA retained); spoken-highlight correction; compatible Whisper/PyAV pins on main and feature workflows; full chronological mistake-prevention history file; `clone_client.py` `-ar 48000` fix; exact `afade` + `1.08x` timing fix documented here and in `register/WANG_DESHUN_BIOGRAPHY_SHORT_20261231.md`.
- **RUNTIME EVIDENCE:** Run `52866385211` failed at Whisper (`Too few aligned words (0)` in `0.06s`) because `build_wang_deshun.py` on `feat/wang-deshun-short-20261231` still has `afade=t=out:d=0.018` without `st=`, muting all 10 preview segments to silence before mastering.
- **PENDING:** Update `videos/wang-deshun-biography/build_wang_deshun.py` on `feat/wang-deshun-short-20261231` per Rules #11–#12, then dispatch a fresh manual preview run.
- **USER REVIEW GATE:** no full render until the preview is reviewed and approved.
- **STATUS: PARTIAL.** No completed preview or final video is claimed.

**CANONICAL HISTORY:** [Detailed end-to-end history and guardrails](register/WANG_DESHUN_PROCESS_HISTORY_AND_GUARDRAILS_20261231.md).


### Wang Deshun — audio fade + 1.08x scene-timing fix — implementation evidence — 2026-12-31
- **IMPLEMENTED ON PRODUCTION BRANCH:** `feat/wang-deshun-short-20261231` builder now uses a reverse-based 18 ms end fade (no zero-origin fade-out), applies `atempo=1.08` per segment before measuring scene durations, and invokes `master_broadcast_voice(..., speed=1.0)` to avoid double speed-up. Feature-branch `clone_client.py` explicitly outputs at 48 kHz.
- **SOURCE READ-BACK:** Builder blob `652f817a6cb6168602a2500252c805fb79ba99ad`; clone-client blob `38546112e82e509dfacb6fd3eeb1c7b63f78d8dd`. Builder source no longer contains `afade=t=out:d=0.018`; reverse fade, segment tempo and speed=1.0 mastering are present. Clone-client source contains `-ar 48000`.
- **COMMITS:** Builder `c111e45ff3f914de91ace30d8a3f6076743b2e8b`; feature clone-client `47a5e8de8453e673748643163ce7da37e692f4ce`; feature production register `44bfdb5c0a8bc153752a2d51a29ca958f641750c`; feature master register `47d8da0643a57a292fdb923d0ae032e124b85e28`; canonical process history `9bb8218af00ae1778d953303f0a8fb45bcb86ab8`.
- **TEST EVIDENCE:** Static source read-back only. Python compile/audio regression, hosted Modal synthesis, Whisper word timestamps, HyperFrames render, FFprobe/full decode, motion QC and preview Release publication remain unverified.
- **SECURITY & EXECUTION-BOUNDARY:** Existing Voice Clone v3 and `suraj_v1` LoRA retained; no secret values accessed/changed, no credentials, paid API, Modal deployment, Release mutation/deletion, YouTube upload or workflow dispatch.
- **BLOCKER:** A fresh manual preview run must be started to validate non-silent audio and downstream stages. Old failed runs are not proof of the corrected source.
- **STATUS: PARTIAL** — registered, implemented, committed and source-read-back verified; runtime preview pending.


### Wang Deshun timing review — leading-silence offset correction — 2026-12-31
- **REVIEW FINDING:** The benchmark mastering chain removes leading silence with `silenceremove=start_periods=1`, including the builder's 0.20-second silent intro. Keeping scene cursor at 0.20 would leave a residual offset after the earlier speed correction.
- **IMPLEMENTED:** Set the initial scene cursor to `0.0`; scene 1 now starts at the first audible sample after the mastering chain's leading-silence removal. The 90 ms inter-scene pauses remain in the timeline. This is source-level alignment logic; exact runtime offset must still be checked against Whisper timestamps.
- **TEST EVIDENCE:** Builder read-back blob `e1ea11d3fb7f4bc3c9a61ca7be3a091cfc3c43c5` confirms cursor 0.0, reverse end fade, per-segment atempo 1.08 and master speed 1.0. Commit `8f1ee437d74b689c8dcfed85346dae2c36290b8d`.
- **STATUS:** PARTIAL — source correction committed/read back; audio/Whisper runtime alignment not yet proven.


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


## Wang Deshun — SYA YouTube upload preparation — REGISTER FIRST — 2026-12-31
- **VERIFIED SOURCE:** Full 21-scene MP4 exists in GitHub Release `wang-deshun-full`, asset `wang-deshun-full.mp4` (23,532,417 bytes; SHA-256 `f1dfa8edeee6bba4c8211cdeeff2a8de7a62e37181251e9875a66aeff31b0a71`). This is the full render, not the 23-second preview.
- **INTENT:** Prepare the existing SYA Lean GitHub Actions uploader only; do not substitute Windsor/other uploaders. User manually starts the workflow via GitHub Actions.
- **REGISTERED METADATA:** Hindi title/description/hashtags/SEO tags for Wang Deshun biography; category Education (27); made_for_kids=false. Preserve the existing resumable uploader, idempotency ledger, FFprobe QC and OAuth secrets without reading or changing secrets.
- **VISIBILITY SAFETY:** Upload as PRIVATE only. Leave publish_at empty so the workflow does not schedule public release; no public publication is authorized by this preparation.
- **INPUTS:** release_tag=`wang-deshun-full`; asset_name=`wang-deshun-full.mp4`; request_id=`WANG-DESHUN-20261231-A1`; dry_run=false.
- **IMPLEMENTATION PLAN:** Update only default inputs and category ID in `.github/workflows/sya-lean-private-upload.yml`; make publish_at optional and empty by default. Keep upload logic, credentials, QC, privacy=private, and ledger unchanged.
- **TEST EVIDENCE REQUIRED:** Read back the workflow; user-triggered Actions run must show Release asset retrieval, FFprobe QC PASS, uploader compile/dependencies, YouTube upload success, video ID/URL and idempotency ledger commit.
- **STATUS:** PARTIAL — Release asset verified; register-first plan recorded; workflow update and user-triggered upload pending.


## Wan 2.2 Modal H100 + Maya2 Voice + GitHub Actions Pipeline — VERIFIED — 2026-12-31
- **DETAIL REGISTER:** `register/WAN22_MODAL_PRODUCTION_REGISTER.md`
- **MODEL CACHE:** Persistent Modal Volume `wan22-models` (~72 GB: `Wan-AI/Wan2.2-T2V-A14B-Diffusers` + `lightx2v/Wan2.2-Lightning` 4-step high+low LoRAs). Storage FREE up to 1 TiB/mo. Always use `--skip-download` & `--detach`.
- **VERIFIED BENCHMARKS (H100 SXM5 @ `$0.001192/sec`):**
  - `mini_3clips_360p` (`ap-kBHrnvwNeo9rD8vL6UaJNq`): 3×5s `352×640`, avg `11.09s/clip`, total `137.41s` = **`$0.1638`** (~₹15.4).
  - `doc_1min_360p_to_1080p` (`ap-cjxlThdioExc1zXeZPXGJT`): 12×5s `352×640` → `1080×1920@30fps`, avg **`9.19s/clip`** (`~$0.0108`), total `242.32s` = **`$0.2888`** (~₹27), peak VRAM `73.2 GB`.
- **TRANSFER & AUDIO WORKFLOW (No Persistent Server):**
  - Wan 2.2 outputs silent video only. Compact raw `wan22_doc_raw_352x640.mp4` (`3.9 MB`) was pulled via `modal volume get`, pushed to `main` (`1710ab1`), voiced with Maya2 (`MODAL_VOICE_URL`, 12 Hindi lines) + ambient drone bed (`-14 LUFS`, `AAC 192k`), upscaled to `1080×1920@30fps`, and published via GitHub Actions.
- **ACTIONS RUN:** `52898534532` (`success`).
- **GITHUB RELEASE:** `https://github.com/sanskaroot/root-media-cloud/releases/tag/wan22-doc-1min-voiced`
  - Direct MP4: `wan22-doc-1min-voiced-1080x1920.mp4` (`30,741,323 bytes`).
- **CLEANUP:** All temporary Modal apps (`wan22-doc-downloads`, `wan22-doc-1min-360p`, `wan22-lightning-batch-test`) are `stopped`.
- **STATUS:** **DONE / VERIFIED**.



## Antigravity source video + Maya2 Native v4.0 voice replacement — 2026-12-31

**User-requested outcome**
- Take the existing 30.7 MB vertical source video from Release `wan22-doc-1min-voiced` (`wan22-doc-1min-voiced-1080x1920.mp4`; 30,741,323 bytes).
- Replace/mute its entire existing audio track; do not mix the old narration back in.
- Use the already-generated full-length Maya2 Native v4.0 Hindi narration from Release `plant-thoughts-maya2-tts` (`plant-thoughts-maya2-hindi-tts.mp3`; 1,660,076 bytes).
- Never trim, speed up, or shorten the narration. Extend/loop the source video as needed to cover the full narration duration.
- Publish the final MP4 to a new GitHub Release, not an Actions artifact.

**Execution design**
- GitHub Actions + FFmpeg only; no Azure, paid APIs, new credentials, or local laptop rendering.
- Download exact source assets by release tag and exact asset filename.
- Probe both inputs; fail closed if either stream is missing or audio duration is invalid.
- Loop video frames as needed and map only source video + new Maya2 audio; discard original audio completely.
- Encode final MP4 with H.264/AAC, retain source frame size, 30 fps, yuv420p; set output duration from the full narration duration.
- Run ffprobe and full decode QC; publish final MP4 + QC JSON to release tag `antigravity-maya2-revoice-final`.
- Workflow is triggered by its own first commit on main and also supports manual dispatch.

**Acceptance / evidence**
- Final duration must cover the full Maya2 narration; narration must remain at original speed and complete.
- Final MP4 must have exactly one video stream and one new audio stream; original source audio must not be mapped.
- No output release is claimed until the Actions run and release asset are verified.

**Status at registration:** REGISTERED — implementation and execution pending.


## SYA uploader correction — Maya2 revoice target — 2026-12-31
- **ROOT CAUSE:** Previous SYA run 52925685287 used stale default Release wan22-doc-1min-voiced and old asset; the idempotency ledger returned IDEMPOTENT_SKIP and old YouTube ID WxABK83a_tA.
- **CORRECTION:** Updated only the existing .github/workflows/sya-lean-private-upload.yml dispatch defaults to Release tag antigravity-maya2-revoice-final, asset antigravity-maya2-revoice-final.mp4, and fresh request ID MAYA2-REVOICE-20261231-B1.
- **PRESERVED:** Existing SYA uploader script, resumable upload, ledger, FFprobe QC, OAuth secrets, category, metadata, and PRIVACY_STATUS=private. No new uploader or credentials.
- **COMMIT:** f7ef2d4ecef7ab2b5c3104b853219834712bde29.
- **DISPATCH LIMITATION:** Available GitHub connection supports repository file writes and Actions reads/reruns, but does not expose workflow_dispatch. No new upload has been started from this chat. User must open the existing workflow and press Run workflow once; corrected defaults are prefilled.
- **VERIFY AFTER RUN:** Require exact new Release + asset, FFprobe QC PASS, UPLOAD_SUCCESS with new video ID, LEDGER_RECORDED, and YouTube privacy private. Do not accept IDEMPOTENT_SKIP as a new upload.
- **STATUS:** PARTIAL — workflow defaults corrected and committed; actual YouTube upload pending manual dispatch.


## YouTube Master Upload Register — 2026-12-31
- **MASTER PROCEDURE:** `register/YOUTUBE_MASTER_RELEASE_TO_SYA_UPLOAD.md` — canonical line-by-line agent instructions for GitHub Release → existing SYA uploader → YouTube, including exact asset selection, metadata, request IDs/idempotency, owner dispatch, QC, verification, security boundaries, and reporting.
- **REGISTER-FIRST RULE:** Read the master procedure and the video's production register before every upload. Exact Release tag + exact MP4 asset filename are mandatory; never select “latest” or trust stale defaults.
- **REUSED PATH:** `.github/workflows/sya-lean-private-upload.yml` + `tools/youtube-uploader/upload.py`; resumable upload, FFprobe QC and durable default-branch ledger are reused. No alternate uploader.
- **VISIBILITY/SCHEDULING FACT CHECK:** Client supports private/unlisted/public; public requires exact `APPROVE_PUBLIC_PUBLISH`. It supports future timezone-aware `publish_at`, uploaded privately with YouTube `publishAt`. However, current workflow YAML hardcodes `PRIVACY_STATUS=private` and does not yet expose a visibility input. Three-mode workflow UI is explicitly pending; do not claim it is ready until existing workflow is updated and read back.
- **KNOWN FAILURE/CORRECTION:** Run `52925685287` selected stale Release `wan22-doc-1min-voiced` and old MP4, then returned `IDEMPOTENT_SKIP` with old video ID `WxABK83a_tA`. Corrected source selection is exact Release `antigravity-maya2-revoice-final` + asset `antigravity-maya2-revoice-final.mp4` and fresh request ID `MAYA2-REVOICE-20261231-B1`; do not reuse prior request IDs or accept IDEMPOTENT_SKIP as a new upload.
- **OWNER GATE:** Agent prepares/prefills inputs; owner presses Run workflow if agent lacks dispatch permission. Verify exact run logs, FFprobe QC, `UPLOAD_SUCCESS`, new video ID, `LEDGER_RECORDED`, and actual privacy/schedule state. A configured workflow or green run alone is not upload proof.
- **DETAIL REGISTER COMMIT:** `1f4ff6b73548f9ae3bb9843dfa45847014f84889`.
- **STATUS:** Master procedure registered. Existing script/workflow baseline inspected. Three-mode workflow input remains a clearly recorded enhancement; current Maya2 upload still requires owner dispatch and success-log verification.

## Maya2 Native v4.0 TTS + Antigravity re-voice — verified master procedures (2026-12-31)
- **TTS MASTER:** register/MAYA2_NATIVE_V4_TTS_MASTER_REGISTER.md — locked Maya2 Native v4.0 / suraj_maya2 / Hindi profile, exact Modal endpoint usage, mastering at speed=1.0, WAV/MP3 validation, decode QC, SHA and Release publication procedure.
- **TTS EVIDENCE:** run 52906412423 GREEN; 69.105s MP3, 48kHz mono, 1,660,076 bytes, decode QC PASS; SHA-256 e13a4782f27e32e08871882ee9843bc1b59ffc121659fba6863f3e0697a27ef6; Release plant-thoughts-maya2-tts.
- **RE-VOICE REGISTER:** register/ANTIGRAVITY_VIDEO_MAYA2_REVOICE_20261231.md updated from pending to GREEN with run 52924995759 evidence.
- **RE-VOICE EVIDENCE:** 69.105s narration preserved at speed 1.0; old source audio not mapped; visual source looped; final 69.133s H.264 1080x1920 30fps + AAC 48kHz mono; full decode PASS; output 35,816,344 bytes; Release antigravity-maya2-revoice-final.
- **WORKFLOWS REUSED:** .github/workflows/maya2-plant-thoughts-tts.yml and .github/workflows/antigravity-maya2-revoice.yml. Client reused: explainer-engine-v6/voice-clone-modal/clone_client.py.
- **BOUNDARIES:** Existing Modal endpoint and existing GitHub secret only; no Azure, paid API, new credentials, local render, voice retraining, source audio reuse or YouTube upload implied.
- **KNOWN CORRECTION:** Do not use generic CLI defaults; they differ from proven production profile. Use exact suraj_maya2/Hindi parameters and speed=1.0. Do not shorten/speed narration to fit visuals; extend visuals instead.
- **COMMITS:** TTS master register 585e9e4861416dd3d29132059398e0ba5be58da5; re-voice register 6cff65c8642ee16a39ef9be26618bfe084a8d3f8.
- **STATUS:** Both generation and re-voice workflows independently inspected via job logs; both completed successfully. Register updates complete.

## Maya2 Native v4.0 TTS benchmark + Release video re-voice — consolidated handoff — 2026-12-31
- **READ FIRST (TTS):** `register/MAYA2_NATIVE_V4_TTS_MASTER_REGISTER.md` — locked Modal endpoint, `suraj_maya2`, Hindi, synthesis parameters, broadcast mastering speed=1.0, validation and Release publication.
- **READ SECOND (RE-VOICE):** `register/ANTIGRAVITY_VIDEO_MAYA2_REVOICE_20261231.md` — exact Release input pair, remove old audio, preserve complete TTS, loop visuals, FFmpeg render, QC and Release publication.
- **TTS VERIFIED:** run `52906412423`; Release `plant-thoughts-maya2-tts`; asset `plant-thoughts-maya2-hindi-tts.mp3`; 69.105s; 48 kHz mono; 1,660,076 bytes; SHA-256 `e13a4782f27e32e08871882ee9843bc1b59ffc121659fba6863f3e0697a27ef6`; full decode PASS.
- **RE-VOICE VERIFIED:** run `52924995759`; implementation commit `cac765865cbc7f5c4d5fba428a8b72621d814ded`; Release `antigravity-maya2-revoice-final`; asset `antigravity-maya2-revoice-final.mp4`; 69.133s; H.264 1080x1920 30fps + AAC 48kHz mono; 35,816,344 bytes; full decode PASS; old audio not mapped; narration untrimmed and speed unchanged.
- **AGENT RULE:** exact Release tag + exact asset; read both detailed registers; reuse the same Modal endpoint/client and voice profile; don't use generic CLI defaults; don't trim or speed narration; never map original audio; loop/extend visuals; publish final MP4 and QC JSON to Release; read back assets and update registers.
- **KNOWN ERRORS:** generic CLI defaults can change voice; old Release/default selection can pick stale video; reusing request IDs causes `IDEMPOTENT_SKIP`; workflow green alone is not upload proof. Each correction is documented in the detailed registers and YouTube master register.
- **YOUTUBE HANDOFF:** `register/YOUTUBE_MASTER_RELEASE_TO_SYA_UPLOAD.md`; upload is separate from video Release. Require exact source, fresh request ID, owner Run workflow when dispatch is unavailable, `UPLOAD_SUCCESS`, new video ID and `LEDGER_RECORDED`.
- **REGISTER COMMITS:** TTS detail `907c99a49eff73da841ff95779c12b1f32bb9af1`; re-voice detail `89ab01a110c11e1737a2fb5d9eb2d20d324ec8cd`.
- **STATUS:** GREEN — TTS and re-voice evidence/registers cross-linked. YouTube upload remains separately gated and is not claimed complete.


## 20 Fruits — world-class educational film / Explainer Engine v7.4 — 2026-12-31

**Owner request:** Produce an original, world-class Hindi-English educational film based on the structural and visual analysis of https://youtu.be/0YS0J3e-7vo. User explicitly asks ChatGPT to make the video, not merely provide a prompt.

**Canonical repository:** `sanskaroot/root-media-cloud`, branch `main`.
**Registered engine candidates inspected:** `explainer-engine-v7/chatgpt-god-v7-4` and `explainer-engine-v7/meta-muse-v7-4`.
**Master operating instructions:** `Agent.md` (read before production).
**Reference duration:** 341 seconds; 20 fruit lessons; alternating whiteboard spelling/translation and real-world presenter demonstration.

**Creative direction:** Preserve the learning structure, not source footage or presenter identities. Produce original fruit illustrations, original presenter footage/characters, accurate English spelling and Hindi translations, warm child-friendly narration, lively but restrained transitions, orchard/farm demonstrations, and professional sound mix. Do not make a slideshow. Target landscape 16:9 to match the reference unless engine evidence proves a technical limitation; 1920x1080 at 30fps preferred. If a registered v7.4 engine has a verified limitation, report it before changing the target.

**Fruit sequence:** Strawberry/स्ट्रॉबेरी; Cherry/चेरी; Lychee/लीची; Kiwi/कीवी; Mango/आम; Guava/अमरूद; Apple/सेब; Banana/केला; Pineapple/अनानास; Papaya/पपीता; Pomegranate/अनार; Pear/नाशपाती; Coconut/नारियल; Peach/आड़ू; Java Plum/जामुन; Custard Apple/सीताफल; Orange/संतरा; Grapes/अंगूर; Watermelon/तरबूज; Muskmelon/खरबूजा.

**Voice reuse:** Read `register/MAYA2_NATIVE_V4_TTS_MASTER_REGISTER.md` and reuse the existing Maya2 Native v4.0 voice profile only if appropriate for this children's educational delivery. Locked baseline is `suraj_maya2`, Hindi, existing Modal endpoint, parameters documented in that register, and mastering speed=1.0. Do not invent a child voice or change the locked voice profile silently. If a distinct presenter voice is required, use a registered existing free route or document the limitation; no new credentials or paid services without approval.

**YouTube upload:** Separate from video production. If requested later, follow `register/YOUTUBE_MASTER_RELEASE_TO_SYA_UPLOAD.md`; exact Release + asset selection and owner dispatch gate apply.

**Execution order:** Read `Agent.md`, relevant v7.4 builder/engine files and successful workflow evidence; create `videos/20-fruits-world-class/` with `script.md`, `storyboard.md`, `design.md`, `credits.md`, asset manifest and production builder; reuse the registered engine rather than creating a parallel renderer; run cloud production, inspect scene snapshots, render and full QC; publish final MP4 + QC to a dedicated GitHub Release; update this register with actual run, asset, size, duration, SHA-256 and QC evidence.

**Cost/security boundary:** Free-first. Existing GitHub Actions, FFmpeg, registered assets and already-configured credentials only. Do not incur paid generation charges, add credentials, expose secrets, or make paid model calls without an explicit priced approval. Do not claim a finished video until the final MP4 is produced and decoded successfully.

**Known execution boundary:** The connected GitHub interface can read and write repository files and inspect Actions runs, but does not provide workflow dispatch. Do not claim a workflow was started unless an actual run appears. If the production workflow cannot auto-run from a registered safe trigger, provide the exact owner Run workflow step and report that as the blocker.

**Status at registration:** REGISTERED — production implementation, cloud render and final MP4 QC pending.


**Production package created — 2026-12-31**
- Project folder: `videos/20-fruits-world-class/`.
- Files committed: `script.md` (original bilingual script + spelling locks), `storyboard.md` (20 paired board/farm lessons), `design.md` (visual/audio/typography direction), `credits.md` (asset provenance and licensing rules), `production-register.md` (execution gates).
- File commits: script `3beafdc9a60cad6cce1c8fe04308afe864708178`; design `530447638c683cc5a8cb950605c62219b6e0ebb1`; storyboard `c9cebdab5b3cc5946c9c4814c82ed1a9fe2c0436`; credits `aef4e6e5320a7e2b253fd59bfd83268386a42504`; production register `196e5ff0ba8b10a2fe8495a094f9c23bce6f8c7d`.
- No visual assets generated, no render workflow created or dispatched, and no final MP4 exists yet. Do not report video production as complete.
- The current v7.4 workflow inspected is vertical 720×1280 and project-specific; the final 16:9 target and reuse path must be resolved from engine code and source aspect-ratio evidence before production.
- **Status:** PARTIAL — MASTER_REGISTER and production package committed; actual engine integration, original visual asset production, cloud render, QC and final MP4 pending.


**Wan 2.2 route audit — 2026-12-31**
- Inspected `.github/workflows/wan22-doc-1min-voiced.yml`, `tools/wan22-modal/build_wan22_doc_voiced.py`, and its checked-in raw input.
- Confirmed this workflow is incompatible with the requested 5:41 / 20-fruit film: it consumes a fixed 1-minute 352×640 raw clip and a fixed 12-line nature-science narration, then outputs 1080×1920. It cannot render the current fruit storyboard as-is.
- Its workflow notes state approximately US$0.29 Modal H100 cost for that separate one-minute source. No paid call was made; user has not approved a paid generation budget.
- Connected GitHub tools do not expose workflow dispatch. No Actions run was started and no final MP4 exists.
- Production register updated with this evidence at commit `1e6ca76fb56f87dd191fdc5e99c2ba1e4eb65420`. **Status remains PARTIAL/BLOCKED at rendering gate** until a compatible registered v7.4 pipeline and original assets can be run, with paid spend separately approved if needed.


## 20 Fruits World-Class — Explainer Engine v7.4 production — 2026-12-31
- User approved use of the existing Maya2 Native v4 voice endpoint at minimal generation cost and requested original SVG fruit figures; engine is locked to Explainer Engine v7.4.
- **IMPLEMENTED:** Project-specific 16:9 adapter in `videos/20-fruits-world-class/build_fruits_v7_4.py`, 20 original SVG fruit illustrations and GSAP timeline adapter in `fruit_engine.js`, plus `.github/workflows/20-fruits-world-class-v7-4.yml`.
- **INTEGRATED:** Registered Maya2 Native v4 client, existing Meta Muse v7.4 GSAP/HyperFrames architecture and FFmpeg.
- **Commits:** builder `d2d9ed67c166a432edf748fc2ddb7ed9922e1a04`; scene engine `deb5730e9c03ca86f991b8a10b6c609318da396e`; workflow `7037e2159bf2b4089675ed2a9cfc41055a1d6438`.
- **TEST EVIDENCE:** Workflow ID `475535654`; push run `52951477538`; render job `163941939590` observed in progress. Final MP4 and QC are not yet verified.
- **SECURITY:** Existing repository secrets only; no secret values committed/logged; no paid visual API.
- **Status:** PARTIAL — cloud render pending. Do not mark complete until the MP4, full-decode, codec/resolution, motion QC, Release asset and SHA-256 are verified.


## 20 Fruits v7.4 — failure root cause and repair — 2026-12-31
- Run `52951477538` failed at Maya2 narration segment 1. Dependency installation succeeded. The runner log proves `MODAL_VOICE_URL` had a literal backslash before `https` because the workflow YAML contained escaped GitHub expression syntax, causing Python `URLError: unknown url type: \\https`.
- Corrected secret expression interpolation; changed voice alias to the proven `default` used by the previous successful v7.4 production; added safe HTTPS/key preflight.
- Fix commits: workflow expression `8070ae62e4b35789106c42494cd91e67b16557ea`; Maya2 voice profile `9b73d6a0f993ae8143a0f56ee44264cba85ee090`; preflight/retrigger `a669d10bcc85373f7a17f353be087dfa6e584474`.
- Status PARTIAL: confirmed cause fixed and committed; corrected rerun has not yet been observed. No final MP4/QC claim.


## HyperFrames lint root-cause repair — 2026-12-31
- **Observed failed run:** GitHub Actions run #4, ID `52953945164`, job `render` / ID `163950821708`.
- **Confirmed passed stages:** renderer/audio dependency installation; Maya2 endpoint preflight; all 22 Maya2 Native v4 voice segments; voice mastering; 20-fruit SVG manifest validation (156.652 seconds of measured voice duration).
- **Exact failure:** HyperFrames lint reported `invalid_parent_traversal_in_asset_path` because the generated HTML referenced GSAP using `../../explainer-engine-v7/meta-muse-v7-4/node_modules/...`; and `font_family_without_font_face` because Noto Sans Devanagari was used without a bundled @font-face declaration.
- **Root-cause repair committed:** builder now references project-local `assets/vendor/gsap.min.js` and declares the bundled Devanagari WOFF2 via @font-face; voice manifest identity corrected to the proven `default` alias. Workflow installs the font package and copies GSAP + font into the project assets before generation/lint.
- **Commits:** builder `969fac6e4e668970f19cb216588df4258a9bb71b`; workflow `67add2197575e700355aacb89c4029321b8c7eb5`.
- **Execution boundary / current status:** the available GitHub integration exposes workflow-run read and failed-job rerun, but no workflow-dispatch action. Re-running the old failed job would use the old commit and repeat the same lint failure, so it was not retried. Commit-associated workflow query returned no run yet; the new files are committed, but the repaired workflow has not been executed. **Status: PARTIAL — awaiting a run of the repaired commit.**


## 🔴 NON-NEGOTIABLE COST-PROTECTION WARNING — GENERATE ONCE, REUSE ALWAYS
**MANDATORY. THIS RULE OVERRIDES ANY WORKFLOW DEFAULT THAT WOULD REGENERATE AN ALREADY-COMPLETED PAID ASSET.**

1. **ONE successful generation = one billable generation only.** Once a voice segment, complete voice track, paid/generated visual, clip, or any other generated production asset has been successfully created, save it immediately and treat it as the canonical reusable source. Never generate the same asset again merely because a later engine, lint, render, mux, QC, upload, or workflow stage failed.
2. **Failure downstream is NOT permission to regenerate upstream.** If the video engine fails after voice generation, resume from the saved voice and rerun only the failed downstream stage. Do not call Maya2/Modal TTS again. Likewise, do not regenerate completed paid visuals or other completed assets because an unrelated stage failed.
3. **Persist before proceeding.** As soon as generation succeeds, persist every individual segment/file (not only the final combined output), its manifest, generation parameters/voice identity, duration, and SHA-256 in durable, retrievable storage. Verify the persisted files before starting rendering. A temporary runner workspace alone is not durable storage.
4. **Cache-first, hash-verified resume is compulsory.** At every retry, first locate the matching cache and validate project/script identity, voice/provider/profile/settings, file existence, and hashes. Reuse all valid assets. Generate only genuinely missing segments, and only when the user has explicitly authorized the required generation/cost. Never regenerate a complete valid cache.
5. **No silent repeat charges.** If the cache is missing, inaccessible, incomplete, mismatched, or corrupt, STOP the paid-generation step and report the exact missing/corrupt items. Attempt recovery from the previous run/artifact/release first. Ask for explicit user approval before any paid regeneration. A retry button, workflow rerun, timeout, or engine failure is not user approval.
6. **Render-only retries must be enforceable.** Provide a no-TTS / reuse-existing-assets mode for retries. In that mode, the workflow must fail closed if the required cached assets are unavailable; it must never fall back to paid TTS automatically.
7. **Register evidence.** Record cache location, asset count, manifest/hash verification, reuse-versus-new-generation counts, and the run/commit evidence in both the project production register and MASTER_REGISTER. Never claim durable caching until a subsequent run has actually retrieved and reused the cache successfully.

**ABSOLUTE PROHIBITION:** Repeatedly paying to create the same voice/audio/visual asset is wasteful and forbidden. **GENERATE ONCE → SAVE DURABLY → VERIFY HASH → REUSE ON EVERY RETRY.** Any exception requires the user's explicit, informed approval before the generation call.


## 20 Fruits — split voice-first production and durable Release cache — 2026-12-31
- **USER-DIRECTED EXECUTION ORDER:** Voice generation must complete and be durably published before any video render workflow starts. Never run voice and render together.
- **RECOVERY ATTEMPT:** Queried GitHub Actions artifacts for prior successful-voice run `52953945164` and subsequent failed run `52955769937`; both returned zero artifacts. Repository Release inventory contained no matching 20-fruit Release. The 22 segments from the earlier successful TTS step therefore could not be recovered from currently accessible GitHub storage.
- **IMPLEMENTED:** Replaced `.github/workflows/20-fruits-world-class-v7-4.yml` with a voice-only workflow. It runs the registered Maya2 Native v4 client, checks 22 individual WAV segments + mastered narration + music + scene manifest, fully decodes all audio, writes SHA-256 evidence, and publishes the canonical cache to dedicated Release `20-fruits-world-class-voice-v1`.
- **DURABILITY:** Release is the canonical source; workflow also uploads an independent 90-day Actions artifact. The voice workflow refuses to overwrite an existing canonical Release, preventing accidental duplicate generation.
- **RENDER GATE:** No render workflow is started by this change. A separate render-only workflow will be committed/triggered only after the voice Release and all assets/hashes are read back and verified. Render retries must download this Release and must not call Maya2.
- **INTEGRATED/REUSED:** Existing `build_fruits_v7_4.py`, `clone_client.py`, Maya2 Native v4 endpoint/secrets, FFmpeg and GitHub Release. No new provider, renderer, secret or billing service.
- **TEST EVIDENCE:** Workflow file committed at `57c9fe3dfb1cb35f24646f760430d8b5722fe3b8`; blob SHA `dca4e3f4ce6490674729f3ff1f66c870d88151c3`. Commit-associated workflow run query currently returned no run; no voice call, Release or rendering is claimed yet.
- **SECURITY & EXECUTION-BOUNDARY:** Endpoint URL/API key remain GitHub Secrets only; preflight checks shape/presence without printing values. No TTS is run by render in this phase. User explicitly authorized one regeneration only if recovery failed.
- **STATUS:** PARTIAL — voice-only workflow implemented; waiting for actual run, 22-file generation, Release upload and readback verification. Rendering is intentionally not started.


## 20 Fruits — verified voice cache and separate render stage — 2026-12-31
- **VOICE STAGE GREEN:** GitHub Actions run 52957028429 completed successfully; job 163960426808 passed the 22-segment Maya2 Native v4 generation, full audio validation, SHA-256 manifest, Release publication, and independent Actions backup steps.
- **DURABLE CACHE:** Release tag `20-fruits-world-class-voice-v1` is published with 27 assets: 22 individual WAV segments, `voice_mastered.wav`, `bgm.m4a`, `reel_data.json`, `voice_manifest.json`, and `voice-sha256.txt`. Release metadata readback confirms the 27 assets. No voice regeneration is authorized or needed for rendering.
- **MEASURED VOICE DURATION:** 156.652 seconds (2:36.652), from the successful voice workflow log. This differs from the earlier 05:41 target; do not stretch narration or invent silent padding. Render visuals to the exact measured narration timeline and report the actual final duration.
- **NEXT IMPLEMENTATION:** Add a render-only workflow that downloads this exact Release, reconstructs the cache paths, verifies every SHA-256 entry before use, and runs Explainer Engine v7.4 / Meta Muse + HyperFrames + GSAP with FFmpeg finishing and full-decode/motion QC. No Modal voice secrets, no TTS calls, no voice fallback.
- **FAIL-CLOSED RULE:** If Release download, asset count, manifest, or any hash check fails, stop before rendering. Never invoke the voice builder or Maya2 during the render stage.
- **Current status:** Voice GREEN; render implementation pending. No MP4 or final video QC is claimed yet.


## 20 Fruits — COMPLETE VOICE → VIDEO → MUX production record + mandatory repeatable SOP — 2026-12-31

### Final run evidence
- **VOICE RUN GREEN:** Actions run `52957028429`, job `163960426808`; 22 Maya2 Native v4 segments generated, audio validated, hashes generated, canonical voice Release published.
- **VOICE CACHE:** Release `20-fruits-world-class-voice-v1`, 27 assets (22 individual WAV segments + mastered narration + BGM + reel data + voice manifest + SHA-256 manifest). This is the immutable canonical input for render and retries.
- **RENDER RUN GREEN:** Actions run `52959629359`, job `163969026692`; all 12 main steps passed: checkout, runtime setup, voice Release download, SHA-256 and manifest verification, renderer asset install, composition prep, HyperFrames lint/render, FFmpeg mux, full decode/motion QC, MP4/QC Release publish, and evidence artifact upload.
- **FINAL RELEASE:** `20-fruits-world-class-v7-4` — https://github.com/sanskaroot/root-media-cloud/releases/tag/20-fruits-world-class-v7-4
- **MP4:** `20-fruits-world-class.mp4`, Release asset size 12,498,545 bytes. Video SHA-256 from run log: `72fd5c2e1656c8f427f5c32f48505e7bd7d44029b683859c080b5d3dbf8b729b`.
- **QC:** 1920×1080, 30/1 fps, H.264, AAC; duration 156.667 sec; mastered voice 156.652 sec; full FFmpeg decode PASS; 157 one-fps samples; mean frame absolute-difference 1.593 (threshold >1.0 passed). HyperFrames lint: 0 errors, 0 warnings. Artifact `20-fruits-world-class-render-evidence`, ID `18326738810`, contains MP4 + ffprobe + motion QC + SHA evidence.
- **QC LIMIT:** The motion metric is an automated coarse motion check, not a semantic or human visual review. It does not prove every fruit illustration, spelling, Hindi label, scene order, pronunciation, or timing is visually correct. Keep human content review separate before public publishing.
- **DURATION RECONCILIATION:** The real measured narration is 156.652 sec, not the earlier 05:41 planning target. Final video is 156.667 sec. Do not time-stretch speech or add fake silence just to meet a stale duration estimate; storyboard/script timings must be reconciled against actual narration before the next production.

### Canonical mandatory SOP — apply to EVERY narrated video
1. **REGISTER FIRST:** Read MASTER_REGISTER, the project production register, script, storyboard, design, credits and previous successful workflow. Write a scoped plan, file paths, asset inventory, provider/model/profile, expected output, QC gates, cost boundaries and recovery plan before implementation. Never start generation before this preflight.
2. **SCRIPT LOCK:** Confirm the final script, language, pronunciation, segment count, scene mapping, captions/text, and target aspect ratio. Validate planned runtime against expected speech duration. Freeze a script/version hash and associate it with the voice cache.
3. **VOICE STAGE ONLY:** Run voice generation in a dedicated voice-only workflow. Do not start video rendering in the same workflow or concurrently. Use only the registered provider/profile and already approved secrets. Validate every segment, count, ordering, duration, silence/clipping and mastered track. No renderer work is allowed in this stage.
4. **SAVE VOICE DURABLY BEFORE VIDEO:** Publish every individual segment, mastered voice, BGM (if applicable), voice manifest, reel/scene manifest, provider/profile metadata, duration and SHA-256 list to a canonical versioned GitHub Release. Upload a separate Actions artifact backup. Read back the Release and verify expected asset count, non-zero sizes, manifest identity and every hash. A green TTS step alone is not a durable-cache pass.
5. **VOICE GATE:** Only after the canonical Release readback and all hashes pass may the render stage be committed/triggered. If any voice asset is missing, inaccessible, mismatched or corrupt, stop. Recover the existing asset first. Do not regenerate or overwrite a complete canonical cache.
6. **VIDEO STAGE ONLY:** Use a separate render-only workflow. Download the exact voice Release, restore canonical project paths, verify all hashes and manifest identity before any rendering. This workflow must not contain TTS calls, Maya2/Modal secrets, TTS fallbacks or an upstream builder invocation that silently generates voice. Fail closed when cache checks fail.
7. **VISUAL RENDER:** Build the composition from the locked storyboard and 20-fruit/scene manifest. Use the registered Explainer Engine v7.4 / Meta Muse + HyperFrames + GSAP and FFmpeg finishing; use project-local vendor assets and declared/bundled fonts. Keep render workers conservative and output settings explicit. Run lint before render.
8. **MUX ONLY AFTER BOTH ARE READY:** Combine the separately generated, hash-verified narration with the independently rendered silent video and BGM in a distinct FFmpeg mux step. Use narration as the authoritative timeline and avoid stretching speech. Validate audio mapping, levels, sample rate, sync and final duration.
9. **QC BEFORE RELEASE:** Require HyperFrames lint, ffprobe codec/resolution/fps/duration, full FFmpeg decode, audio presence and duration sync, motion sampling, file size and SHA-256. Check expected scene count and content mapping. Record automated QC limits and require human visual/listening review for content accuracy.
10. **PUBLISH AND REGISTER:** Publish the final MP4 and QC JSON/hash evidence to a separate versioned Release. Upload a separate Actions evidence artifact. Read back Release assets and record run IDs, job IDs, commit SHAs, release tag, MP4 size, duration, codecs, hashes, QC outcomes and remaining review limitations in BOTH registers.
11. **RETRY RULE:** Retry only the failed stage. A render/lint/mux/QC/upload failure must never invoke voice generation again. A voice-stage retry must first check the existing canonical cache and reuse every valid segment. Any truly missing paid segment requires explicit user approval before generation. Never overwrite a canonical Release silently.
12. **FINAL REPORT:** Use IMPLEMENTED / INTEGRATED / REUSED / TEST EVIDENCE / SECURITY & EXECUTION-BOUNDARY / SHA / BLOCKERS. Status GREEN/PARTIAL/BLOCKED must match evidence. Never say “video ready” until MP4 Release and QC are verified.

### Previous mistakes and prevention — do not repeat
- **GitHub expression escaping:** Earlier secret expressions had a literal leading backslash, producing malformed URL `\\https` and `URLError: unknown url type`. Use native GitHub Actions `${{ secrets.* }}` expression syntax exactly; validate HTTPS and key presence without printing values.
- **Unverified voice alias:** Earlier new alias failed; use the previously proven registered Maya2 Native v4 alias `default`, not a guessed profile.
- **HyperFrames asset path:** Earlier lint failed `invalid_parent_traversal_in_asset_path` due to a path traversing outside project assets. Copy GSAP into project-local `assets/vendor/gsap.min.js` and reference it locally.
- **Missing Devanagari font face:** Earlier lint failed `font_family_without_font_face`. Bundle the Noto Sans Devanagari WOFF2 and declare a matching `@font-face`.
- **Wrong npm working directory:** An earlier combined workflow attempted npm install in `assets/vendor` without a package.json and failed ENOENT. Install dependencies into a known temporary prefix or a directory with a real package.json; copy only required built assets into the project. Do not run npm install in asset output folders.
- **Voice cache lost on failed combined workflow:** Earlier successful voice output was not recoverable from the available run artifacts/releases. Therefore voice generation and rendering are permanently split, and voice is durably released + hash-verified before rendering.
- **Duration mismatch:** Old plan target 05:41 did not match actual voice duration 156.652 sec. Measure voice duration before scene timing; voice timeline is authoritative unless user explicitly approves a different narration edit.
- **No repeat billable work:** Do not rerun paid TTS because render failed. Do not claim cache safety unless a later run actually downloads and hash-verifies it. Current render run did exactly that.

### Current result
- **STATUS: GREEN —** voice generation, durable Release, separate render, mux, automated QC and final Release all succeeded.
- **Remaining:** human content/visual/listening review is not evidenced by automated CI and remains distinct from technical QC.
- **Register rule:** This SOP is mandatory for every future video production in Root Media Cloud, not only this 20-fruit project.


## Howrah Bridge — 3D documentary Shorts production — 2026-12-31

**User request:** Use reference YouTube Short `https://youtube.com/shorts/K5PDMwlRCdc` to extract its subject/story, create a stronger original Hindi adaptation, generate narration with the owner's existing Maya2 voice, and produce a cinematic 3D documentary Short in 10-second visual chunks using the registered Explainer Engine v7.4 workflow.

**Reference identification / transcript evidence**
- Video ID: `K5PDMwlRCdc`; title: “How we Damaged Howrah Bridge? (3D)” by Professor Of How; duration 91 seconds; original caption language Hindi.
- Transcript retrieval succeeded through the connected YouTube transcriber (one credit used; 27 credits remained after submission). Original full transcript is retained as research evidence in the current production context, not copied into this repository.
- Copyright boundary: do not reproduce the reference narration verbatim. Produce a genuinely original script, preserving only the underlying factual subject and independently verified facts. Do not copy the reference's brand/product promotion or distinctive phrasing.

**Fact-check and editorial guardrails**
- 2010–2013 news reports citing Kolkata Port Trust officials describe corrosion of protective steel hoods/covers at the bases of Howrah Bridge hangers, reportedly from 6 mm to about 3 mm, with paan/gutkha-laced spit identified as a contributing cause. Attribute the historical measurement to those reports; do not state it as a current inspection result.
- The bridge has 78 hangers (39 on each side); protective covers were later replaced/protected with fibreglass. Avoid claiming the whole bridge was about to collapse or that the hanger structure itself was proven to have lost half its thickness.
- Areca nut and smokeless tobacco are carcinogenic hazards; oral submucous fibrosis is a recognised potentially malignant oral condition. Do not imply every user develops it.
- No brand endorsement, product placement, or unsupported 2 mg/3–4 month cessation promise. Give the Indian National Tobacco Quitline number 1800-112-356 and advise clinical guidance for nicotine-replacement therapy.
- Research references: Indian Express (2013), Telegraph India (2010), Business Standard (2023), IARC/NCBI IARC Handbook (2023), MoHFW National Tobacco Control Programme, and WHO FCTC smokeless-tobacco FAQ. Source links are in the project credits file.

**Locked production approach**
- Repository: `sanskaroot/root-media-cloud`; default branch `main`.
- Engine: Explainer Engine v7.4 / HyperFrames + GSAP + FFmpeg finishing; use actual 3D scene assets (Blender/Three.js) for bridge structure, hanger assemblies, corrosion macro, and anatomical/health explainer scenes.
- Shorts: 9:16, 30 fps; 10-second visual scene blocks, one distinct scene per narration sentence/idea; final duration follows measured narration, not a guessed runtime.
- Voice: existing Maya2 Native v4 profile `suraj_maya2`, Hindi, seed 42, exaggeration 0.45, cfg_weight 0.55, temperature 0.65; existing broadcast mastering at speed 1.0. Do not retrain, re-register, change provider, or regenerate voice during render retries.
- Mandatory voice-first separation: register/script lock → voice-only TTS → validate and publish canonical voice Release + SHA manifest → separate render-only workflow downloads and hash-verifies cache → 3D scene production in 10-second chunks → v7.4 edit/captions → mux cached voice → full QC → final Release.
- Do not use Wan2.2 H100 generation or any other metered video generation without explicit approval of the estimated spend. Keep the current implementation free-first and reuse existing repository assets/tools; no new credentials, secrets, providers, subscriptions, or billing.
- Never present a still-image zoom/pan slideshow as a 3D video. If the free 3D route cannot meet natural-motion quality, report the gap honestly and seek approval before paid photorealistic video generation.

**Status at registration:** REGISTERED / SCRIPT + VOICE + 3D PRODUCTION PENDING. No TTS generation or video render has yet been claimed.

**Acceptance gates**
1. Read `Agent.md`, this register, Maya2 TTS master register, v7.4 engine files, and the existing Blender/Wan benchmarks.
2. Save original adapted script, storyboard, design, credits, and project production register before generation.
3. Generate Maya2 voice once; verify codec, 48 kHz mono, duration, full decode, and SHA-256; publish canonical voice Release.
4. Build/render 10-second 3D visual chunks separately from TTS; do not call the voice endpoint in render jobs.
5. Verify scene geometry, camera motion, no static/frozen shots, no malformed Hindi text, and voice/scene alignment; run full MP4 decode and audio QC.
6. Record workflow/run IDs, commits, Release assets, exact hashes, measured duration, QC, and any human-review caveat in both registers.


### Howrah Bridge — Maya2 voice cache completed — 2026-12-31

- **IMPLEMENTED:** original 11-scene Hindi script, scene-wise voice builder, and separate voice-only GitHub Actions workflow.
- **Root cause of initial failures:** the workflow used the `MODAL_VOICE_URL` secret, which returned HTTP 500 even for a 128-character scene. The exact endpoint from the already-successful Maya2 Native v4 run `52906412423` was pinned instead; the existing `MODAL_VOICE_API_KEY` secret remains the only credential. No secret value was exposed.
- **No voice was generated in the failed attempts:** runs `52967760839`, `52967780720`, and `52968074734` failed before producing any scene WAV or canonical Release. No partial audio was carried forward.
- **GREEN voice run:** `52968232604`; job `163997534219`; all steps succeeded.
- **Voice profile:** Maya2 Native v4.0; `suraj_maya2`; Hindi; exaggeration 0.45; cfg_weight 0.55; temperature 0.65; seed 42; existing broadcast mastering at speed 1.0.
- **Output:** 11 scene WAVs + mastered MP3; 107.416 seconds; MP3 48 kHz mono; 2,579,372 bytes; full FFmpeg decode PASS.
- **Mastered MP3 SHA-256:** `be1f692e4508a3d6d30951f864368d5b72bbdbf1918f5f575be77d5dd2b3eb93`.
- **Canonical Release:** `howrah-bridge-3d-voice-v1` — https://github.com/sanskaroot/root-media-cloud/releases/tag/howrah-bridge-3d-voice-v1 ; readback confirms 15 assets (11 WAV segments, voice-script, manifest, QC, SHA-256 manifest, mastered MP3).
- **No-waste invariant:** canonical voice cache is immutable; every render retry downloads and hash-verifies these exact assets. No video workflow may call Maya2.
- **Current status:** SCRIPT GREEN; VOICE GREEN; VIDEO NOT STARTED. The next visual-generation stage is gated on the user's explicit approval of metered Modal H100 compute if using Wan 2.2 for photorealistic natural-motion shots. Free Blender/Three.js remains available for true 3D animation but cannot be represented as equivalent to photorealistic AI footage.


## Blender Micro-Scene Engine v7.5 — Script-Strategic Multi-Format 3D Asset R&D — 2026-12-31

**User decision / authorization:** Register the previously discussed Blender Micro-Scene approach and the agreed multi-format animation outputs before any implementation. The user reaffirmed: **Register first → Work second → Result third**. This authorizes registration and planning only; it does not authorize implementation, workflow dispatch, paid compute, new credentials, or production adoption.

**Goal:** Establish a reusable, free-first, script-led 3D production lane. Blender creates reusable animated micro-scenes and genuinely distinct camera-angle renders; the established HyperFrames/GSAP + FFmpeg pipeline assembles, times, transitions, muxes and QC-checks them against approved narration. This is an R&D proposal, not a claim that v7.5 is implemented or that v7.4 already produces arbitrary photorealistic live-action footage.

### 1. Script-first creative strategy
- The approved script and measured narration timeline are authoritative. Before rendering, break the script into story beats, sentences, semantic visual ideas and key nouns/verbs.
- Do not create one asset for every spoken word. Use a distinct visual when a word or phrase carries a meaningful visual concept; function words must not trigger unnecessary renders.
- Map each beat to its communication purpose: hook, context, mechanism, evidence, consequence, contrast, solution or closing.
- Each shot record must define: narration cue/time range, viewer takeaway, visual metaphor or factual subject, asset IDs, camera/framing, movement, duration, transition, on-screen text, sound cue and factual/rights source where relevant.
- Preserve v7.4's sentence-to-scene / zero-repeat intent at composition level. Do not reuse the same layout for consecutive ideas. Reuse an underlying 3D asset only when a new camera, lighting, staging, animation or meaningful editorial purpose makes the shot distinct.
- Storyboard is the production authority. Do not render from a script alone or invent visuals that misrepresent factual claims.

### 2. Blender Micro-Scene and camera system
- Create compact reusable 3D subjects/environments (infrastructure, science, medicine, finance, technology, nature and documentary props) with deterministic scene setup and recorded provenance.
- One approved 3D scene may produce several genuinely different camera renders: wide, medium, macro, top-down, low-angle, orbit or detail views. Prefer actual Blender camera changes over pretending that a crop/zoom of one flat clip is a new camera angle.
- Render short motion beats suitable for editorial reuse. Extend a shot with intentional camera movement, parallax or a newly rendered angle only when visually and narratively coherent; do not stretch a short loop into a long frozen shot.
- Blender output is photorealistic CGI when achieved by the render; it must not be described as real-world camera footage. Report any realism, motion, anatomy, engineering or physical-accuracy gap.
- Blender is an optional shot/asset lane, not a mandate to render every frame or replace HyperFrames/FFmpeg.

### 3. Multi-format asset strategy
Keep a high-quality, regenerable master and derive delivery formats from it. Do not make GIF the canonical source.

| Format | Registered role | Notes / gate |
|---|---|---|
| PNG sequence | **Master frame source** | Lossless frame-by-frame source; preserve alpha where required. Can be large; keep outside Git history and store only in an approved Release/cache with hashes. |
| MP4 (H.264) | Primary clip/intermediate | Broad playback/editing compatibility; use for opaque cinematic clips and final assembly. |
| Animated WebP | Primary compact loop/animation option | Better colour/alpha capability than legacy GIF in many workflows; test actual pipeline playback/editing compatibility. |
| WebM | Optional video/alpha lane | Codec and alpha support vary; test exact encoder/player/editor combination. |
| APNG | Optional lossless animation | Useful for short transparent or crisp graphics; may be substantially larger than video codecs. |
| AVIF sequence/animation | Experimental compact lane | Compatibility and encoder/runtime support must be proven before production use. |
| GIF | Compatibility/preview fallback only | Palette-limited; not the quality master or default cinematic intermediate. |

- Export only formats that add practical value to the target editor/renderer. Do not create every format for every asset by default.
- Derive multiple formats from the same verified render where technically possible; avoid rerendering Blender just to change container/codec.
- Record per-format dimensions, fps, duration, codec, alpha behaviour, bytes, encode time, decoder/editor compatibility and SHA-256.
- Test transparent overlays end-to-end; a container extension alone does not guarantee alpha support.

### 4. Voice, timeline and assembly
- Reuse the existing registered voice-first / immutable voice-cache SOP. Voice generation and visual rendering remain separate workflows.
- Use approved narration and word/phrase timing evidence to align scene boundaries. Do not regenerate TTS during visual retries.
- Render visual clips without narration; verify each source clip, then assemble through the existing HyperFrames/GSAP + FFmpeg backbone. Use FFmpeg for trim, concat/xfade, scale/crop, editorial camera moves where suitable, audio mux and final encoding.
- Narration timeline is authoritative unless the user approves a script/audio edit. Never time-stretch speech to fit arbitrary visuals.
- Reuse verified assets through an Asset Ledger: asset ID, subject, project, camera, source/master path, formats, licence/provenance, version, dimensions, fps, duration, alpha, checksum, creation tool/version and reuse history.

### 5. R&D pilot — proposed acceptance test
- Select one original, non-sensitive, technically verifiable 3D subject (initial candidate: a steel bridge structural micro-scene; confirm subject at task start).
- Build one reusable scene and render at least three genuinely different camera framings, each as a short motion clip.
- Keep PNG sequence as master and produce only relevant MP4 + Animated WebP variants initially; test WebM/APNG/AVIF only if a demonstrated need exists.
- Assemble a short script-led sample against already generated/approved narration or synthetic test audio. Do not call paid TTS.
- Measure Blender render time, runner/compute constraints, peak memory if available, master and encoded sizes, visual fidelity, temporal smoothness, camera distinction, alpha correctness, compatibility, voice sync, FFmpeg assembly time, reuse cost and SHA-256.
- Run full decode/ffprobe and motion/static-frame QC; manually inspect visual correctness and listen for sync. A green workflow alone is not creative acceptance.
- Compare measured cost/quality/time against an existing HyperFrames/FFmpeg-only route. Adopt Blender only where it provides a meaningful 3D advantage.

### 6. Resource, security and cost boundaries
- Free-first; no paid render farm, H100/Wan generation, commercial API, new subscription, billing, external storage or new credential without separate explicit approval.
- No heavy rendering on the user's laptop. First verify actual GitHub-hosted runner feasibility and job limits; do not assume a standard runner can handle a heavy Blender scene.
- Manual workflow dispatch only for initial experiments; least-privilege permissions; pin tool versions; keep large media out of Git history.
- Use original, licensed or explicitly authorized assets, fonts, models, textures, sounds and scripts. Record source and commercial/redistribution conditions.
- No automatic publishing. No changes to accepted benchmarks or production workflows during isolated R&D.
- Failure must stop the stage and preserve diagnostics; never silently substitute old clips, still images or unverified assets.

### 7. Work sequence and acceptance gates
1. **Register:** commit this plan in REGISTER.md and create a detailed task register before implementation.
2. **Audit:** read Agent.md, production blueprint, v7.4 benchmark, relevant Blender/HyperFrames/FFmpeg workflows and existing asset/voice registers; inspect branch/base SHA and avoid duplicate work.
3. **Design:** lock one script/storyboard beat map, asset schema, camera plan, output-format matrix and resource budget.
4. **Pilot:** implement only on a dedicated feature branch and only after the task-specific register is committed.
5. **Verify:** test render, exports, decode, compatibility, motion, sync, hashes, costs and visual/audio quality.
6. **Decide:** record ADOPT / REVISE / REJECT for the Blender lane and each optional format independently. Do not promote this R&D to a flagship version based on a concept or mock.
7. **Integrate:** only after pilot acceptance and separate user approval, register a focused integration into the production pipeline.
8. **Report:** use IMPLEMENTED / INTEGRATED / REUSED / TEST EVIDENCE / SECURITY & EXECUTION-BOUNDARY / SHA / BLOCKERS and GREEN / PARTIAL / BLOCKED with evidence.

**Non-goals:** one GIF per word; GIF-only master assets; fake camera-angle changes made solely by zooming a flat image; replacing the v7.4 flagship before evidence; claiming CGI is real footage; regenerating narration on render retries; paid photorealistic video generation without approval.

**Status at registration:** **REGISTERED / R&D NOT IMPLEMENTED / NOT INTEGRATED.** No code, workflow, media asset, dependency, release or production benchmark is changed by this registration. Runtime feasibility, quality, compatibility, compute and format choices remain pending pilot evidence.

**Next step:** after this registration is committed, create the detailed R&D task register; then pause at the script-specific strategic planning gate before any render implementation.


### v7.5 detailed R&D register created — 2026-12-31
- Detailed task plan: register/BLENDER_MICRO_SCENE_ENGINE_V7_5_MULTI_FORMAT_RND.md
- Detailed-register commit: bb2a9734bb4240446b08771c0949fd09bf8cea80.
- Both master and detailed register were read back from main successfully.
- **Current status remains PARTIAL / REGISTERED ONLY:** no code, workflow, Blender scene, media asset, dependency, Release, or production integration has been created.
- Next gate is script-specific strategic planning: approve the target script, derive its narrative/semantic beat map and storyboard, and only then register any pilot implementation.


## Sanskaroot Thematic Footage Library — Search-Before-Generate Asset Reuse System — 2026-12-31

**User decision:** Build a growing, theme-wise library of correctly named raw/master footage and searchable clips. Every future storyboard shot must search this library first; reuse a suitable, rights-cleared, QC-approved match, or create new footage only when no suitable match exists. Every newly created and accepted clip should enrich the library for later productions.

**Detailed register:** `register/THEMATIC_FOOTAGE_LIBRARY_ASSET_CATALOG_AND_REUSE_SYSTEM.md`

**Architecture registered:**
- Thematic collections with a controlled vocabulary: infrastructure/engineering, science/physics, health/biology, nature/environment, technology/computing, finance/economy, history/culture, society/daily life, food/agriculture, and abstract/motion graphics.
- Separate binary storage from a searchable catalog. Proposed initial binary store: versioned GitHub Releases; proposed catalog: repository-tracked JSON/JSONL manifest with stable asset IDs, metadata, Release location, SHA-256 and rights/provenance. GitHub Releases suitability and limits must be verified before implementation; do not store large raw videos in ordinary Git history.
- Stable descriptive filenames plus immutable asset IDs; master/raw footage remains immutable and all crops, encodes, grades, captions and cutdowns are linked derivatives.
- Required metadata includes theme/subtheme/tags, visual description, subjects/actions, camera/shot type, duration/resolution/fps/codec/alpha/audio, language/transcript, source/owner, licence/permission/attribution/expiry, lifecycle/QC status, Release location, checksum, preview, in/out timecodes and usage history.
- Search combines structured filters, descriptions/tags/transcripts and optional future visual search. Search results must expose previews and exact usable time ranges.
- Reuse gate checks semantic and factual fit, composition/camera/motion/quality, technical suitability, rights/expiry, provenance, watermark/defects and hash integrity. Unknown rights means RESTRICTED / NOT FOR REUSE.
- New assets enter RAW/QC_PENDING, pass decode/ffprobe, media, visual, rights and SHA-256 checks, then become APPROVED_REUSABLE and are indexed.
- Every storyboard shot follows: search → suitable reuse OR documented search miss → create new footage → QC/rights check → release/catalog/index → future reuse.
- Track search hit/miss rate, reuse rate, avoided production effort, rights completeness, duplicates, quality acceptance and retrieval time. Library size alone is not success.

**Research basis:** Professional video asset management guidance recommends centralized storage plus a catalog, consistent naming, required metadata, lifecycle status, transcript/visual tagging, version lineage, proxies, rights/expiry tracking and checksum verification. Search should operate at scene/clip/timecode level, not filenames alone. Creative Commons permissions vary by licence; for example, CC BY permits commercial adaptation subject to attribution and notice of changes, while other licence conditions require individual review. Sources: Cloudinary video asset management and library management guides; Creative Commons CC BY 4.0 deed; Georgia Tech Library video production asset guide.

**Cost, rights and security boundaries:** Free-first; no paid DAM/storage/AI vision/stock subscription or new credentials without explicit approval. No unlicensed YouTube/social downloads or assumption that public availability means reuse rights. No public Release for restricted media. No destructive Release cleanup during initial inventory. Storage backend remains replaceable; no production auto-reuse until gates are implemented and tested.

**Status:** REGISTERED / NOT IMPLEMENTED / NOT INTEGRATED. No footage has been ingested, downloaded, uploaded, moved or deleted; no search index or workflow has been built. The next gate is a small, user-approved theme pilot after the current script-specific planning gate and a verification of GitHub Release storage suitability.


### Thematic Footage Library — Render-Time JSON Asset Resolver & Automatic Reuse — 2026-12-31

**User decision / required production behavior:** Extend the registered thematic footage library so asset reuse is integrated directly into the render path. When a video is rendered, its storyboard/render manifest can point to a catalog file and stable footage `asset_id` (preferred), optionally with an approved range/timecodes. The resolver retrieves the exact registered asset, verifies it, stages it locally for the render job and passes the verified path to the existing renderer. This avoids manual re-download/re-generation and is intended to speed production.

**Detailed design addendum:** `register/THEMATIC_FOOTAGE_LIBRARY_ASSET_CATALOG_AND_REUSE_SYSTEM.md`, Sections 14–15.

**Registered architecture extension:**
- Proposed JSONL catalog: `assets/catalog/footage.jsonl`; proposed JSON Schema, taxonomy and documentation. These paths are design proposals only; files have not yet been created.
- Every asset record includes stable ID, descriptive filename, theme/tags, semantic description, provenance, rights/expiry, technical metadata, lifecycle/QC state, exact Release tag/asset name, file size, SHA-256, usable time ranges, lineage and usage history.
- Render shot references use the pinned catalog revision + `asset_id` + optional approved `range_id` or in/out timecodes. A catalog path may be supplied, but the resolver must still validate the record. Stable IDs are preferred over hard-coded URLs or guessed filenames.
- Preflight resolves every shot reference, checks APPROVED_REUSABLE + rights + expiry + QC + technical suitability, retrieves the exact Release asset, verifies repository/release/name/size/SHA-256, runs media probe/decode checks, then exposes only a job-local verified path to FFmpeg/HyperFrames/GSAP.
- Download only selected assets. Download each unique asset once per render job; reuse the checksum-verified staged copy for multiple shots. Optional cross-run cache is not authoritative and must be checksum-verified.
- Render report maps storyboard shot → asset ID → exact source/range → output derivative, with catalog revision, SHA-256, cache/download metrics and QC result. Successful usage is recorded in the asset ledger.
- Missing, restricted, expired, unapproved, corrupt, mismatched or unsafe references fail closed. No fuzzy “latest” selection, arbitrary URL fetch, silent substitute or paid generation fallback. A genuine documented search miss may route to the approved new-footage creation lane.
- New assets still enter RAW/QC_PENDING and cannot be reused until rights, QC and checksum gates pass.

**Acceptance gates:** schema + validator; read-only Release audit and storage suitability test; deterministic search CLI; resolver with exact retrieval/checksum/path safety; render-manifest integration; one-theme render-only pilot; tests for cache deduplication, bad hashes, rights failures, invalid timecodes and missing assets; benchmark preparation/download time and generation steps avoided. Only after evidence and separate approval may this be integrated into production render workflows.

**Implementation status / evidence:** REGISTERED DESIGN ONLY. No JSON catalog/schema, search engine, resolver, cache, workflow or render integration has been implemented. No media downloaded/uploaded/deleted; no workflow dispatched; no TTS or footage generated. Existing production workflows remain unchanged.

**Status:** REGISTERED / NOT IMPLEMENTED / NOT INTEGRATED. Next gate: finalize schema and audit existing Releases read-only, then approve a small one-theme resolver + render-only pilot.


### Execution priority clarification — Current Video Visuals FIRST, JSON Footage Library SECOND — 2026-12-31

**User sequencing decision:** Do not begin JSON catalog/search-engine/resolver implementation yet. First produce the current video using sentence/semantic-beat-driven bespoke visuals. After the video assets have been generated, assembled and QC-approved, use the actual output assets to seed and validate the thematic library and JSON catalog.

**Stage 1 — current video production (NOW):**
- Script/narration is authoritative. Break it into sentences or meaningful semantic beats and plan a relevant, distinct visual scene for each beat; do not create an image per spoken word.
- Prepare a shot/asset manifest with narration cue, meaning, subject/action/environment, composition/camera, visual style, aspect ratio, duration and transition.
- Choose the fastest suitable visual lane. Use efficient 2D/2.5D or lightweight scene methods by default; Blender only when real 3D adds value.
- Select format per asset: PNG lossless master for quality/transparency/compositing; WebP for compact stills/previews where supported; animated WebP/video only when actual motion is required and compatibility is proven. Do not create unnecessary duplicate formats.
- Assemble moving shots with approved FFmpeg + HyperFrames/GSAP workflow; preserve narration/TTS cache and never regenerate voice on visual render retry.
- Deliver and QC the actual video and its visual assets. Capture filenames, dimensions, format, sizes, checksums, scene associations and provenance for later cataloging.

**Stage 2 — after video assets exist (LATER):**
- Inspect the actual QC-approved assets, classify reusable ones by theme and subtheme, then finalize the JSON/JSONL schema using real metadata.
- Build catalog validator and search engine, assign stable asset IDs, record SHA-256/rights/QC/lineage, and test a small theme pilot.
- Subsequently build the render-time resolver so a future render manifest can point to catalog path + asset ID + approved time range; resolver verifies and stages the exact asset for the renderer.
- Integrate into production only after pilot and security/rights acceptance tests.

**Priority lock:** Stage 1 video production takes precedence. JSON library work must not delay it. Earlier JSON architecture entries remain the Stage 2 target and are superseded only as to execution order.

**Status:** SEQUENCING REGISTERED. No new visual asset, video, JSON catalog, search engine or resolver has been generated/implemented by this register update.


## Howrah Bridge + Gutka — Balanced / Hybrid Blender production plan lock — 2026-12-31

- **USER-LOCKED SETTINGS:** Render strategy BALANCED; visual style HYBRID (cinematic 3D + engineering cutaways + medical infographic + motion graphics).
- **SOURCE VERIFIED:** Release `howrah-bridge-3d-voice-v1`; successful voice-only workflow run `52968232604`; Actions artifact `18331367399` (`howrah-bridge-voice-stage-evidence`). Artifact ZIP downloaded and inspected. Exact 11 scene narration strings, scene durations and boundaries read from `voice_manifest.json`.
- **VOICE REUSE LOCK:** Maya2 Native v4.0 / `suraj_maya2`; existing `voice_mastered.mp3` SHA-256 `be1f692e4508a3d6d30951f864368d5b72bbdbf1918f5f575be77d5dd2b3eb93`; manifest SHA-256 `1d0264b4bf4a608fc2113c34248a29a45a1039b381c6ddb76b88bf461399d019`; 11 scenes / 107.416s / 48kHz mono / full decode PASS. No TTS regeneration on visual render or retries.
- **SHOT PLAN:** 29 unique shots across 11 narration scenes, tied to exact manifest scene boundaries; within-scene edit points explicitly marked proposed, not word-level timestamps. Engineering factual guardrails: damage is to protective steel hoods, 6mm→3mm applies only to covers, no imminent-collapse claim. Quitline remains 1800-112-356.
- **OUTPUT LOCK:** 9:16, 1080×1920, 30fps; Blender Eevee Balanced settings; animated WebP preferred for compact motion loops, GIF only for suitable short simple loops/previews, static WebP for stills; PNG masters only where transparency/compositing/revision needs them. Final film remains MP4 via existing FFmpeg/HyperFrames lane.
- **DEFERRED:** JSON footage catalog/search/resolver remains Stage 2, after this video's visual assets and QC.
- **PLAN FILE:** `register/HOWRAH_BRIDGE_GUTKA_BLENDER_PRODUCTION_PLAN.md` (created after this register-first entry).
- **Execution boundary:** plan lock only. No Blender render, workflow dispatch, TTS call, paid service, credential change, deletion or media overwrite has been performed.
- **Next gate:** verify Blender + FFmpeg + WebP/GIF encoders on selected cloud runner/host; run one small smoke test; only then render the 29 approved shot IDs.
- **Status:** PLAN LOCKED / SOURCE MANIFEST VERIFIED / BLENDER PREFLIGHT PENDING.


### Howrah Bridge + Gutka Blender plan file committed and verified — 2026-12-31

- Detailed plan file: `register/HOWRAH_BRIDGE_GUTKA_BLENDER_PRODUCTION_PLAN.md`.
- Plan commit: `e47fad052a716f9c622f931d6f9dce0ea161a2d3`.
- Plan blob SHA (readback): `36ad758a555eaea9ba4dc4476af6e4d83a8fc994`.
- Master register plan-lock commit: `78c558721db80a7bf992946b435c5028f9714dc7`; master blob SHA at plan lock: `42aec9ec534e5b0fdc9f69fef58e537adbc134b0`.
- **Readback:** detailed plan fetched from `main`; 12,056 characters; final shot `S11-C` and total narration duration `107.416` verified. MASTER_REGISTER fetched again and plan-file reference verified.
- **IMPLEMENTED:** planning/register artifacts only. No Blender scenes, GIFs, WebPs or MP4 have been rendered.
- **Next gate:** cloud runner/host Blender + FFmpeg + encoders preflight and one low-resolution proof; execution remains pending.
- **Status:** PLAN GREEN / RENDER PARTIAL (not started).


### Blender cloud-runner precedent audited — 2026-12-31

- Existing workflow `.github/workflows/blender-3d-benchmark.yml` read-only inspected; blob SHA `4fd229980078932cbba455e2031721205e83bb73`.
- It pins Blender 5.2.5 on Ubuntu 24.04, installs FFmpeg/Python, uses a 45-minute job, and tests a silent 10-second 1280×720 / 24fps MP4.
- **REUSE:** its pinned Blender download and background-render pattern are a useful starting point.
- **LIMIT:** it does not prove 1080×1920 / 30fps production performance or WebP/GIF encoder availability. Do not dispatch it as if it were the Howrah production job.
- Detailed plan updated: commit `84fe9b692e3f9d2d80aa6a49d233cd64c01e76de`; blob SHA readback `c54798fdfb2dc77a40e1dffa6b9b0794ca000882`.
- **Status:** runner precedent found; Howrah-specific preflight and smoke render still pending.


### Howrah voice timing reconciliation — 2026-12-31

- Local ffprobe on the downloaded voice-stage artifact confirms mastered MP3 duration **107.448 s**.
- The manifest declares total duration **107.416 s**; its cumulative scene boundaries and the sum of 11 WAV segment durations equal **107.520 s**.
- These differ by up to 104 ms. No voice regeneration or stretching will be used. Final mux uses the existing mastered MP3 and its actual 107.448 s duration; final visual shot trims to 107.448 s (72 ms before the final WAV segment boundary).
- Detailed plan updated and read back: commit `78a2c355139f09e095a1c44a176ca6878a9670d2`; blob SHA `e2b579bbba88de455215b6fd2d3bdc6f8ae9e9e3`.
- This is an explicit timing QC note for final assembly, not a blocker to Blender scene planning.


## Howrah Bridge + Gutka — manual Blender environment preflight workflow — 2026-12-31

- **Purpose:** prepare a safe cloud-only preflight for the locked 29-shot plan. Verify pinned Blender, FFmpeg, GIF/WebP encode/decode capability, runner space and a minimal Blender background startup; no production rendering.
- **Trigger:** manual `workflow_dispatch` only. No schedule, push, PR or automatic execution.
- **Runner:** Ubuntu 24.04; reuse the existing official Blender 5.2.5 download pattern from `.github/workflows/blender-3d-benchmark.yml`.
- **Permissions:** `contents: read` only; no secrets, external paid services, publishing, Release writes or repository mutations.
- **Outputs:** environment report + logs as a short-retention Actions artifact. No media assets or TTS outputs.
- **Safety:** does not alter the existing voice Release or any source media; does not invoke TTS; does not run the 29-shot render. If Blender/FFmpeg/encoders are unavailable, fail with evidence rather than silently substituting.
- **Implementation target:** `.github/workflows/howrah-bridge-gutka-blender-preflight.yml`.
- **Status at registration:** REGISTERED; implementation/readback pending; no workflow dispatch authorized/performed by this entry.


### Howrah Blender preflight workflow implemented and read back — 2026-12-31

- **IMPLEMENTED:** `.github/workflows/howrah-bridge-gutka-blender-preflight.yml`.
- Initial workflow commit: `1b35dde983bd2bdc7810ca7a3d8480561dbb3121`; encoder-detection correction commit: `eddc6427c754ffa707f2043f26cc242ad9cdc76b`.
- Final workflow blob SHA (readback): `5ebc45239a82ef2f565e2dae450bafbb4329ff27`.
- **INTEGRATED:** manual `workflow_dispatch` only; Ubuntu 24.04; pinned Blender 5.2.5; FFmpeg/Python install; Blender background startup and format inventory; GIF/WebP encoder/muxer checks; short-retention preflight evidence artifact.
- **SECURITY:** `contents: read` only; no secrets, paid service, TTS, release writes, publishing or production render. It does not render the 29-shot film.
- **TEST EVIDENCE:** workflow file re-fetched from `main`; trigger, least-privilege permission, Blender pin and corrected encoder-detection expressions verified by source readback. Runtime result is pending because no workflow dispatch was performed.
- **BLOCKER / USER ACTION:** connected GitHub capability is read-only for Actions dispatch. Manually run `https://github.com/sanskaroot/root-media-cloud/actions/workflows/howrah-bridge-gutka-blender-preflight.yml` to collect actual runner evidence. Review the report before authorizing production rendering.
- **Status:** workflow IMPLEMENTED / source readback GREEN / runtime preflight PENDING.


## Howrah Bridge + Gutka — clarification: Blender remains the production renderer — 2026-12-31

- **User correction:** The previously pasted 22-clip Wan 2.2 / v7.4 description was supplied as reference/context only. It is NOT an instruction to switch this production to Wan or to make the user generate 22 clips.
- **AUTHORITATIVE EXECUTION PATH:** Blender is the actual production tool for this video. Build genuine animated 3D scenes and render the required moving visuals from Blender. Use the locked Balanced + Hybrid direction and the existing 11-scene script / voice manifest.
- **NOT IN SCOPE:** Wan 2.2 generation, Modal H100 spend, 22 user-generated MP4 clips, or v7.4 as the primary renderer. Do not request the estimated US$0.53 spend.
- **QUALITY RULE:** no slideshow, no photo zoom. Use animated 3D geometry, moving camera, moving environment/objects and purposeful shot animation. Use Blender for engineering/medical technical cutaways and cinematic bridge shots. Any downstream FFmpeg use is limited to assembly/encoding/sound and must not replace genuine Blender animation.
- **VOICE:** reuse the existing mastered Maya2 suraj_maya2 voice and WAV scene segments; no TTS regeneration.
- **PLAN CORRECTION:** detailed plan will be corrected to remove the Wan 22-clip plan as an execution path. Keep the 22-clip message only as reference material; do not implement it.
- **STATUS:** Blender-only production path reconfirmed; preflight pending; no paid generation authorized or required.


## Howrah Bridge + Gutka — Blender proof-render implementation registration — 2027-01-01

**Register-first authorization:** Proceed with a free GitHub Actions Blender proof render, using the already verified Blender 5.2.5 runner. This is a visual proof gate, not authorization for paid services or full production rendering.

- **Primary renderer:** Blender only; genuine animated 3D geometry, camera motion and object/environment animation. Locked Balanced + Hybrid style.
- **Proof outputs:** four short low-resolution vertical MP4s: (1) bridge environment, (2) engineering hanger/hood cutaway, (3) non-graphic medical tissue illustration, and (4) Hindi typography motion.
- **Render target:** 540×960, 24 fps, approximately 3 seconds per proof. Final production remains 1080×1920, 30 fps, 9:16, 29 registered shots and 107.448-second narration timeline.
- **Voice:** reuse canonical Release `howrah-bridge-3d-voice-v1`; proof render is visual-only. Do not download/regenerate/modify narration in this proof stage.
- **Runner:** GitHub-hosted Ubuntu 24.04, pinned Blender 5.2.5. No local laptop rendering, paid compute, Wan/Modal, new credentials or TTS calls.
- **Evidence:** upload rendered proof MP4s, render log, and machine-readable QC (codec/dimensions/fps/duration/full decode) as a short-retention Actions artifact.
- **Acceptance gate:** verify all four MP4s decode, are vertical, have expected duration and show actual motion. Human visual review is still required before full 29-shot production.
- **Execution boundary:** manual workflow_dispatch only; no publishing, Release mutation, or full production render. Do not claim proof success until an actual Actions run and artifact are verified.
- **Existing preflight evidence:** workflow `.github/workflows/howrah-bridge-gutka-blender-preflight.yml`; runs #1 `52997772919` and #2 `53064635212`, both successful. Blender 5.2.5 startup, native WebP, FFmpeg GIF encoder and WebP encoder/muxer passed. This validates the environment only, not rendered scenes.

**Next:** implement the proof scene script and manual proof workflow; then run and inspect the actual artifact.

**Status:** REGISTERED / PROOF IMPLEMENTATION PENDING.


## Howrah Bridge + Gutka — four-shot Blender proof implementation — 2027-01-01

**IMPLEMENTED on main**
- Scene builder: `videos/howrah-bridge-gutkha-3d/blender/proof_render.py`; initial commit `9d28479e67d1a0a30d576394d1b3f7f1e1466ee8`; Blender animation API compatibility correction `73f8231af26703ca428ce1b57822b0e08955be0a`.
- Manual workflow: `.github/workflows/howrah-bridge-gutka-blender-proof.yml`; commit `95ba5f2be02ab626ebc63853036a6ab5f1ddff65`.
- Four genuine Blender scenes are scripted: bridge/truss environment, hanger and localized protective hood engineering cutaway, non-graphic layered medical tissue visual, and animated Hindi typography.
- Proof output target: four MP4s, 540×960, 24 fps, approximately 3 seconds each. This is deliberately a low-resolution proof gate, not the final 1080×1920 / 30 fps film.
- Workflow includes H.264/dimensions/fps/duration checks, full FFmpeg decode, frame-hash motion check and artifact upload (7-day retention).
- **INTEGRATED:** manual dispatch only; Ubuntu 24.04; pinned Blender 5.2.5; least-privilege `contents: read`; no secrets, TTS, paid generation, Release writes, or YouTube publishing.
- **REUSED:** existing verified Blender preflight environment; existing Maya2 voice Release remains untouched and is not regenerated.
- **TEST EVIDENCE:** source files committed. Runtime render has not yet been dispatched; therefore no rendered MP4 or proof QC is claimed.
- **SECURITY & EXECUTION-BOUNDARY:** visual-only proof. No full 29-shot render. No Wan/Modal/H100, no credentials, no voice regeneration.
- **SHA:** proof scene commit `73f8231af26703ca428ce1b57822b0e08955be0a`; workflow commit `95ba5f2be02ab626ebc63853036a6ab5f1ddff65`.
- **BLOCKER:** connected GitHub capability can inspect Actions runs but does not expose manual workflow dispatch. The user must start the workflow once from its Actions page; after that, the run and artifact can be inspected.
- **STATUS:** IMPLEMENTATION GREEN / RUNTIME PROOF PARTIAL-PENDING.


### Blender proof run #1 failure — root cause and correction gate — 2027-01-01

- **RUN:** 53066158854; job 164322546908; conclusion FAILURE.
- **TEST EVIDENCE:** Blender 5.2.5 and FFmpeg installed successfully; failure occurred at first scene setup, before any MP4 was rendered.
- **ROOT CAUSE:** proof_render.py sets scene.render.engine to BLENDER_EEVEE_NEXT. Blender 5.2.5 on the GitHub runner exposes BLENDER_EEVEE, not BLENDER_EEVEE_NEXT. Blender raised TypeError: enum not found in ('BLENDER_EEVEE', 'BLENDER_WORKBENCH', 'CYCLES') at line 80.
- **IMPACT:** no proof MP4s produced; QC step skipped. Artifact 18372755573 contains only the render log (673 bytes). This is not a visual/render success.
- **CORRECTION:** use the Blender 5.2.5-supported BLENDER_EEVEE engine; validate against the pinned runtime, then retry only the failed proof job. Do not change voice assets or full-production settings.
- **STATUS:** BLOCKED pending engine-enum correction and retry evidence.


## Howrah Bridge + Gutka — Blender multi-angle proof render results and corrected pipeline — 2027-01-01

**Register-first record:** This addendum supersedes the earlier entries that said the four-shot proof was still pending. The first failed attempt remains in the history below as a root-cause record; it is not the current implementation status.

### A. Failure evidence and root-cause correction

- **Earlier failed run:** `53066158854`; job `164322546908`; conclusion FAILURE.
- Blender 5.2.5 and FFmpeg installed; scene setup failed before rendering because `BLENDER_EEVEE_NEXT` was not an available engine enum in this pinned Blender runtime. The runner exposed `BLENDER_EEVEE`, `BLENDER_WORKBENCH` and `CYCLES`.
- Corrective implementation moved the proof renderer to **Cycles CPU**, using 8 samples and 4 threads. Do not describe the failed EEVEE attempt as a successful render.

### B. Corrected proof implementation

- Updated proof pipeline commit: `81a1a27` (short SHA supplied in the execution report).
- Scene script: `videos/howrah-bridge-gutkha-3d/blender/proof_render.py`.
- Assembly script: `videos/howrah-bridge-gutkha-3d/blender/assemble_proof.py`.
- Workflow: `.github/workflows/howrah-bridge-gutka-blender-proof.yml`.
- Renderer: Blender 5.2.5, **Cycles CPU**, 8 samples, 4 threads.
- Blender emits **9 separate camera-angle PNG masters**: 3 bridge, 3 engineering, 2 medical and 1 typography/backdrop.
- Hindi text is rasterized separately through `rsvg-convert` (Pango + HarfBuzz) to preserve Devanagari matras; FFmpeg then assembles each proof MP4 using the Blender-rendered angle masters, `zoompan`, `xfade` and the Hindi overlay.
- Proof output: four H.264 MP4s, 540×960, 24 fps, 3.0 seconds each.
- **Pipeline boundary:** the PNG masters are actual Blender 3D scene renders from multiple camera angles. The proof assembly adds motion using FFmpeg transitions/zoompan; this is a multi-angle proof technique, not yet evidence of continuous per-frame Blender animation. Full production must retain genuine 3D camera/object/environment animation where the shot requires it. Do not silently treat a still-only sequence as satisfying the final natural-motion quality gate.

### C. Runtime evidence — Actions run 53076196544

- Run: `53076196544`; execution report says the proof render, assembly, QC and artifact upload completed before the final workflow-summary step.
- Blender rendered **9 PNG masters in 15.435 seconds**; average **1.715 seconds/PNG**.
  - Bridge: 2.12 s, 3.06 s, 2.83 s.
  - Engineering: 0.93 s, 1.42 s, 0.97 s.
  - Medical: 0.94 s, 1.70 s.
  - Typography/backdrop: 1.27 s.
- FFmpeg assembly: **4.941 seconds** for four 3-second proof MP4s.
- QC reported all four MP4s PASS: 540×960, H.264, yuv420p, 24 fps, 3.0 seconds, 72/72 unique frames per output and full decode PASS.
- Hindi overlay text checked: `गुटखा छोड़िए` and `सार्वजनिक जगह पर मत थूकिए`; Pango/HarfBuzz rendering preserved Devanagari matras.
- **Workflow conclusion caveat:** execution report identifies a quote-escape error in the final `Workflow summary` step. Therefore distinguish the completed render/QC/artifact steps from the overall Actions run conclusion; do not call the entire run GREEN until the summary-step fix is rerun and verified.
- Artifact download and image inspection were reported completed. Exact artifact ID/link and the full per-file QC JSON were not included in this update; add them only after readback from Actions.

### D. Performance interpretation — estimates are not guarantees

- Observed proof measurements are at 540×960, 8-sample Cycles CPU, 9 PNGs and four short assembled MP4s.
- The earlier estimate of 15–40 seconds per 1080×1920 high-quality PNG and 10–25 minutes for 30–40 masters is **planning-only extrapolation**, not measured benchmark evidence. Resolution, samples, denoising, geometry, textures and runner variance can materially change render time.
- Do not promise 5–10 minute parallel full-film rendering or assume all 29 shots map one-to-one to 30–40 PNGs. Benchmark the actual production scene and a representative 1080×1920 shot before scheduling the full batch.

### E. Locked next sequence

1. Fix the final workflow-summary quoting bug and rerun the proof workflow; preserve the current render/QC evidence.
2. Read back the run conclusion, artifact ID, all four MP4s, manifest and QC JSON. Confirm every file and its decode/motion result.
3. Human-review the four proof MP4s for bridge silhouette, engineering correctness, medical clarity and Hindi typography.
4. Only after approval, implement the detailed 29-shot Blender asset/animation batches at the final 1080×1920, 30 fps target.
5. Reuse the existing Maya2 voice assets and mastered MP3; no TTS regeneration. Final mux duration remains **107.448 seconds**.
6. Measure one representative final-resolution shot before estimating total render time. Do not use the proof benchmark as a guaranteed full-film runtime.

**IMPLEMENTED:** Cycles CPU multi-angle Blender proof renderer and FFmpeg proof assembler; corrected workflow source pushed to main (short commit `81a1a27` as supplied).

**INTEGRATED:** Blender 5.2.5 + Cycles CPU; Pango/HarfBuzz Hindi overlays; FFmpeg proof assembly; machine-readable timing/QC reporting.

**REUSED:** existing Blender preflight and existing voice Release; no TTS regeneration.

**TEST EVIDENCE:** run `53076196544`; 9 Blender PNG masters / 15.435 s; FFmpeg assembly / 4.941 s; four MP4s reported PASS with 72/72 unique frames and full decode PASS.

**SECURITY & EXECUTION-BOUNDARY:** no paid compute, Wan/Modal, new credentials, TTS call, public publishing, Release overwrite or full 29-shot render.

**SHA:** corrected implementation short SHA `81a1a27`; full SHA and workflow blob SHA require GitHub readback.

**BLOCKERS:** final workflow-summary step quoting bug; full Actions conclusion and artifact ID need readback; human visual approval and representative final-resolution benchmark remain pending.

**STATUS:** proof render/QC stages PARTIAL-GREEN by reported step evidence; overall workflow PARTIAL until summary fix/rerun. Full production NOT STARTED.


## Corrective audit — Blender proof pipeline, documentation drift and workflow summary — 2027-01-01

**REGISTER FIRST — this corrective record is the authority for the next implementation.** The user supplied a line-by-line audit of earlier mistakes. Rechecking the current `main` files shows some items were already corrected in the later Cycles/multi-angle implementation, while several documentation/status defects remain. Do not blindly reapply stale audit claims; verify current source and preserve evidence.

### 1. Mistakes and correct decisions

| Area | Earlier mistake / risk | Correct path |
|---|---|---|
| Blender render engine | Initial code used unsupported `BLENDER_EEVEE_NEXT`; switching to `BLENDER_EEVEE` alone would leave headless OpenGL risk unproven. | Keep pinned Blender 5.2.5 **Cycles CPU**. Current proof source already sets `CYCLES` / CPU. Do not revert to Eevee without a successful headless runner test. |
| Hindi typography | Native Blender FONT text was proposed for Devanagari, risking broken matras/ligatures. | Keep Hindi out of Blender FONT objects; render transparent SVG/PNG using Pango + HarfBuzz (`rsvg-convert`) and composite downstream. Current `assemble_proof.py` already follows this. |
| Workflow expression | Escaped `\${{ github.ref }}` was invalid in YAML. | Use the literal GitHub expression `${{ github.ref }}`. Current workflow readback already has the correct expression. |
| Render masters | Direct MP4-only Blender output would lose the requested image-sequence masters. | Blender renders PNG masters; downstream FFmpeg assembles proof MP4s. Current proof code already follows this. Preserve PNGs as evidence/artifact. |
| Camera tracking | Location-only camera movement can lose the subject. | Camera must use a Track To constraint or equivalent target tracking. Current `make_camera` already creates a Track To target; verify animation retains the constraint. |
| Workflow summary | Nested shell/Python quoting caused final summary step failure after earlier render/QC steps. | Replace nested `python -c` quoting with a standalone Python heredoc (or a checked helper script); validate shell/YAML and run Actions to confirm final job conclusion. |
| Documentation | Plan header still said preflight pending; literal `\\n` artifacts; stale status and legacy v7.4 references remained in production register. | Update header/status, replace literal escape text with real newlines, remove obsolete v7.4 execution dependencies, and explicitly distinguish historical records from current state. |

### 2. Verified current source state before correction

- `proof_render.py` blob SHA: `120731befa5822cb69f9e342a118f45d87e8f7a0`. Readback confirms `scene.render.engine = "CYCLES"`, CPU device, and camera Track To target/constraint. No native Blender FONT creation was found in the inspected source.
- `assemble_proof.py` blob SHA: `3358f0f97027f68d6768ce31e0a4f4b0c1bfb830`. Readback confirms `rsvg-convert` with Pango + HarfBuzz for Hindi overlay PNGs, followed by FFmpeg assembly.
- Proof workflow blob SHA: `476b0495e508be15bd27150698d8f998dcb0fa3e`. Readback confirms the concurrency expression is correct and not escaped.
- Current docs still contain stale status/wording: production-plan header says preflight pending; production-register header says implementation pending and retains v7.4 files in mandatory reads. These must be corrected.
- Earlier run `53076196544` reported render/assembly/QC success but the final Workflow summary step failed. Treat overall run as PARTIAL until a clean rerun confirms the full workflow conclusion.

### 3. Register-first implementation authorization

Approved corrective scope:
1. Make the final workflow-summary step quote-safe using a heredoc or standalone helper; do not change render logic unnecessarily.
2. Run syntax validation (Python compile and YAML parse) and verify the workflow expression.
3. Update plan and production register headers/status, remove obsolete v7.4 mandatory execution reads, and repair literal escaped-newline artifacts.
4. Update this MASTER_REGISTER with exact commit/blob SHAs and readback evidence after implementation.
5. Rerun the proof workflow only after the above is committed. Inspect complete run conclusion, artifact, manifest and QC before declaring GREEN.

### 4. Quality and execution boundaries

- Keep Blender 5.2.5 + Cycles CPU for headless Actions until another engine has runtime evidence.
- Keep PNG masters and Pango/HarfBuzz Hindi overlay pipeline.
- Maintain real 3D geometry and camera/object/environment animation for final shots. Multi-angle PNG + FFmpeg zoompan/xfade is acceptable as a proof assembly technique only; it is not a substitute for continuous Blender animation in final production.
- Do not regenerate Maya2 voice; retain the existing mastered MP3 and 107.448-second final timeline.
- No Wan/Modal/H100, paid service, new credential, YouTube publishing, Release overwrite or full 29-shot render in this correction.
- No final-render timing promise from the low-resolution proof benchmark; benchmark a representative 1080×1920 production shot.

**STATUS AT REGISTRATION:** current source has Cycles CPU, Pango/HarfBuzz overlays, PNG masters, Track To and correct concurrency expression; summary-step and documentation corrections are pending. Overall proof workflow remains PARTIAL pending clean rerun.

## Corrective implementation and documentation sync — 2027-01-01

This entry follows the corrective audit registered immediately above. It records only changes actually committed/read back; it does not claim a new Actions run.

### IMPLEMENTED
- Workflow `.github/workflows/howrah-bridge-gutka-blender-proof.yml`: replaced nested `python3 -c` quoting in the final Workflow summary step with a Python heredoc and a safe missing-QC fallback.
- Workflow fix commit: `550b788344a1598383d65cc0da7ead3213afffd9`.
- Workflow blob SHA after readback: `d9d7af4ed29d653f263a4674106ec25f74d5c63e`.
- Existing renderer/assembly source was audited and intentionally not needlessly changed: Cycles CPU is already configured; no native Blender FONT creation was found; Pango/HarfBuzz overlay is already used; camera Track To constraint is already present; PNG masters are already emitted; concurrency expression is already correct.

### DOCUMENTATION CORRECTION
- Production plan commit: `34b1a4d51173acebffb5c8639e380802e63a80ad`; blob SHA `ae47e0cd96e892896d48c870c36900e29270b0be`.
  - Header now records preflight PASS and proof output stages reported PASS, with overall workflow summary rerun pending.
  - Headless renderer contract corrected to Blender 5.2.5 Cycles CPU, PNG masters and downstream FFmpeg; removed stale Eevee statement from current visual specification.
  - Historical pending statements updated to point to the later proof run and current gates.
- Production register commit: `8c02f6d546761fdacc25a6cc7bd178ac4000b5be`; blob SHA `19560c6d3af7f374288469b6fcb0e6e6e9cd9e1e`.
  - Header/status updated from implementation pending.
  - Legacy Explainer Engine v7.4 files removed from Mandatory reads.
  - Workflow separation now describes Blender shot batches, Pango/HarfBuzz Hindi and FFmpeg downstream assembly; old “assemble with v7.4” direction removed.
  - Current proof status and next gates updated.

### VERIFIED / NOT RE-IMPLEMENTED
- Renderer source readback before this correction: `proof_render.py` blob `120731befa5822cb69f9e342a118f45d87e8f7a0`; Cycles CPU and Track To present.
- Assembly source readback: `assemble_proof.py` blob `3358f0f97027f68d6768ce31e0a4f4b0c1bfb830`; Pango/HarfBuzz overlay pipeline present.
- Workflow readback before correction already had the correct literal concurrency expression. The stale audit claim about the current workflow's escaped expression was not re-applied.
- GitHub integration can update/read repository files and inspect runs, but does not expose workflow dispatch. The new summary fix has **not** yet been executed on a new run. No syntax-test or clean-run success is claimed.

### SECURITY & EXECUTION-BOUNDARY
- No new credentials, paid services, Wan/Modal/H100, TTS regeneration, Release mutation, YouTube publishing or full 29-shot render.
- Existing voice Release and mastered MP3 remain untouched.
- Final production still requires continuous genuine Blender 3D animation; multi-angle PNG + FFmpeg motion remains proof-only and cannot be used as a slideshow substitute.

**TEST EVIDENCE:** GitHub source readback confirms updated workflow and both corrected documents. No new Actions run after the summary fix.

**SHA:** workflow `550b788344a1598383d65cc0da7ead3213afffd9`; plan `34b1a4d51173acebffb5c8639e380802e63a80ad`; production register `8c02f6d546761fdacc25a6cc7bd178ac4000b5be`.

**BLOCKER:** run the corrected workflow and verify overall conclusion, artifact contents and QC. Static source readback is not runtime validation.

**STATUS:** SOURCE/DOCUMENTATION GREEN by GitHub readback; RUNTIME PARTIAL pending corrected Actions run; full 29-shot production NOT STARTED.


### Documentation follow-up readback — 2027-01-01

- Production register mandatory reads were corrected in commit `e503cc4643a4adb2c1931674f8a97deae6159d86`; blob SHA `5fe03894b89bfe876ead27e213414880411f450b`. Removed legacy v7.4 builder files from this project's mandatory execution reads and replaced them with Blender scripts/workflow and the authoritative production plan.
- Production register stale “No TTS or video render has been run yet” statement and old v7.4 assembly instruction were corrected in the same commit.
- Production plan literal backslash-newline artifacts were normalized in commit `cf46405caea5ebb8cd969f62920f7c2102c8e65d`; blob SHA `4eb341bc224b903a6666d44b94b8c5b942a5e152`.
- Final readback confirms plan header now states Blender environment preflight PASS and proof render stages reported PASS; production register header reflects SCRIPT GREEN / VOICE GREEN / proof output reported PASS / overall workflow PARTIAL.
- Current workflow summary source contains a Python heredoc and no old nested `python3 -c '` block. The current workflow expression is literal `${{ github.ref }}`.
- Historical v7.4 mentions elsewhere in the repository-wide MASTER_REGISTER refer to other productions or historical records; they were not deleted. Only this project's production-register execution dependencies were removed.
- **No runtime claim:** the corrected workflow has not yet been dispatched. Source readback is complete; shell/YAML validation and a clean Actions run remain outstanding.

**LATEST STATUS:** documentation/source corrections committed and read back. Runtime remains PARTIAL pending a new proof run using the corrected summary step.


## Visual Asset Engine — Open-source design/PNG toolchain proposal — 2027-01-01

**REGISTER FIRST — no fork, vendor import, deployment, code integration, credential setup, or production change is authorized by this registration.** The user wants all visual/PNG creation options discussed in this conversation recorded before any implementation, and intends to fork selected repositories into their own GitHub account.

### 1. Objective
Build a free-first, reusable Visual Asset Engine for Root Media Cloud / Sanskaroot. Generate high-quality transparent PNG, SVG and other visual assets with the lightest suitable tool. Blender is reserved for genuine 3D geometry, camera/object/environment animation and 3D renders; it must not be the default tool for simple titles, icons, charts, labels, maps or flat infographics.

### 2. Candidate repositories and canonical source links

| Project | Canonical source / repository | Primary use in our pipeline | License / source caveat |
|---|---|---|---|
| OpenTempl | https://github.com/noah-thing/opentempl | Template-driven posters, social graphics, title cards, charts/tables, transparent PNG, SVG and reusable design templates; investigate its MCP workflow. | MIT. Verify third-party fonts, Iconify icons and Unsplash assets separately. |
| Graphite | https://github.com/GraphiteEditor/Graphite | Node-based procedural vector/raster artwork, repeatable graphics and motion-design experiments. | Repository reports Apache-2.0 and MIT license files; audit per component/dependency before redistribution. |
| HyCanvas | https://github.com/hyscaler/HyCanvas | Self-hosted team design studio: posters, slides, video, whiteboards, docs; PNG/SVG/GIF/MP4 export and MCP/API workflows. | AGPL-3.0-only from v0.3.17; releases through v0.3.16 were Elastic License 2.0. Network-modified deployments have source-offer obligations. Evaluate before forking/customizing. |
| Krita | https://invent.kde.org/graphics/krita.git (canonical); https://github.com/KDE/krita (read-only mirror) | Digital painting, hand-drawn illustrations, textures, character art and matte-painting assets. | GPL-3.0. GitHub is an official read-only mirror; do not treat it as the canonical upstream for contribution/fork maintenance. |
| Inkscape | https://gitlab.com/inkscape/inkscape | SVG-first vector illustrations, logos, icons, maps, diagrams and precise transparent PNG export. | GPL family; confirm exact version/file notices and extensions before redistribution. Canonical source is GitLab, not the old GitHub organization mirror. |
| Blender | https://projects.blender.org/blender/blender (canonical); https://github.com/blender/blender (official read-only mirror) | Genuine 3D modelling, geometry, materials, lighting, camera animation, simulations and rendered PNG/EXR sequences. | GPL-3.0-or-later for Blender as a whole, with file-level exceptions/notices. GitHub is a read-only mirror. Keep the current Blender 5.2.5 Cycles CPU runner baseline unless a separately tested upgrade is approved. |

### 3. Work allocation / selection rules
- OpenTempl: first candidate for fast template-based PNG/title-card/infographic production and AI-assisted editable design.
- Inkscape: preferred for clean SVG-native vector assets and deterministic batch SVG-to-PNG export.
- Graphite: evaluate for procedural/node-based artwork and future motion graphics; not a mandatory dependency.
- Krita: optional manual illustration/painting workstation; use only when painterly artwork is needed.
- HyCanvas: optional larger self-hosted studio; do not select by default until AGPL obligations, Postgres/Docker footprint, authentication, storage and server costs are understood.
- Blender: only for visual elements where 3D materially adds value. Do not render flat PNGs in Blender merely because it is already in the pipeline.
- Lightweight SVG/Python/FFmpeg asset generation may be used for simple deterministic charts, labels, maps and compositing where it is more efficient; this does not require importing another full editor.

### 4. Asset reuse and quality requirements
- Create a versioned asset library with source project, editable master (where available), exported PNG/SVG, dimensions, alpha/transparency status, font list, license/provenance, SHA256 and intended reuse tags.
- Render/export once; reuse the verified asset instead of regenerating it. Never repeat paid generation or expensive rendering when an approved asset already exists.
- Validate PNG dimensions, alpha channel, color profile, font fallback, Hindi/Devanagari shaping, visual clipping and file checksum before marking an asset reusable.
- Prefer SVG or editable source as the master; PNG is a delivery/export format, not the only retained source.
- Maintain separate 16:9, 9:16 and 1:1 templates where needed; do not upscale low-resolution exports as a substitute for correct-size rendering.
- Keep video narration, TTS, music, Blender render and YouTube publishing workflows untouched by this proposal.

### 5. Fork/import plan — user-owned forks only
- The user may fork GitHub-hosted OpenTempl, Graphite and HyCanvas after reviewing their repository notices and current licenses.
- Krita and Blender GitHub URLs are read-only mirrors; their canonical upstreams are KDE Invent and projects.blender.org. Inkscape's canonical upstream is GitLab. A GitHub mirror fork may be useful for experimentation but is not the authoritative upstream contribution path.
- Do not automatically fork, clone into Root Media Cloud, vendor source, copy bundled stock assets, or create submodules until the user supplies/identifies the fork URLs and confirms the chosen integration route.
- Preserve upstream attribution, LICENSE/NOTICE files, third-party asset/font notices and trademark restrictions. A fork is not permission to rebrand upstream marks as Sanskaroot.
- HyCanvas AGPL review is a mandatory gate before embedding, modifying and exposing it over a network. Keep it a standalone service unless a later legal/architecture review approves another route.

### 6. Register-first implementation sequence
1. User forks or confirms which repositories they want to own; record exact fork URLs and default branches.
2. Audit each selected repository: license/version, active maintenance, build prerequisites, dependencies, security advisories, export fidelity, offline behavior, API/MCP capabilities, resource footprint and Windows/Linux compatibility.
3. Select one primary template editor (OpenTempl is the initial candidate), one SVG tool (Inkscape), and optional specialist tools only when justified.
4. Design a separate `VISUAL_ASSET_ENGINE` module boundary; do not couple the editor source into the Blender renderer.
5. Implement a small, non-destructive proof: create one Hindi title PNG, one transparent icon/illustration, one infographic/chart and one SVG master; verify each export and reuse path.
6. Register exact source commits, licenses, test evidence, artifact hashes, performance, blockers and rollback plan before expanding.
7. Only after proof acceptance, integrate asset manifests/library and optional MCP/editor automation with Root Media Cloud.

### 7. Security, cost and execution boundaries
- Free-first; no new paid API, image-generation credit, cloud server, domain, subscription, or unexpected billing.
- No API keys or credentials required for basic local PNG/SVG exports. If any optional AI provider key is proposed, request explicit approval and keep it outside Git.
- Do not run install scripts blindly; inspect scripts, dependency lockfiles, postinstall hooks, build steps and network calls first.
- No production deployment, public endpoint, user account/workspace migration, or external asset upload without explicit approval.
- No destructive changes, existing repository history rewrite, release overwrite or unrelated workflow modification.
- Keep this proposal separate from the Howrah Bridge Blender production gates; no full film render or TTS regeneration is implied.

### 8. Current status and acceptance gates
**STATUS: REGISTERED / NOT IMPLEMENTED.**
- **IMPLEMENTED:** none. This is a planning/register update only.
- **INTEGRATED:** none. No repositories have been forked or vendored by the assistant.
- **REUSED:** existing Blender pipeline remains unchanged; SVG/Pango/HarfBuzz and FFmpeg may continue to be used where already present.
- **TEST EVIDENCE:** candidate repository pages and their published license/source notes reviewed; no code build, installation, export test or security audit has run.
- **SECURITY & EXECUTION-BOUNDARY:** no credentials, paid service, deployment, fork creation, submodule, vendor import or production change.
- **SHA:** pending GitHub commit and post-write readback.
- **BLOCKERS:** user-owned fork URLs/selection; full license/dependency/security audit; proof export tests; final architecture decision.
- **NEXT ACTION:** user forks or confirms selected repositories and shares the fork URLs. Then read each upstream and fork register-first before any implementation.



## Visual Asset Engine — Sanskaroot fork inventory and Root Media Cloud links — 2027-01-01

**REGISTER UPDATE FIRST — repository inventory verified from the authenticated GitHub account `sanskaroot` before any source integration.**

### 1. Verified user-owned repositories

The authenticated GitHub repository listing returned the following nine visual-tool repositories under `sanskaroot`. All nine are visible, public repositories with owner/admin access. Their default branches are recorded below.

| Tool / repository | Sanskaroot repository link | Upstream source | Default branch | Intended role |
|---|---|---|---|---|
| OpenTempl | https://github.com/sanskaroot/opentempl | https://github.com/noah-thing/opentempl | `main` | Template-based PNG, title cards, posters and infographics |
| Graphite | https://github.com/sanskaroot/Graphite | https://github.com/GraphiteEditor/Graphite | `master` | Procedural node-based vector/raster design |
| HyCanvas | https://github.com/sanskaroot/HyCanvas | https://github.com/hyscaler/HyCanvas | `development` | Self-hosted collaborative design studio; AGPL review gate |
| GIMP | https://github.com/sanskaroot/gimp | https://github.com/GNOME/gimp | `master` | Raster image editing, compositing, masks and PNG processing |
| MyPaint | https://github.com/sanskaroot/mypaint | https://github.com/mypaint/mypaint | `master` | Digital painting, brushwork and illustration |
| SVG-Edit | https://github.com/sanskaroot/svgedit | https://github.com/SVG-Edit/svgedit | `master` | Lightweight SVG editing and vector assets |
| Penpot | https://github.com/sanskaroot/penpot | https://github.com/penpot/penpot | `develop` | Browser-based design studio and design systems |
| Bforartists | https://github.com/sanskaroot/Bforartists | https://github.com/Bforartists/Bforartists | `master` | Blender-derived 3D authoring interface/workflow |
| Godot | https://github.com/sanskaroot/godot | https://github.com/godotengine/godot | `master` | Real-time interactive 2D/3D scenes and applications |

**Inventory evidence:** GitHub authenticated account login = `sanskaroot`; account repository listing returned all nine exact `sanskaroot/<name>` repositories, each with the default branch above and public visibility. The repositories have been linked here by their canonical GitHub URLs. The current connector's repository metadata response does not expose the fork `parent/source` fields, so upstream parentage is recorded from the exact upstream/fork name mapping but has not been independently verified from those API fields.

### 2. Not forked / canonical-source exception list

The following three were not present in the authenticated `sanskaroot` repository inventory and are therefore **not recorded as forked**:

- **Krita:** canonical source https://invent.kde.org/graphics/krita ; GitHub mirror https://github.com/KDE/krita is read-only.
- **Inkscape:** canonical source https://gitlab.com/inkscape/inkscape ; GitHub is not the canonical project source.
- **Blender:** canonical source https://projects.blender.org/blender/blender ; GitHub mirror https://github.com/blender/blender is read-only.

These are optional source/mirror exceptions, not blockers for registering the nine repositories above. No further fork is required for this inventory task.

### 3. Root Media Cloud integration map

Root Media Cloud remains the master controller and integration boundary. The nine repositories are independent upstream/fork workspaces; they are not copied into the Root Media Cloud Git history.

- **Template/design:** OpenTempl (primary candidate), Penpot (browser-based design workspace), HyCanvas (standalone-only pending AGPL and infrastructure review).
- **Raster/painting:** GIMP (general raster processing), MyPaint (illustration/painting).
- **Vector:** SVG-Edit (lightweight SVG editing); preserve SVG as editable master and export PNG for delivery.
- **Procedural graphics:** Graphite (optional node-based design evaluation).
- **3D:** Bforartists (optional Blender-derived alternative); keep the existing Blender production pipeline as the primary genuine 3D renderer until a measured replacement passes.
- **Interactive real-time scenes:** Godot (separate specialist path; not a default video renderer).

**Linking rule:** Root Media Cloud may invoke approved tools through a narrow adapter, CLI/API/MCP or separately hosted service after audit. Do not vendor complete repositories, add submodules, trigger builds, deploy services or expose network endpoints merely because a repository is linked in this register.

### 4. License, security and integration gates

- Treat every fork's current license and upstream license as **pending version-specific verification** before redistribution, embedding or network deployment. Preserve LICENSE, NOTICE, attribution, trademarks, fonts, icons and bundled media notices.
- HyCanvas is a mandatory legal/architecture review before any network-accessible modified deployment because AGPL obligations may apply.
- Inspect dependency lockfiles, build scripts, install/postinstall hooks, network access, security advisories, export quality, offline behavior and Windows/Linux compatibility before installation.
- Free-first: no paid APIs, cloud services, new credentials, subscriptions or unexpected billing.
- No production deployment, source import, submodule, destructive change, workflow change or public endpoint without explicit approval.
- Keep Blender, TTS, narration, existing render workflows, Releases and YouTube publishing untouched by this registry update.

### 5. Status and evidence

- **IMPLEMENTED:** repository inventory and links added to this register.
- **INTEGRATED:** no tool source code, package, submodule, API adapter or service has been integrated into Root Media Cloud.
- **REUSED:** none newly invoked; existing media/render pipelines remain unchanged.
- **TEST EVIDENCE:** authenticated GitHub account listing returned 33 repositories total; all nine named visual-tool repositories were present under owner `sanskaroot`, public visibility, with default branches recorded above. Post-write readback confirmed all nine exact URLs and the complete inventory section.
- **SECURITY & EXECUTION-BOUNDARY:** documentation/link-only change; no clone, build, install, credential, deployment, billing, release, render or publishing action.
- **COMMIT SHA:** `543c30d8a05e370873086116c651dc5d9bd76e63`.
- **REGISTER BLOB SHA (readback):** `bce97baa89ce86e43e35a22f56293f7659894616`.
- **BLOCKERS:** per-repository license/dependency/security audits; proof exports; adapter architecture; tool selection for production.
- **STATUS:** REGISTRY/LINKS GREEN — implementation and runtime integration remain NOT STARTED.


## YouTube Engine 7.4 → 7.5 — Visual Asset Production Blueprint — 2027-01-01

**REGISTER FIRST:** this section defines the asset catalogue and tool responsibilities for the 7.5 production pipeline. It is a planning/architecture register only. No repository source, renderer, workflow, credentials, model weights, deployment or publishing pipeline was changed by this entry.

### A. Production principles and truthful image categories

1. **Photographic truth vs photorealistic generation:** a genuine real-world photograph must come from a camera/original footage or a properly licensed stock-photo source. An AI-generated photorealistic image may look real but is synthetic and must never be represented as documentary evidence.
2. **Editing is not generation:** GIMP, MyPaint, SVG-Edit, Penpot, Graphite and OpenTempl are primarily editing/design/painting/vector/procedural tools. They do not independently provide a general-purpose high-quality photorealistic image-generation model. OpenTempl's optional Generate feature requires a user-supplied external API key and may incur provider charges; keep it disabled by default under the free-first policy.
3. **3D is not photography:** Blender/Bforartists can create physically plausible, controllable 3D environments, products, diagrams and camera moves. They are suitable for reconstructions and explanatory scenes, but must not be labelled as authentic footage.
4. **4K target presets:** landscape master = 3840×2160 (16:9); vertical master = 2160×3840 (9:16); square = 2160×2160 (1:1). Preserve editable masters and render delivery exports from them. These are target presets, not proof that every listed application has native 4K timeline/render capability.
5. **Source-of-truth:** preserve editable project (SVG/JSON/native project/BLEND) and source media, export PNG/EXR/video as required, record provenance, licence, model/checkpoint, prompt/workflow, dimensions, alpha, colour profile and SHA-256.
6. **Do not create a slide show by default:** 7.5 must use visual assets as story shots, layered motion scenes, animated diagrams and cutaway inserts, not a sequence of static presentation slides.

### B. Asset catalogue — what each project can produce

| Project | Assets it can prepare for YouTube 7.5 | Best use / difficulty | Limitations and hand-off |
|---|---|---|---|
| OpenTempl — https://github.com/sanskaroot/opentempl | 16:9/9:16 thumbnail layouts, title/end cards, episode covers, chapter cards, quote cards, stat cards, comparison cards, maps/labels assembled from assets, lower-third design, branded social cut-down covers, transparent PNG/SVG, PDF, GIF/MP4 exports | **EASIEST** for repeatable branded graphics and quick design variants | Template/layout engine, not a true photo-real AI engine. Export scale and font/render fidelity need test at target dimensions. Its optional external Generate feature requires a supplied provider key and can bill externally; do not enable by default. Keep editable OpenTempl file plus PNG/SVG export. |
| Graphite — https://github.com/sanskaroot/Graphite | Node-based vector/raster compositions, procedural patterns, repeatable backgrounds, abstract textures, geometric diagrams, data-art, reusable graphic effects and design variants | Medium; useful for procedural assets that should be reproducible | Not the first choice for documentary photography or conventional 3D. Validate project maturity, export/API and batch automation before adoption. |
| HyCanvas — https://github.com/sanskaroot/HyCanvas | Deck/storyboard planning, timeline rough cuts, animated title cards, caption layouts, whiteboard diagrams, charts/tables, SVG/PNG/PDF/GIF/Lottie/video exports and editorial review boards | Medium/high; useful as a broader editorial workspace if self-hosting is justified | Not a default renderer until AGPL-3.0 obligations, server/storage/database, authentication, resource use and export parity are audited. Some publishing/planner functions may be local/mock only; do not assume social publishing works. |
| GIMP — https://github.com/sanskaroot/gimp | Photo cleanup, cut-outs, alpha masks, background removal/refinement, compositing, colour correction, thumbnail finishing, texture overlays, channel art, image restoration, transparent PNG and batch image processing | **EASY** for post-processing and final polish | Does not create original photorealistic scenes from text. Upscaling/resizing does not restore missing real detail. Preserve source layers and export proof. |
| MyPaint — https://github.com/sanskaroot/mypaint | Hand-painted illustrations, historical/educational scene concepts, brush textures, skies, clouds, smoke, foliage, stylised backgrounds, storybook/children's art and hand-drawn overlays | Easy for artists; medium for a repeatable production workflow | Painterly output, not a camera-real image engine. No assumption of automated batch pipeline until tested. |
| SVG-Edit — https://github.com/sanskaroot/svgedit | Clean editable SVG icons, labels, arrows, flowcharts, maps, timelines, callouts, process diagrams, logo/brand marks, transparent vector elements and scalable lower-thirds | **EASIEST** for lightweight reusable vector graphics | Not raster photo editing or AI image generation. Save SVG master; rasterize to exact 4K canvas only at composition/export time. |
| Penpot — https://github.com/sanskaroot/penpot | Brand kits, thumbnail systems, UI/device mockups, dashboard mockups, app/browser screens, layout systems, reusable components, storyboards, infographic layouts and review prototypes | Easy/medium for design systems and team review | Primarily design/prototyping; not a 3D renderer or photoreal image generator. Confirm export automation and self-hosting requirements before engine integration. |
| Bforartists — https://github.com/sanskaroot/Bforartists | 3D scene assets, environments, props, camera angles, product shots, architectural reconstructions, terrain, maps, particles, smoke/fog, lighting, materials, 3D typography, still renders, turntables and animated shots | Medium/hard; specialist 3D production | Blender-derived workflow, not a separate photoreal AI model. Use only if its UI/workflow materially helps; avoid maintaining duplicate Blender/Bforartists pipelines without reason. |
| Godot — https://github.com/sanskaroot/godot | Interactive 2D/3D explainer scenes, animated process simulations, UI/app walkthroughs, maps, dashboards, data-driven scenes, camera paths and real-time visualisations; capture rendered frames/video for edit | Harder; specialist real-time scenes | Not the default cinematic renderer or AI image generator. Validate capture quality, deterministic playback and export integration before use. |

### C. Canonical projects discussed but not present as Sanskaroot forks

| Project | Canonical source | 7.5 asset responsibility | Status |
|---|---|---|---|
| Krita | https://invent.kde.org/graphics/krita | Hand-painted concept art, matte paintings, character/prop illustrations, texture painting, frame-by-frame 2D animation and paint-over fixes | Not forked; canonical source is GitLab |
| Inkscape | https://gitlab.com/inkscape/inkscape | Precise vector maps, diagrams, logos, charts, typography paths and batch SVG-to-PNG export | Not forked; canonical source is GitLab |
| Blender | https://projects.blender.org/blender/blender | Main 3D production: photoreal/stylised scene renders, physically based materials, geometry nodes, camera animation, particles, environments and 3D motion graphics | Not forked; canonical source is projects.blender.org; GitHub mirror is read-only |

### D. Genuine photography and photorealistic image-generation gap

**For genuine real photographs:** use original camera footage/stills or licensed stock-photo sources with per-asset licence/provenance records. OpenTempl's photo search may help source Unsplash imagery, but each asset's licence/attribution and suitability must be checked before use. Do not label stock or AI imagery as footage captured by the production team.

**For photorealistic synthetic images:** the current nine-repository fork set has no dedicated general-purpose AI image-generation backend. Recommended candidate to evaluate separately is **ComfyUI**:
- Upstream: https://github.com/Comfy-Org/ComfyUI
- Capabilities: reusable node workflows for image generation/editing, inpainting/outpainting, reference conditioning, upscaling, segmentation, depth and video/model workflows; local API supports pipeline integration.
- It is a new candidate only — **not forked, not installed, not integrated, not approved for production**.
- Repository code is GPL-3.0; each model/checkpoint/LoRA has its own separate licence and commercial-use restrictions that must be checked independently.
- GPU/VRAM, RAM, model download size, render time and storage must be benchmarked. On low-memory/no-discrete-GPU machines, local generation may be impractical; cloud GPU use is not allowed without explicit cost approval.
- Never assume "open source code" means every model weight is open or commercially usable.

### E. Recommended YouTube Engine 7.5 asset workflow

1. **Script/storyboard parser:** convert approved narration into shot IDs, scene purpose, factual claims, required assets, aspect ratio, duration and source/provenance requirements.
2. **Asset planner:** choose source type: genuine photo/footage, AI-generated illustrative image, 2D vector, painted art, 3D render, or data graphic. Flag claims needing documentary evidence.
3. **Asset creation:** 
   - quick branded cards/layouts → OpenTempl;
   - vector labels/maps/flowcharts → SVG-Edit or Inkscape;
   - factual photo cut-outs/compositing/cleanup → GIMP;
   - painted illustrations/texture/paint-over → MyPaint or Krita;
   - genuine 3D scenes and cinematic shots → Blender (Bforartists only if justified);
   - procedural design → Graphite;
   - interactive data-driven explainer → Godot;
   - collaborative storyboards/editorial layouts → Penpot or HyCanvas after audit;
   - AI photoreal image generation → ComfyUI only after separate approval and model/licence/hardware tests.
4. **Asset normalisation:** transparent PNG where needed; SVG/native master retained; EXR for suitable 3D render passes; exact canvas presets; safe margins; Hindi/Devanagari shaping and font embedding/licensing checks.
5. **Motion assembly:** feed approved stills, layered PNG/SVG, Blender renders and data-driven scenes into the existing 7.5 motion/render pipeline (HyperFrames/GSAP/Three.js/FFmpeg as already approved). No slide-show substitution; every still must have a deliberate camera, parallax, typography or compositing treatment where appropriate.
6. **Quality gates:** visual inspection; correct facts/source; no invented documentary details; dimensions/aspect ratio; no clipping; alpha edge check; colour profile; text readability; asset hash; complete decode/render QC; source and licence manifest.
7. **Reuse-first policy:** generate/paint/render once, register and hash it, reuse approved masters across episodes/Shorts/thumbnails. Do not regenerate an already-approved voice, music or asset unless the user requests a change or QC finds a defect.

### F. Easiest and highest-value starting set

- **First production-ready candidates:** OpenTempl + SVG-Edit + GIMP. Together cover branded cards, vector diagrams and image finishing with the lowest conceptual complexity.
- **Illustration layer:** MyPaint (Krita canonical source if later obtained) for bespoke painterly visuals.
- **Cinematic 3D layer:** existing Blender pipeline remains the source of truth; Bforartists is optional UI alternative, not a replacement requirement.
- **Specialist/phase-two:** Graphite, Penpot, HyCanvas and Godot after targeted tests.
- **Photoreal AI gap:** ComfyUI is a separate candidate and must not be silently treated as already part of the forked stack.

### G. Asset catalogue / naming / provenance fields

Every produced asset must carry: `asset_id`, `episode_id`, `shot_id`, `asset_type`, `tool_name`, `tool_version_or_commit`, `source_repository`, `source_media_uri`, `source_creator`, `licence_id`, `commercial_use_review`, `prompt_or_workflow_ref`, `model_checkpoint_and_hash` (if AI), `native_master_path`, `export_path`, `width`, `height`, `fps` (if moving), `alpha`, `colour_profile`, `sha256`, `review_status`, `reuse_tags`. No asset is production-approved without source/licence and QC fields.

### H. Status, evidence and execution boundary

- **IMPLEMENTED:** YouTube Engine 7.4 → 7.5 asset-production blueprint, tool-to-asset mapping, 4K target presets, truth/provenance rules, production sequence and quality gates registered.
- **INTEGRATED:** no visual tool source, plugin, model, API, MCP endpoint, CLI adapter or runtime service integrated in this change.
- **REUSED:** all nine previously inventoried Sanskaroot repository links; canonical Krita/Inkscape/Blender sources documented as not-forked exceptions.
- **TEST EVIDENCE:** official project documentation/repository descriptions checked for OpenTempl exports/MCP and offline/API model, HyCanvas export/editor scope, ComfyUI generation/editing/API and offline operation, GIMP layers/masks, Krita painting/animation, Inkscape PNG/SVG export and Blender rendering/geometry nodes. This is a capability-based design review, not a runtime export benchmark.
- **SECURITY & EXECUTION-BOUNDARY:** no clone, build, install, model download, API key, paid API, cloud GPU, deploy, render, Release overwrite or YouTube upload.
- **COMMIT SHA (blueprint):** `37aa9ff8abb33629c8971a32bac36854eb48d90c`.
- **REGISTER BLOB SHA (blueprint readback):** `2696b0542f1e92eeb125bc6b897f13af7a83a368`.
- **BLOCKERS:** ComfyUI approval/fork decision; model-specific licence review; hardware/GPU benchmark; per-tool export automation and 4K QC; current 7.5 code-level interface mapping.
- **STATUS:** BLUEPRINT GREEN — registration/readback verified; runtime integration and asset generation remain NOT STARTED.


### ComfyUI fork verified in account — Howrah Bridge + Gutkha sample — 2027-01-01

**REGISTER FIRST — scope update**
- User reports that ComfyUI has now been forked into the Sanskaroot GitHub account.
- Authenticated repository inventory confirms public repository `sanskaroot/ComfyUI`, default branch `master`, repository URL: https://github.com/sanskaroot/ComfyUI.
- Upstream project reference: https://github.com/Comfy-Org/ComfyUI. The current repository inventory response does not expose `parent` / `source` metadata, so the fork relationship is user-reported and the matching repository is present; parentage is not independently API-verified.
- This supersedes the earlier blueprint statement that ComfyUI was not forked. It is now **fork present, not yet installed or integrated**.

**ComfyUI responsibilities in YouTube Engine 7.5**
- Generate synthetic photorealistic reference stills, controlled concept variations, material/texture references, inpainting fixes and optional depth/segmentation guides.
- Maintain reusable node-graph workflows and record exact workflow JSON, model/checkpoint name + SHA-256, model licence/commercial-use status, seed, prompt, dimensions and output SHA-256.
- ComfyUI outputs are synthetic references/illustrations, not documentary photographs or evidence. Any AI-generated image depicting Howrah Bridge must be labelled/treated as a reconstruction/reference, not an authentic photo.
- **Production boundary for this episode:** Blender remains the final scene renderer and animation system, per the existing Blender-only lock. ComfyUI may supply approved still/reference/texture inputs only; it must not replace Blender with a video-generation model or become the final video renderer.
- No model/checkpoint download, custom node installation, server launch, cloud GPU, paid API, credentials, runtime integration or render was performed by this register change.
- Model/checkpoint and custom-node licences are separate from ComfyUI's GPL-3.0 code licence. Review each before use. Hardware feasibility remains untested; do not assume local execution on the low-memory/no-discrete-GPU laptop.

**Tool-to-asset quick list for the Howrah Bridge + Gutkha episode**
| Tool | Sample assets / role | Priority |
|---|---|---|
| Blender (canonical source) | Hooghly/Howrah Bridge establishing scene; cantilever structure and hanger layout; steel joint/hood close-ups; residue/corrosion cutaway; 6mm-to-~3mm cover comparison; fibreglass replacement; medical 3D oral-health sequence; camera animation, lighting, particles and final scene renders | PRIMARY / final 3D |
| ComfyUI fork | Synthetic visual references for bridge material/hood details, controlled corrosion texture concepts, fibreglass material references, medical illustration concepts, depth/segmentation guides and inpainting of approved reference stills | SUPPORTING / pending model and licence gate |
| GIMP | Clean masks, composite reference plates, alpha-edge repair, colour correction and texture cleanup | FINISHING |
| SVG-Edit / Inkscape canonical | Structural labels, 39+39 hanger annotations, 6mm vs ~3mm comparison, corrosion callouts, medical labels and end-card vectors | FACTUAL GRAPHICS |
| OpenTempl | Thumbnail/title/end-card layouts and branded cards | PACKAGING |
| MyPaint / Krita canonical | Hand-painted explanatory inserts, smoke/cloud/foliage paintovers and stylised medical concept overlays | OPTIONAL ILLUSTRATION |
| Graphite | Procedural patterns, abstract corrosion/metal textures and reusable graphic treatments | OPTIONAL |
| Penpot / HyCanvas | Storyboard/review boards and layout prototypes; HyCanvas remains gated by AGPL/self-hosting audit | REVIEW ONLY |
| Godot | Not required for this episode; reserve for interactive/data-driven explainer simulations | NOT IN FIRST SAMPLE |

**Sample-first plan — reuse the locked production**
- Existing episode: “How We Damaged Howrah Bridge?”; 11 scenes / 29 shots; 107.448-second mastered narration; vertical 1080×1920, 30 FPS.
- Reuse existing `suraj_maya2` mastered audio and the existing 11-scene script/voice manifest. Do not regenerate TTS, music or narration.
- Sample three shots from the existing storyboard before expanding:
  1. **S01 — Establishing:** cinematic 3D Howrah Bridge over the Hooghly; slow controlled camera push; atmospheric dawn; subtle gutkha-stain evidence shown only on the relevant protective hood surfaces, not exaggerated across the bridge.
  2. **S03 — Steel joint macro:** Blender close-up of protective hood and joint; layered engineering cutaway with a clearly marked residue/corrosion concept. Do not visually claim structural failure or bridge-collapse risk.
  3. **S05 — Cover comparison:** engineering comparison showing original 6mm cover versus approximately 3mm reported remaining thickness; dimension labels and source qualifier must be readable. This is an explanatory reconstruction, not a forensic measurement.
- First approval deliverable: one short storyboard/shot-spec package with camera, lens, lighting, material, geometry, text-safe area, timing and asset provenance. Then build one Blender sample shot and QC it before producing the remaining shots.
- The sample must be a moving 3D shot, not a slideshow. No new voice/music. Do not overwrite an existing Release asset or publish to YouTube.

**Acceptance / evidence gates**
1. Register update committed before any sample implementation.
2. Confirm exact existing episode script/manifest and audio asset references from the repository before building the .blend scene.
3. Inspect ComfyUI fork README, requirements, custom-node policy and model licences before installing or executing anything.
4. Build the first sample in Blender; inspect the rendered frame/video, verify 1080×1920/30 FPS and decode, and preserve editable .blend plus source manifest.
5. Reuse existing approved audio; no new TTS or music generation.
6. Record file paths, hashes, tool versions, source/model licences, QC evidence and commit SHA.

**Status**
- **IMPLEMENTED:** ComfyUI fork presence and its bounded role registered; episode-specific asset list and three-shot sample plan registered.
- **INTEGRATED:** none. ComfyUI and the other visual tools are not yet wired into Root Media Cloud.
- **REUSED:** locked 11-scene/29-shot plan and existing narration are designated for reuse; no new audio generated.
- **TEST EVIDENCE:** GitHub account repository search returned `sanskaroot/ComfyUI`, public, default branch `master`. Fork parent metadata not exposed by this result. No ComfyUI runtime/model test or Blender render has run.
- **SECURITY & EXECUTION-BOUNDARY:** no install, model/custom-node download, credential, paid service, cloud GPU, workflow trigger, Release overwrite or YouTube upload.
- **BLOCKERS:** read-only inspect exact storyboard/manifest/audio paths; verify ComfyUI fork parent and current code/licence; choose a commercially permitted model/checkpoint; benchmark available hardware; create and QC the first Blender shot.
- **STATUS:** REGISTER UPDATE GREEN after commit/readback; sample production remains NOT STARTED.


### Proof sample rerun started after ComfyUI registration — 2027-01-01

- **IMPLEMENTATION ACTION:** reran only the failed job from existing Blender proof run `53076196544` after confirming the summary-heredoc fix was already committed in workflow blob `d9d7af4ed29d653f263a4674106ec25f74d5c63e`.
- **Rerun attempt:** 2; workflow run ID `53076196544`; job ID `164390623282`; run URL https://github.com/sanskaroot/root-media-cloud/actions/runs/53076196544.
- **Readback at 2027-01-01 04:17 UTC:** run status `in_progress`; setup and checkout passed; FFmpeg/Devanagari-font/librsvg installation was in progress; Blender render, assembly, QC, artifact upload and workflow summary had not yet started.
- Existing attempt-1 artifact `18374744897` (7,525,684 bytes; SHA-256 digest `b92ecb98fd9b54a3b50a00bcabc6c926d59995b905954ad638647b4a324ddd75`) remains historical evidence only; it is not evidence that rerun attempt 2 passed.
- **No success claim:** no new MP4, artifact ID, QC pass or clean overall workflow conclusion is claimed until attempt 2 completes and is read back.
- **ComfyUI boundary unchanged:** fork is registered but no model, custom node, runtime, cloud GPU or generation was started. Blender remains the final renderer.
- **STATUS:** rerun STARTED / IN PROGRESS; final sample QC PENDING.


# OpenTempl Word-Level PNG Asset Pipeline — 2027-01-01

## REGISTER FIRST — approved scope

- Episode: Howrah Bridge + Gutkha (existing locked episode; 11 scenes / 29 shots; 107.448s mastered narration).
- Design tool: user's fork `sanskaroot/opentempl` (public; default branch `main`), upstream `noah-thing/opentempl`.
- Deliverable: one separately named transparent PNG per distinct spoken/script word occurrence where required by the storyboard; preserve repeated words as separate timed instances or reuse one identical master with an occurrence manifest. Do not silently collapse repeated words where emphasis/style differs.
- Canvas target: 1080x1920 vertical. Balanced + Hybrid visual language. Export alpha PNG where useful; also preserve editable OpenTempl/SVG source and a manifest.
- Downstream: Blender remains final scene renderer. PNGs are graphic overlays/assets only; no slideshow substitution and no replacement of Blender.
- Reuse existing approved `suraj_maya2` mastered audio and locked script. No TTS/music regeneration.
- Cost boundary: use the existing fork and local/free workflows; no paid API, new credentials, cloud GPU, or unexpected billing.
- Register-first gate: this plan is recorded before any asset generation or code/runtime integration.

## Implementation sequence

1. Inspect `sanskaroot/opentempl` README, supported import/export formats, local runtime and licensing. Do not assume it has a working MCP or bulk word-export endpoint until verified.
2. Locate and read the canonical Howrah Bridge + Gutkha script/manifest in Root Media Cloud. Extract the exact Hindi/English word sequence and scene/shot/time associations; do not reconstruct from memory.
3. Produce a word inventory CSV/JSON with stable IDs, exact Unicode text, occurrence index, scene/shot, timing, visual treatment, source and reuse key. Preserve punctuation and Devanagari grapheme correctness.
4. Create one design system and 3-shot visual pilot first; check readability, transparent edges, clipping, spelling, consistent type, colour and safe margins.
5. After pilot QC, batch-export every approved word PNG, editable source, contact sheet and manifest. Reuse identical approved masters when exact text + treatment match.
6. Validate file count against inventory, dimensions 1080x1920, alpha, hashes, non-zero size, PNG decode and missing/duplicate IDs. Commit assets/manifests; package final deliverables in GitHub Release, not Actions artifacts.
7. Integrate PNGs into Blender shots only after QC; preserve the existing audio and 11-scene/29-shot plan.

## Status

- IMPLEMENTED: scope and guarded production plan registered.
- INTEGRATED: OpenTempl runtime/MCP/bulk-export integration not yet verified or implemented.
- REUSED: existing episode plan, audio and visual direction designated for reuse.
- TEST EVIDENCE: GitHub repository inventory confirms `sanskaroot/opentempl`, public, default branch `main`; no clone/build/export test has run.
- SECURITY & EXECUTION-BOUNDARY: no model downloads, API keys, paid service, cloud GPU, install, runtime launch, render, Release overwrite or YouTube upload.
- BLOCKERS: canonical full script/word manifest still needs to be located and read; OpenTempl export/runtime capabilities need verification; user-facing PNG generation has not started.
- STATUS: REGISTERED / implementation NOT STARTED.


### OpenTempl Gutkha word-PNG inventory — 2027-01-01
- Registered plan: `register/OPENTEMPL_WORD_LEVEL_PNG_ASSETS_20270101.md`.
- Verified user's fork: `sanskaroot/opentempl`; upstream OpenTempl README advertises transparent PNG/SVG export and MCP. No OpenTempl MCP tool is currently connected in this session; no runtime/export integration is claimed.
- Read canonical script `videos/howrah-bridge-gutkha-3d/voice-script.txt` (blob SHA `a576cfc3927af2f10ad006774e8405d438e60bbb`) and storyboard (11 scene blocks).
- Created exact inventory `videos/howrah-bridge-gutkha-3d/word-png-inventory.json`: 245 source word occurrences across 11 scene lines; stable IDs, exact tokens, scene IDs and target PNG paths. Inventory commit: `4d06a33a0420af5058b4b1f086fa174fdeb9c21b`.
- PNG files have **not** been generated. Word timestamps remain pending; no timing is fabricated. Need reachable OpenTempl fork runtime/MCP before bulk export/QC; word timestamps are separately needed for precise Blender sync.
- **IMPLEMENTED:** plan + canonical word inventory. **INTEGRATED:** no. **REUSED:** locked script/storyboard. **TEST EVIDENCE:** 245 entries / 11 scenes; source and inventory commit SHAs recorded. **SECURITY & EXECUTION-BOUNDARY:** no paid API, credentials, cloud GPU or deployment. **BLOCKERS:** OpenTempl runtime connection and word timestamps. **STATUS:** PARTIAL.


### User correction — repository-only image production boundary — 2027-01-01

- **Explicit user instruction:** do not generate or display any images inside ChatGPT. All image-generation/design/export work must happen inside the user's GitHub repositories and be committed there. This is a hard boundary for this task.
- **Corrected deliverable:** 245 separate, individually named transparent PNG word assets under `assets/opentempl/gutkha/words/`, based on the existing canonical inventory. Do not substitute a composite poster, contact sheet, mockup, placeholder PNG, or text-only SVG and claim it is the requested painted asset.
- **OpenTempl capability evidence:** the fork README describes its Generate feature as using the user's own OpenAI or OpenRouter key; without a key, it only writes a prompt for the user to take elsewhere and bring an image back. The README also documents an MCP endpoint at `https://opentempl.org/api/mcp`, but that is the upstream hosted endpoint, not verified as a deployment of `sanskaroot/opentempl`. No OpenTempl connector/tool is exposed in this ChatGPT session.
- **Execution boundary:** no OpenAI/OpenRouter key is present or authorized, no hosted fork URL/MCP endpoint has been supplied or verified, and GitHub repository tools can commit bytes/code but cannot themselves perform generative painting. Do not add credentials, switch to another image service, call ChatGPT image generation, or claim a PNG was generated.
- **Next required integration:** connect the user's deployed `sanskaroot/opentempl` instance/MCP endpoint to the repository-side production workflow, or explicitly authorize and configure the existing OpenTempl Generate integration with a user-owned key. Once connected, generate a 3-word pilot inside that workflow, inspect exported PNGs, then batch the 245 inventory entries.
- **IMPLEMENTED:** corrected hard boundary and documented verified OpenTempl Generate/key behavior.
- **INTEGRATED:** no image-generation runtime or repo-side export worker connected.
- **REUSED:** existing 245-entry inventory and canonical script; no regenerated audio.
- **TEST EVIDENCE:** readback of `sanskaroot/opentempl/README.md` and `package.json`; README explicitly says Generate uses own OpenAI/OpenRouter key and exports PNG/SVG. No image render/export test executed.
- **SECURITY & EXECUTION-BOUNDARY:** no image generated in chat; no credentials read or added; no paid API, billing, external image provider, or placeholder assets.
- **BLOCKERS:** verified reachable deployment/MCP endpoint for the user's fork or user-authorized OpenTempl AI key and repo-side workflow integration.
- **STATUS:** PARTIAL — inventory GREEN; image production BLOCKED until the user's OpenTempl runtime is connected.


### OpenTempl endpoint recovered from the user's fork — 2027-01-01

- **Correction to prior blocker:** the user was right; the MCP endpoint was already documented inside `sanskaroot/opentempl`. Do not ask the user to provide it again.
- `README.md` documents the Streamable HTTP MCP endpoint as `https://opentempl.org/api/mcp`.
- `api/mcp.ts` independently confirms the same endpoint in its source comment and implements POST-based stateless MCP transport, with OPTIONS preflight and GET behavior documented in code.
- `vercel.json` configures `api/mcp.ts` as a Vercel function with 120-second max duration. This establishes intended deployment configuration, not proof that the live domain currently serves this exact fork revision.
- **Next technical gate:** connect to the documented endpoint and perform MCP initialize + tools/list; verify server identity/capabilities and discover design/create/edit/preview/export tools. Then run a no-cost 3-word pilot using the existing inventory. Do not generate anything in ChatGPT or use another provider.
- A web open attempt could not retrieve the endpoint; live HTTP/MCP handshake remains unverified in this session. No credentials or secrets were requested or read.
- **IMPLEMENTED:** recovered endpoint from repository source/docs; corrected the inaccurate prior statement that the user needed to provide it.
- **INTEGRATED:** MCP client connection not yet established.
- **REUSED:** existing 245-word inventory, OpenTempl fork and repo-defined MCP endpoint.
- **TEST EVIDENCE:** readback of `README.md`, `api/mcp.ts`, and `vercel.json`; endpoint documented/configured. Live initialize/tools/list not yet tested.
- **SECURITY & EXECUTION-BOUNDARY:** no image generated in chat; no key/secret accessed; no paid service or new billing.
- **BLOCKERS:** live endpoint handshake and repo-side design/export orchestration still need execution.
- **STATUS:** PARTIAL — endpoint recovered; integration/runtime verification pending.


### Repository-side OpenTempl MCP bootstrap — 2027-01-01

- **REGISTER FIRST:** proceed with a repository-owned GitHub Actions workflow that performs a read-only MCP initialize + tools/list handshake against the endpoint recovered from the user's fork source: `https://opentempl.org/api/mcp`.
- No new provider, API key, paid service, deployment, external image generation service, or chat image generation. The first run is discovery-only and must not create or modify designs.
- The workflow will print the MCP server's advertised tool names/descriptions, then stop. Only after confirming the exact design and export tool schemas will a separate generation workflow be added for the 3-word pilot and then 245 word assets.
- Manual `workflow_dispatch` is used to avoid an unapproved automatic run or surprise usage. User can trigger the read-only discovery workflow from GitHub Actions.
- **IMPLEMENTED (register):** bootstrap execution plan and strict read-only first-run boundary recorded.
- **INTEGRATED:** workflow/script implementation follows this register update.
- **SECURITY & EXECUTION-BOUNDARY:** no secrets read, no external image provider, no image generation in chat, no design mutation during discovery.
- **BLOCKER:** GitHub Actions workflow must be manually dispatched; live endpoint handshake remains unverified until its run completes.
- **STATUS:** PARTIAL — repository bootstrap authorized within existing user instruction; generation remains gated on tool discovery.


### OpenTempl MCP discovery workflow committed — 2027-01-01

- **IMPLEMENTED:** added `scripts/opentempl-mcp-discovery.mjs` and manual workflow `.github/workflows/opentempl-mcp-discovery.yml` in Root Media Cloud. The script performs MCP initialize + tools/list only and prints server identity and advertised schemas; it does not call design creation, image generation, or export tools.
- **INTEGRATED:** repository-side read-only discovery client and GitHub Actions workflow are committed. Live endpoint handshake has not yet run because this session exposes no GitHub Actions workflow-dispatch action.
- **REUSED:** endpoint recovered from `sanskaroot/opentempl` source: `https://opentempl.org/api/mcp`; existing 245-entry inventory unchanged.
- **TEST EVIDENCE:** GitHub readback verified workflow and script on `main`. Script commit: `f20542eee21c6c19a49fa339657761a14fe2743f`; workflow commit: `4c3a0d32ea44753fc456cc92921ff17b0d59173a`; bootstrap register commits: plan `e3108f0a5aea497d6f1e9cbbb53a64cc0bf31b9a`, master register `a7e30f8981c1bfcc85d206b2bab1d39c5bc9e391`.
- **SECURITY & EXECUTION-BOUNDARY:** workflow is manual-only, `contents: read`, no secrets, no API key, no paid service, no external provider, no design mutation, no image generated in ChatGPT.
- **NEXT ACTION:** manually run the read-only workflow from GitHub Actions; inspect the returned tool schemas; then implement the exact OpenTempl design/PNG export calls for a 3-word pilot. Do not claim PNG generation until actual PNG files are present and QC passes.
- **BLOCKERS:** first workflow run must complete to verify live MCP endpoint and reveal actual tool schema. This ChatGPT GitHub connector does not expose workflow dispatch.
- **STATUS:** PARTIAL — repository integration committed; actual image production awaits MCP discovery run.


### OpenTempl live MCP discovery passed — 2027-01-01

- LIVE TEST: GitHub Actions run 53106815186 completed success; https://github.com/sanskaroot/root-media-cloud/actions/runs/53106815186. Job 164451735489 passed.
- MCP initialize and tools/list succeeded at https://opentempl.org/api/mcp. Server identity: opentempl 1.0.0; protocol 2025-03-26.
- 14 tools discovered: design_guide, list_styles, list_formats, list_library, search_templates, get_template, create_design, edit_design, undo_edits, get_design, preview_design, search_photos, search_icons, search_fonts.
- Capability boundary: no explicit image-generation tool and no explicit PNG/SVG export tool appears in the advertised list. Do not assume create_design makes painterly imagery or preview is an exportable transparent PNG. Handshake proves endpoint reachability, not that the live domain serves this exact fork revision.
- REGISTER-FIRST next step: inspect design_guide, list_formats and OpenTempl source for the actual export route/API and alpha-background support. Then run a zero-cost three-word pilot only if quality and export requirements can be met. If painterly generation requires an OpenAI/OpenRouter key or another provider, stop for explicit approval; do not switch providers or incur cost.
- IMPLEMENTED: live MCP handshake and tool-schema discovery verified.
- INTEGRATED: read-only discovery workflow operational; design/export pipeline not yet integrated.
- REUSED: existing 245-entry inventory, canonical script, storyboard and endpoint.
- TEST EVIDENCE: run 53106815186, job 164451735489, success; logs confirm server identity and 14 tools.
- SECURITY & EXECUTION-BOUNDARY: no design mutation, image generation, API key/secret, paid provider or user asset change.
- BLOCKERS: verify export route and transparent PNG support; verify painterly capability without new key/provider. No PNGs generated.
- STATUS: PARTIAL — discovery GREEN; production gated on verified capability.


### ComfyUI fork word-PNG production pipeline — 2027-01-01

- REGISTER FIRST: User confirmed ComfyUI fork, not OpenTempl. Primary repository sanskaroot/ComfyUI, public, default branch master. Existing Root Media Cloud inventory has 245 exact word occurrences.
- SCOPE: inspect fork's code, workflow examples, custom nodes, models and runtime requirements; then build a repository-owned API-format workflow and batch asset pipeline for 1080×1920 transparent PNGs. Separate stable ID/path per occurrence. Cinematic/painterly imagery required; no composite poster or text-only substitute.
- NO COST / SAFETY: no paid provider, cloud GPU, new credential, billing, secrets in Git, guessed runtime URL, or image generation in ChatGPT. Fork source alone does not prove an active inference server or installed model.
- GATES: inspect fork → implement runner/workflow → run 3-word pilot only if an already-authorized ComfyUI runtime is reachable → verify real PNGs (1080×1920, alpha, ID/path, inventory match, quality) → batch 245 only after pass.
- IMPLEMENTED: ComfyUI selected as primary image engine; OpenTempl demoted to optional layout/export tool.
- INTEGRATED: pending source inspection and pipeline implementation.
- REUSED: canonical script, 11-scene storyboard and 245-entry inventory.
- TEST EVIDENCE: repository search verified sanskaroot/ComfyUI, public, default branch master; tree SHA 507b58302b1a4c466d64be50aca5173c88c30da6. ComfyUI standard API supports workflow POST /prompt and image retrieval via /history and /view; protocol docs do not prove fork runtime online.
- SECURITY & EXECUTION-BOUNDARY: read-only source inspection so far; no GPU job, secrets, paid usage or destructive change.
- BLOCKERS: verify required checkpoint/custom nodes and determine whether an authorized running ComfyUI endpoint is configured. No PNGs generated.
- STATUS: PARTIAL — fork confirmed; production awaits runtime/model verification.


### ComfyUI pipeline implementation — 2027-01-01

- IMPLEMENTED: added scripts/comfyui-word-png-batch.py, a repository-side ComfyUI API client that submits one prompt per manifest word, polls execution history, downloads each SaveImage result, and fails closed on wrong format/dimensions or missing alpha. Added videos/howrah-bridge-gutkha-3d/COMFYUI_WORD_PNG_PIPELINE.md with exact pilot instructions. Commits: runner 0bd747c1d403dfe819b2e16455437b1b29e1c890; guide cb90b6c61b9da3f1899f7e054d02209f1777f9a3.
- INTEGRATED: canonical 245-entry inventory now points to ComfyUI and individual paths assets/comfyui/gutkha/words/GUTKHA-W001.png through GUTKHA-W245.png. Inventory commit b14124dc257308c0bbd832ef6a4355af724a104b.
- REUSED: exact voice-script tokens, 11 scene IDs, existing occurrence-specific IDs; no audio/TTS regenerated.
- TEST EVIDENCE: ComfyUI fork source tree read (tree SHA 507b58302b1a4c466d64be50aca5173c88c30da6); standard API endpoints used by runner are /system_stats, /prompt, /history/{prompt_id}, /view. Repository tree shows no model checkpoint assets; only two paths under custom_nodes (folder scaffolding), so model/custom-node installation is not established. Static repository readback confirms runner/docs/inventory commits.
- SECURITY & EXECUTION-BOUNDARY: runner only connects to explicit --base-url (default localhost) and uses no external provider, API key, cloud GPU or GitHub secret. No model downloads, no workflow queued, no image generated in ChatGPT. API workflow JSON remains user-local and is not committed. The runner requires explicit --require-alpha or --allow-opaque; opaque pilot is not accepted as final.
- BLOCKERS: no reachable active ComfyUI runtime endpoint or exported API workflow/model/node IDs are available in this session. Therefore no PNG has yet been generated. The next actual execution is a 3-word local pilot on the machine running the user's ComfyUI fork; review it before batch 245.
- STATUS: PARTIAL — repository pipeline and manifest integrated; image generation blocked only by missing live runtime/workflow selection.


- FINAL QC hardening: runner commit 2ac35fec0da0ebb1b34f225d076f6d3d546d3257 additionally rejects fully opaque alpha channels; alpha must contain actual transparent pixels.
- Runtime check: paired Windows device DESKTOP-S7H63PU is currently OFFLINE (last seen 2026-12-30 15:53 UTC+1). No ComfyUI process/server could be checked or run. GitHub tree contains no generated files under assets/comfyui/gutkha/words/.
- Current truth: repository-side runner and 245-entry output mapping are committed; generated PNG count remains 0. Need the user's ComfyUI machine online with the chosen model and API workflow for the three-word pilot.


## Howrah Bridge + Gutkha word PNGs — 720p CPU-first update — 2027-01-01

- User changed the asset canvas from 1080×1920 to **720×1280 portrait (9:16)**; transparent PNG remains required, with 245 separate word-occurrence files.
- Execution is constrained to available GitHub-hosted CPU for the first 3-word feasibility pilot. No RunPod, Comfy API, paid GPU, cloud billing, new credentials, or user laptop/remote desktop.
- Register-first plan update committed before implementation: `37465edda7e4470e2a33f53278c0414360f570a3`.
- Acceptance: actual 3 PNGs must decode, be exactly 720×1280, contain real transparent pixels, and pass visual quality review. Only then may the 245-word batch be considered.
- CPU feasibility is not assumed: ComfyUI diffusion inference may be too slow or exceed GitHub runner limits. If it fails, report actual evidence; do not fabricate PNGs or replace the premium-image requirement with placeholders.
- **STATUS:** REGISTERED; 720p implementation and CPU feasibility run pending.


### 720p CPU-first word PNG implementation — 2027-01-01

- **IMPLEMENTED:** inventory, ComfyUI runner and guide changed from 1080×1920 to **720×1280 portrait**, preserving 245 individual word-occurrence IDs.
- **INTEGRATED:** runner defaults to 720×1280 and checks actual PNG dimensions; transparency remains mandatory for final output.
- **REUSED:** existing ComfyUI API client and scene-specific prompts; no model/provider added.
- **TEST EVIDENCE:** GitHub readback confirms runner width/height defaults and dynamic dimension validation; inventory confirms 245 entries and 720×1280 canvas. Commits: inventory `59e14fb26a2f457b7c26b04ae927ae5a8f5f87cd`; runner `8fe015d973794d81ff1617ed49909e3189b117b4`; guide `ba75bb142c108bdce34e57c17156ae522c66dbe1`.
- **SECURITY & EXECUTION-BOUNDARY:** no paid GPU, RunPod, external credential, model download, laptop execution, or secret committed.
- **BLOCKERS:** no live ComfyUI API runtime, checkpoint weights, or API workflow JSON available; GitHub connector has no Actions workflow-dispatch operation. No actual generation has run.
- **OUTPUT TRUTH:** 0/245 PNGs generated. A three-word CPU pilot is still pending; do not mark GREEN until files exist and pass PNG/dimension/alpha/visual QC.
- **STATUS:** PARTIAL.


## GitHub-hosted ComfyUI execution gate — 2027-01-01

- User directed immediate GitHub-side execution; no laptop/remote device and no ChatGPT image generation.
- Register-first scope: build a manual-only CPU feasibility workflow for ComfyUI, first 3 word occurrences; verify a real public model, licence/access, API workflow and true-alpha path before inference. Do not start the 245 batch until pilot visual QC passes.
- Acceptance: 3 real 720×1280 PNGs, valid decode, non-opaque alpha, correct inventory IDs, scene relevance and premium visual QC. No placeholders or false GREEN.
- No paid service, GPU rental, new credentials, secrets, automatic batch, or release publication before QC.
- Current actual output remains 0/245; workflow implementation and run evidence pending.
- **STATUS:** REGISTERED.


### ComfyUI GitHub CPU runtime workflow — implementation readback — 2027-01-01

- **IMPLEMENTED:** added `.github/workflows/comfyui-cpu-runtime-smoke.yml` (commit `de5f13ff8ba870a0eafe3dd26339c042e4105f41`; blob `7ec163d7c52e83ce7c7b86c171dcb97c251cf851`). It clones `sanskaroot/ComfyUI` master, installs CPU-only PyTorch + ComfyUI requirements, starts `main.py --cpu`, and probes `/system_stats`.
- **INTEGRATED:** workflow is configured for manual dispatch and a narrow push trigger on changes to this workflow file. No secrets or provider credentials.
- **TEST EVIDENCE:** file committed and read back. GitHub Actions workflow API lookup result: "{\"id\":476508173,\"node_id\":\"W_kwDOWJX-Rs4cZvAN\",\"name\":\"ComfyUI CPU Runtime Smoke Test\",\"path\":\".github/workflows/comfyui-cpu-runtime-smoke.yml\",\"state\":\"active\",\"created_at\":\"2027-01-01T14:05:49.000+05:30\",\"updated_at\":\"2027-01-01T14:05:49.000+05:30\",\"url\":\"https://api.github.com/repos/sanskaroot/root-media-cloud/actions/workflows/476508173\",\"html_url\":\"https://github.com/sanskaroot/root-media-cloud/blob/main/.github/workflows/comfyui-cpu-runtime-smoke.yml\",\"badge_url\":\"https://github.com/sanskaroot/root-media-cloud/workflows/ComfyUI%20CPU%20Runtime%20Smoke%20Test/badge.svg\"}". No run was returned for the commit at readback time; runtime boot is therefore NOT YET VERIFIED.
- **SECURITY & EXECUTION-BOUNDARY:** CPU-only GitHub-hosted runner; no GPU, paid provider, secret, laptop, or external generation API. 25-minute timeout. This is deliberately a runtime smoke test only; it does not download a checkpoint, run inference, create PNGs, or claim image quality/alpha.
- **BLOCKERS:** actual image inference still needs a public/licensed checkpoint and an alpha-capable ComfyUI API workflow. No verified model/workflow has been added. Generated PNG count remains 0/245. Workflow execution evidence is pending.
- **STATUS:** PARTIAL — GitHub CPU ComfyUI boot workflow committed; image generation not yet achieved.


## Immediate ComfyUI GitHub execution attempt — 2027-01-01

- Register-first: trigger existing ComfyUI CPU runtime smoke workflow through its path-scoped push trigger and inspect actual Actions run/logs.
- Smoke test checks ComfyUI boot only; it does not generate PNGs. Verified PNG count remains 0/245 until real transparent 720×1280 outputs pass QC.
- No paid service, external provider, secret, or chat image generation.
- Plan update commit: 4b0b9a046f99f5904612ad61015437d1deedd39c.
- Status: PARTIAL; runtime evidence pending.


## ComfyUI execution trigger result — 2027-01-01

- Workflow trigger commit: `85708c2ea83f9014c6b8dc8bc68fa66fdabc11f1`; workflow blob: `867c9343f373149f125d9f3e8a891d4e86b685b3`.
- Exact-commit push-run lookup returned no workflow runs. The connected GitHub toolset has no workflow-dispatch action; the direct Actions runs endpoint was rejected. No runtime or image-generation success is claimed.
- Actual PNG output remains 0/245. No placeholders or opaque files were added.
- No paid service, credentials, GPU provider, laptop or chat image generation.
- Detailed project record commit: 6cef5a59e5a3fc986a8d4efb25f2b5b3dbac3279.
- Status: PARTIAL — execution blocked by unavailable Actions dispatch/run access.


### ComfyUI CPU runtime smoke — verified execution — 2027-01-01

- IMPLEMENTED: user manually ran the existing ComfyUI CPU Runtime Smoke Test. GitHub Actions run #4 / run ID 53114885797 completed with success; job boot-comfyui (164476812489) succeeded.
- INTEGRATED: ComfyUI fork commit 507b58302b1a4c466d64be50aca5173c88c30da6 booted on GitHub-hosted Ubuntu 26.04. Logs prove /system_stats responded with ComfyUI 0.50.0, Python 3.11.18, PyTorch 2.16.0+cpu and CPU device (~16 GB RAM).
- REUSED: existing workflow, ComfyUI fork and 245-entry inventory. No new model/provider/credential.
- TEST EVIDENCE: COMFYUI_API_BOOT_PASS in job logs. Workflow run URL: https://github.com/sanskaroot/root-media-cloud/actions/runs/53114885797. Artifact list is empty.
- SECURITY & EXECUTION-BOUNDARY: CPU-only; no paid GPU, external generation provider, new credentials, laptop or ChatGPT image generation.
- BLOCKERS: this smoke workflow does not load a checkpoint, execute diffusion inference, or test alpha/720×1280/visual quality. No API inference workflow or checkpoint is installed in the fork. Actual PNG count remains 0/245.
- STATUS: PARTIAL — ComfyUI runtime boot is now proven; actual PNG generation is not complete.


### Existing visual-tool forks capability audit — 2027-01-01

- **REGISTER FIRST:** audited the user's existing forks before requesting a model name: `sanskaroot/ComfyUI`, `sanskaroot/HyCanvas`, `sanskaroot/Graphite`, and `sanskaroot/opentempl`. Detailed record: [register/EXISTING_IMAGE_TOOL_FORKS_AUDIT_20270101.md](register/EXISTING_IMAGE_TOOL_FORKS_AUDIT_20270101.md).
- **IMPLEMENTED:** repository/source audit only; no model downloads, image-generation jobs, provider setup, or new credentials.
- **INTEGRATED:** ComfyUI remains the correct native diffusion engine; Graphite/OpenTempl are downstream vector/design/export tools, not substitutes for diffusion inference.
- **REUSED:** HyCanvas has image-generation and MCP support, but its provider architecture is bring-your-own-key and can incur metered usage; not selected without explicit approval. OpenTempl live MCP tool discovery exposed no explicit image-generation tool. Graphite is vector/procedural graphics, not a text-to-image model runtime.
- **TEST EVIDENCE:** inspected recursive GitHub trees and source files on all four fork default branches. ComfyUI tree includes model loader code and example blueprints referencing checkpoint filenames, but no checkpoint weight assets. HyCanvas source confirms separate image provider config and API-key-backed image provider routes. Graphite README identifies a vector/procedural graphics editor. OpenTempl MCP source exposes design/template tools; prior live tools/list found 14 tools and no explicit image-generation or PNG-export tool.
- **SECURITY & EXECUTION-BOUNDARY:** no chat image generation, paid provider, secret, credential, laptop, or destructive operation. No unapproved billing.
- **BLOCKERS:** ComfyUI still needs an actual checkpoint file and an API-format workflow configured for 720×1280 output with genuine transparency. 245 PNG count remains 0/245.
- **STATUS:** PARTIAL — alternatives audited; ComfyUI is the viable existing local engine, generation awaits model/workflow assets.


### Alternative no-key open-model pilot — 2027-01-01

- **REGISTER FIRST:** User authorized proceeding by whichever existing route can actually produce the 245 separate assets. Preserve the no-chat-image-generation boundary; all image files must be created in the repository workflow.
- **SELECTED PILOT ROUTE:** test a public Hugging Face Diffusers checkpoint (Lykon/dreamshaper-8; model card declares CreativeML OpenRAIL-M) directly in a GitHub-hosted CPU runner, rather than waiting on a missing ComfyUI API workflow. Model source: https://huggingface.co/Lykon/dreamshaper-8. The model card currently describes a Diffusers text-to-image model; its full model download is large, so CPU memory/time feasibility is unproven.
- **PILOT GATE:** generate exactly 3 inventory-linked sample artworks at 720×1280; remove background to genuine alpha; composite exact source word typography; validate PNG decode, dimensions, alpha, non-empty content and inspect visual relevance/quality. Do not expand to 245 until all checks pass.
- **COST / SECURITY:** public model download only; no API key, paid inference provider, GPU rental, new secret, laptop or remote desktop. GitHub Actions runner minutes and model download are still resource consumption; stop on memory/time failure rather than retrying expensive jobs.
- **OUTPUT TRUTH:** current assets remain 0/245 until the pilot workflow produces and validates real files. This is an execution attempt, not a completion claim.
- **STATUS:** REGISTERED — implementation and execution evidence pending.


### Open-model CPU pilot — implementation and dispatch boundary — 2027-01-01

- IMPLEMENTED: repository-side Diffusers pilot script uses public Lykon/dreamshaper-8, rembg background removal, exact word overlay and strict 720×1280 RGBA alpha QC. Commit `cbc1cfac3a26d7f60b7387f894aeef8fc93174ff`.
- INTEGRATED: manual-only 3-word CPU pilot workflow, workflow ID `476539644`; Python 3.11 pinned. Workflow URL: https://github.com/sanskaroot/root-media-cloud/actions/workflows/476539644. Workflow commit `0202b5490e2a3cdadedd837533df78a56f990a0d`.
- REUSED: 245-entry source inventory; only first three entries are selected for this pilot. Public model card declares CreativeML OpenRAIL-M and Diffusers: https://huggingface.co/Lykon/dreamshaper-8.
- TEST EVIDENCE: script/workflow readback successful; workflow state active. Push commit produced no run. Connected GitHub tool has no workflow-dispatch write action; actual model download/inference has not started.
- SECURITY & EXECUTION-BOUNDARY: CPU-only GitHub runner; no key, paid inference API, GPU rental, new secret, laptop or ChatGPT image generation. 6-hour job cap. Only three files may be generated/committed after QC.
- BLOCKERS: one manual Run workflow action is required. CPU speed/memory and visual quality remain unproven.
- OUTPUT: **0/245 actual PNGs**; no artifact/run exists yet.
- STATUS: PARTIAL — real generation pipeline implemented; pilot execution not yet started.


## ChatGPT Focus Register — mandatory video-production operating contract (2027-01-01)

- **Canonical instructions:** `register/CHATGPT_FOCUS_REGISTER.md`.
- **Mandatory before every video task:** read the complete ChatGPT Focus Register, `REGISTER.md`, `register/WAN22_MODAL_PRODUCTION_REGISTER.md`, and the target episode's script, storyboard, and production register before planning, coding, rendering, or dispatching.
- **Execution discipline:** stay on task; follow REGISTER FIRST → IMPLEMENT → VERIFY → COMMIT → REPORT; reuse verified assets and proven workflows; no unnecessary TTS/media regeneration; no unverified success claims; no image generation inside ChatGPT; no new paid services/credentials/destructive actions without approval.
- **Default vertical Shorts/Reels path:** 25–40 meaningful hero visuals (not every spoken token), Wan 2.2 + cached Modal H100 `wan22-models` + dual LightX2V LoRA, `352x640`, 33 frames @ 16fps, 4 steps, resume-safe, `modal run --detach`; reuse canonical voice + manifest with SHA-256 verification; scene-sync and master to 1080x1920 @ 30fps H.264/AAC; publish final MP4 directly to GitHub Releases.
- **Scope guard:** episode-specific register controls format and exceptions. Sanskaroot Kids landscape 1280x720 @ 30fps is not to be overwritten by the vertical Shorts preset. Do not confuse hero visuals with word-token counts.
- **Research validation:** Modal official CLI docs confirm `--detach`; Hugging Face Diffusers Wan docs confirm the 4k+1 frame rule and Wan 2.2 dual-denoiser LoRA considerations. Full line-by-line requirements, repository evidence, links, checklist, and report template are in the canonical Focus Register.
- **Status:** Focus Register created and committed. Mandatory read-before-work policy is active for future video tasks.

## SDXS OpenVINO CPU — preferred PNG benchmark + GIF motion pilot (2027-01-01)

- **Benchmark decision (user-approved):** SDXS OpenVINO CPU is the preferred image-generation benchmark for Root Media Cloud prompt/image iteration. The user visually assessed its output as better than the three earlier experimental lanes (FastSD, SDXL Turbo, and sd.cpp + FLUX.2 Klein). This is recorded as user visual preference, not an independently measured quality score.
- **Measured SDXS evidence:** one model initialization generated and saved 10 PNGs at 512x512 in 34.263 seconds total; average 3.426 seconds/image; model load 4.85 seconds; model download approximately 22 seconds. Model: `rupeshs/sdxs-512-0.9-openvino`; OpenVINO CPU; one inference step; guidance scale 1.0.
- **Comparison:** FastSD generation+encode 203.51 seconds; SDXL Turbo generation+encode 63.11 seconds. sd.cpp + FLUX.2 Klein has no verified successful generation timing in the evidence available, so do not invent a numeric comparison. Keep all three earlier lanes intact as comparison/fallback; do not overwrite or delete them.
- **Primary pilot branch:** `feat/sdxs-10-prompt-cpu-pilot-20270101`; focused register: `register/SDXS_10_PROMPT_CPU_PILOT_20270101.md`.
- **Current corrected 10-PNG run:** `53166041698` — https://github.com/sanskaroot/root-media-cloud/actions/runs/53166041698. At the time of this register update, the job was still in the generation step. Preserve the run; do not cancel. Do not claim corrected Release success until its final conclusion and Release assets are verified.
- **GIF feasibility:** a GIF is a sequence of frames. SDXS can create the source keyframe, and FFmpeg can turn it into a 3-second, 24-fps subtle push-in camera-motion GIF. This creates video-like camera motion, not genuine object/character animation. Coherent subject motion requires temporally consistent generated frames or a video model.
- **GIF pilot branch:** `feat/sdxs-gif-motion-pilot-20270101`; workflow `.github/workflows/sdxs-gif-motion-pilot.yml`; generator `tools/sdxs-gif/generate_keyframe.py`. Intended output: source PNG + 3-second camera-motion GIF + timing evidence, uploaded to Actions artifact and preview Release. Run and inspect actual output before claiming success.
- **GIF pilot Actions page:** https://github.com/sanskaroot/root-media-cloud/actions/workflows/sdxs-gif-motion-pilot.yml
- **Quality iteration:** improve prompt specificity, composition, lighting, camera framing, and negative constraints; the user's visual judgement remains the final quality gate. Do not claim prompt refinement changes model capability.
- **Commercial-use boundary:** verify the exact SDXS model card and license before commercial distribution; do not assume commercial clearance.
- **Status:** SDXS preferred benchmark registered; 10-PNG corrected run pending at the time of update; GIF workflow implemented on its own branch, execution/output verification pending.

### SDXS benchmark execution verified — run #3 (2027-01-01)
- Actions run `53166041698` completed successfully on commit `860ed93ca469822cbe94eee8c92eb645b6b2f2a1`: https://github.com/sanskaroot/root-media-cloud/actions/runs/53166041698
- Preview Release published successfully with all 10 PNG assets: https://github.com/sanskaroot/root-media-cloud/releases/tag/sdxs-10prompt-preview-3
- Artifact: https://github.com/sanskaroot/root-media-cloud/actions/runs/53166041698/artifacts/18412890731 ; QC evidence artifact: https://github.com/sanskaroot/root-media-cloud/actions/runs/53166041698/artifacts/18412547538
- Verified QC: exactly 10 valid 512x512 PNGs; SHA-256 recorded for each; Release and both artifacts uploaded successfully.
- Corrected run metrics from job logs: model load 4.32 seconds; batch generation+save 21.19 seconds; individual image times 1.963–2.969 seconds. This run supersedes the earlier pilot run's 34.263-second batch timing as the current observed SDXS benchmark.
- SDXS benchmark status: GREEN for 10-image PNG generation and Release delivery. Continue using this as the preferred prompt-iteration benchmark.
- GIF experiment is separate and not yet verified. First GIF workflow run `53166523129` was launched from the initial workflow revision; FFmpeg filter graph was corrected in commit `54aabd5790a5f0a675b0014f059ce4362583e7c2`. Do not claim GIF output until a run using the corrected revision completes and its GIF asset is verified.


### SDXS GIF pilot — root cause fixed; next-stage animation requirements registered (2027-01-01)
- **Run #4 GREEN:** `53167925011` completed successfully on commit `ed39751306736fedcb7a1d57f0b1d30a21715b0f`: https://github.com/sanskaroot/root-media-cloud/actions/runs/53167925011
- **Timing evidence:** full workflow 2m39s; SDXS model load 3.972s; keyframe generation+save 2.971s; output 512x512, 72 frames, 24fps, 3.000s. FFmpeg finite-input correction verified; artifact https://github.com/sanskaroot/root-media-cloud/actions/runs/53167925011/artifacts/18413123136 ; preview Release https://github.com/sanskaroot/root-media-cloud/releases/tag/sdxs-camera-motion-gif-4
- **Root cause/fix:** prior FFmpeg command used an infinite `-loop 1` PNG input, preventing `palettegen` from reliably seeing EOF. Removed infinite loop; finite PNG input + `zoompan` 72-frame output + ffprobe assertion now passes.
- **Quality distinction:** current GIF is camera push-in only; it is not genuine subject/environment animation and does not satisfy the user's requested video-like animation.
- **Next requirement (registered, not yet implemented):** produce 10 separate 1–2 second animated GIFs from the 10 SDXS PNGs, one animation per image. Use an image-to-video/generative motion model to create temporally coherent frames; use FFmpeg only for encoding/palette optimization. Do not make a single slideshow or substitute zoom/pan. Before implementation, verify model license and free CPU feasibility. No paid APIs/credentials/billing; if no viable model fits the free GitHub CPU boundary, report BLOCKED rather than fake animation.
- **Timing requirement:** record per-image model generation, FFmpeg encoding, and full workflow duration; preserve PNG inputs and publish artifact/Release only after frame/duration validation.
- **Known errors to avoid:** infinite FFmpeg input; filter graph that cannot reach EOF; confusing camera motion with object motion; misreading “10 GIFs” as one 10-image slideshow; declaring success without release/artifact evidence; omitting timings/register updates.
- **Focused register:** `register/SDXS_GIF_MOTION_PILOT_20270101.md` on branch `feat/sdxs-gif-motion-pilot-20270101`.

### True image-to-video GIF feasibility gate (2027-01-01)
- Real subject/environment animation requires an image-to-video model to synthesize temporally coherent frames. FFmpeg only encodes those frames to GIF; camera zoom/pan is not accepted as a substitute.
- Candidate model for a free-GPU pilot: LTX-Video 2B distilled. Official project lists the 2B distilled checkpoint as the lower-VRAM/faster variant; Hugging Face Diffusers LTX guide indicates approximately 10 GB VRAM: https://github.com/Lightricks/LTX-Video ; https://github.com/huggingface/diffusers/blob/main/docs/source/en/api/pipelines/ltx_video.md
- Execution gate: only test in a user-launched no-cost Colab GPU session if adequate GPU memory is actually allocated. No paid Runway/Fal/Replicate/Modal/Azure, no credentials, no surprise billing. If no suitable free GPU is available, stop BLOCKED rather than generating camera-only GIFs.
- Target: 10 separate short I2V clips (one per SDXS PNG), each encoded as its own optimized looping GIF. Preserve MP4 intermediates and source PNGs; publish GIFs + manifest + per-image generation/encoding timings.
- The 2m39s timing from camera-motion run #4 applies only to that zoompan experiment, not true I2V generation.
- Focused register: `register/SDXS_GIF_MOTION_PILOT_20270101.md` on `feat/sdxs-gif-motion-pilot-20270101`.


### Gemini then NVIDIA API image-generation pilot — registered first (2027-01-01)

**User authorization and exact order**
- User confirmed the existing GitHub Actions repository secret names: `GEMINI_API_KEY` and `NVIDIA_API_KEY`. Secret values are not readable through the GitHub file connector and must never be requested in chat or printed in logs.
- Test order is strict: (1) Gemini image generation first; (2) NVIDIA image generation only after Gemini test completes successfully. Use the same authored prompt for fair visual comparison.
- Repository: `sanskaroot/root-media-cloud`; feature branch: `feat/gemini-nvidia-image-api-test-20270101`; base: `main`.
- Target is one PNG from each provider, separate output files and provider-specific timing/status. Do not change or delete existing SDXS outputs or workflows.

**Provider API preflight**
- Gemini image generation: official Gemini API supports image output through `generateContent` with image-capable models. Candidate model: `gemini-2.5-flash-image` (deprecated March 15, 2027 according to current docs); prefer a currently supported image model only after checking API compatibility. Official docs: https://docs.cloud.google.com/gemini/platform/models/capabilities/image-generation
- NVIDIA: official Visual Generative AI docs list image-generation endpoints including FLUX.2-klein-4b and OpenAI-compatible image generation. Public hosted endpoint/model API differs from self-hosted NIM container API; implement only against the documented hosted endpoint for the user's NVIDIA API key. References: https://build.nvidia.com/black-forest-labs/flux_2-klein-4b/apireference and https://docs.nvidia.com/nim/visual-genai/latest/api/openai-image-generation.html
- API availability, key scope, model access, quotas, and billing are not assumed. Fail closed on non-success HTTP response; never retry blindly on billing/quota/auth errors.

**Workflow requirements**
- Manual-only GitHub Actions workflow, on feature branch; no push/PR/schedule trigger and no automatic dispatch.
- Secret names only: `GEMINI_API_KEY`, `NVIDIA_API_KEY`. Do not echo secrets, include them in command-line arguments, artifacts, manifests, or exception text. Mask values and send via Authorization/header or query only as required by official provider contract.
- One fixed, harmless sample prompt, one image per provider, sequential order Gemini then NVIDIA. NVIDIA step must have an explicit `needs: gemini` dependency or equivalent sequential job gating.
- Save outputs under a dedicated run folder; upload separate provider PNGs and sanitized timing/status manifest as Actions artifact. Do not publish a Release until both providers have succeeded and user has reviewed outputs.
- Record HTTP status, model ID, image dimensions, generation duration, total workflow duration; do not record request headers, keys, or full provider error bodies if they might contain sensitive data.
- No paid plan changes, new credentials, or billing activation. Existing provider quotas/pricing must be respected; one request per provider only. If provider pricing/free entitlement cannot be established, report that limitation before invoking.
- No direct API call is available from this chat runtime because GitHub Secrets are not exposed to the assistant. The GitHub Actions runner must execute the test. The connected GitHub toolset has no workflow-dispatch action; after implementation and static validation, user may need to click the manual Run workflow button. Do not claim an API test ran until run logs and PNG artifacts prove it.

**Known mistakes to avoid**
- Assuming a secret exists merely because the user says it was saved; do not attempt to read secret values.
- Mixing Gemini and NVIDIA tests in parallel; user explicitly requested Gemini first.
- Guessing obsolete model IDs, hosted endpoint paths, or response schemas; use current official API docs.
- Assuming NVIDIA self-hosted NIM container endpoints are the same as hosted NVIDIA API Catalog endpoints.
- Logging tokens or raw provider responses.
- Claiming success without PNG files, provider timings, and run evidence.

**Status at registration:** REGISTERED. No provider API has been called; no image generated; no secret value accessed. Next: implement isolated manual workflow on this branch, validate source, then provide run link. Workflow dispatch may require user click because connected GitHub actions are read/write files but do not expose workflow dispatch.


**Implementation update — 2027-01-01**
- Register-first commit: `3258f22d7820e9ba667f0f048fb8495684635e51`.
- Implemented on the feature branch:
  - `.github/workflows/gemini-nvidia-image-test.yml` — manual-only workflow; one Gemini image request first; NVIDIA step executes only if Gemini succeeds; explicit per-run `approve_provider_usage=yes` gate to avoid surprise quota consumption/charges; 7-day artifact retention.
  - `tools/provider-image-test/generate.py` — same fixed prompt for both providers; Gemini model `gemini-3.1-flash-image` via Gemini Developer API `generateContent`; NVIDIA `black-forest-labs/flux.2-klein-4b` hosted API; saves image files and sanitized manifest with model, HTTP status, dimensions, bytes, and generation seconds.
- Provider API schemas were checked against official docs: Gemini image generation model list and GenerateContent image output; NVIDIA FLUX.2-klein-4b hosted endpoint, bearer authentication, 1024x1024 dimensions, 4 steps, and base64 JPEG artifact response.
- Security: each key is injected only into its own step environment; no secret values in repository; provider response bodies are not printed or persisted on HTTP failure; no key values were read by ChatGPT.
- Readback verification: Python file blob SHA `f899fe2adcc90513ccee23156637a4396f6cee61`; workflow blob SHA `0528229f04897d92a93f517c45be6fc473ae7a56`. Manual-only trigger and Gemini-before-NVIDIA ordering confirmed by source readback.
- **Execution not yet performed:** connected GitHub tools expose file/PR operations but no workflow-dispatch operation. Workflow must be available on default branch before GitHub's manual Run workflow control can be used. No provider request has been sent, no image generated, and no usage/charge incurred.
- **Next gate:** create PR, merge the reviewed workflow into `main`, then open Actions and manually run with `approve_provider_usage=yes`. The affirmative input is an explicit acknowledgement that provider quota may be consumed or charges may apply; if user does not approve, leave it at `no`.
- **Status:** IMPLEMENTED on feature branch; static readback checks GREEN; live provider test BLOCKED pending default-branch availability and manual dispatch capability.


**Merge and main-branch verification — 2027-01-01**
- PR #181 merged successfully: https://github.com/sanskaroot/root-media-cloud/pull/181
- Squash merge commit: `ca34032bb1ec2a6af3ebac2a30b4a9a1d4963c06`.
- GitHub recognizes workflow ID `476926265`, state `active`: https://github.com/sanskaroot/root-media-cloud/actions/workflows/gemini-nvidia-image-test.yml
- Main-branch workflow blob SHA: `0528229f04897d92a93f517c45be6fc473ae7a56`.
- **Live test still not dispatched:** available GitHub connector has no workflow-dispatch action. The user must open the workflow URL, click **Run workflow**, and select `approve_provider_usage=yes` only if willing to consume provider quota / potentially incur provider charges. Selecting `no` intentionally skips both API calls.
- No Gemini or NVIDIA request has yet been sent; no image, timing, or provider result exists yet. No charges incurred by this work.
- **Current status:** implementation integrated and GitHub workflow recognized; live provider test pending manual dispatch.


**Provider test failure analysis and corrective plan — 2027-01-01**
- Observed run #2: https://github.com/sanskaroot/root-media-cloud/actions/runs/53171949695; job ID `164655901847`.
- Evidence from runner log: Gemini request returned HTTP 429 (`GEMINI_REASON=PROVIDER_HTTP_ERROR`). NVIDIA step was skipped because the workflow's normal fail-fast sequence prevented an independent NVIDIA diagnostic. Artifact contained only the 432-byte failure manifest; no image was generated.
- Root cause currently established only as Gemini-side HTTP 429. The old client discarded Google's structured error payload, so quota/rate-limit/model-access detail is unknown. Do not guess that billing is disabled or quota is exhausted.
- Corrective implementation: capture only a strict allowlist of sanitized Gemini error fields (HTTP status, provider status, bounded message, quota reason/metric and retry delay where present); never persist raw response bodies, project identifiers, headers, or keys. Run NVIDIA sequentially after Gemini even when Gemini fails, then fail the overall job if either provider failed. Preserve explicit per-run provider-usage approval and one request per provider.
- No retry loop, no billing change, no new credentials, no automatic dispatch. Live retest requires the user to start a new manual run with `approve_provider_usage=yes` because provider requests may consume quota or incur charges.
- **Status:** diagnosis PARTIAL; correction registered before implementation. No provider request made during this analysis.


**Provider 429 correction implemented — 2027-01-01**
- Feature branch: fix/provider-429-diagnostics-nvidia-independent-20270101.
- Python generator now stores only allowlisted Gemini diagnostic fields: provider status, bounded/normalized message, quota reason, quota metric, and Retry-After when present. It does not store raw provider response JSON, headers, or credentials.
- Workflow remains manual-only and approval-gated. It now attempts Gemini first, then NVIDIA sequentially even if Gemini fails; each provider step is independently captured, artifact upload runs, and a final summary fails the job if either provider failed.
- Static readback checks: manual dispatch present; Gemini precedes NVIDIA; both provider steps use continue-on-error; artifact upload precedes final combined status; sanitized diagnostics present; raw response body persistence absent; secrets remain isolated to provider-specific step environments.
- Readback blob SHAs: workflow d3a81e60f712bbeeff89ba0557ab44cd90832071; Python ff23519350eeebedfa55f3adb7763b3e32b08ced.
- Live execution intentionally not triggered here. A new manual run still requires user approval (approve_provider_usage=yes) because it makes one request to each provider and may consume quota or incur charges.
- Status: IMPLEMENTED on feature branch; static readback GREEN; awaiting PR review/merge and user-dispatched provider test.


**Provider run #3 findings and next correction — 2027-01-01**
- Run #3: https://github.com/sanskaroot/root-media-cloud/actions/runs/53172460755; job ID 164657490978; artifact ID 18414304938 (711 bytes; expires 2027-01-08).
- Both provider steps executed. Gemini returned HTTP 429 (`PROVIDER_HTTP_ERROR`). NVIDIA returned HTTP 200 but artifact finish reason was `CONTENT_FILTERED`; no image was saved. Final combined step correctly failed because both provider steps failed.
- This proves the sequential workflow correction worked: NVIDIA was no longer skipped when Gemini failed. HTTP 200 does not mean image generation succeeded.
- Next correction: switch to a benign, non-animal scenic landscape prompt to avoid testing with a potentially sensitive animal depiction; persist a bounded allowlist of NVIDIA finish reason and safe provider error fields in the manifest. Keep one request/provider, manual-only dispatch, and explicit usage approval. Do not change quotas, billing, or keys.
- Live rerun not authorized by this register update; user must manually approve provider usage again.
- Status: observed failure causes documented; corrective implementation pending.


**Safe-prompt correction implemented — 2027-01-01**
- Generator prompt changed from a tiger/animal depiction to a benign alpine lake landscape with no people or animals.
- NVIDIA non-success finish reason is now recorded as a bounded `finish_reason` diagnostic in the manifest; raw provider response body is not stored.
- Existing Gemini sanitized quota diagnostics, Gemini-first/NVIDIA-second ordering, explicit usage approval, and manual-only trigger remain unchanged.
- Readback verification: updated Python blob SHA e83eb9767a46ae63f3aab0c07bd596a0cfe176b7; previous tiger prompt absent; new landscape prompt and finish-reason diagnostic present.
- No provider request made during this correction. Retest requires the user to manually dispatch and approve provider usage.
- Status: implementation complete on feature branch; live retest pending.


---

## 2027-01-01 — Image generation research and provider test consolidation

- Detailed dated record: [register/IMAGE_GENERATION_GPU_RESEARCH_AND_TESTS_20270101.md](register/IMAGE_GENERATION_GPU_RESEARCH_AND_TESTS_20270101.md)
- Operational read-first rules amended: [register/CHATGPT_FOCUS_REGISTER.md](register/CHATGPT_FOCUS_REGISTER.md), section 8.
- Consolidates SDXS CPU 10-PNG success, SDXS camera-motion GIF result and limitation, earlier SDXS/SDXL Turbo/FLUX.2 Klein GGUF investigations, Gemini + NVIDIA runs #2–#5, and user-supplied Modal T4/L4 static-image estimates.
- Verified Run #5 artifact: run `53173706254`, artifact `18415073745`, 793 bytes; Gemini HTTP 429 with Free Tier request quota `limit: 0`; NVIDIA SD3 Medium HTTP 404; no generated image. Artifact SHA-256: `00e51e27c645294f188f3bad8fdd6efa8a7f55f85bdf6a1d6bfa0170b00f6a89`.
- Modal T4/L4 speeds and per-image costs remain research estimates, not repository benchmarks. No Modal image pilot or billing action authorized by this registration.
- Status: PARTIAL — research and historical test evidence consolidated; next controlled Modal pilot requires explicit cost/usage approval.


---

## 2027-01-01 — Three-model CPU image benchmark completed (GREEN)

- One shared prompt; seeds 42–46; exactly five 512×512 PNGs each from SDXS-512-DreamShaper, SD Turbo + TAESD, and Hyper-SD SDXL.
- **15/15 images passed** final PNG decode, dimensions, and SHA-256 verification.
- SDXS: load 8.440 s; 5-image batch 19.491 s; mean 3.670 s/image.
- SD Turbo + TAESD: load 26.209 s; 5-image batch 23.631 s; mean 4.555 s/image.
- Hyper-SD SDXL: load 80.758 s; 5-image batch 159.686 s; first image 62.413 s, warm mean 24.029 s/image. Peak RSS approximately 14.66 GiB; keep sequential.
- Actions run: https://github.com/sanskaroot/root-media-cloud/actions/runs/53177475468
- Release: https://github.com/sanskaroot/root-media-cloud/releases/tag/three-model-cpu-benchmark-4
- Aggregate artifact: https://github.com/sanskaroot/root-media-cloud/actions/runs/53177475468/artifacts/18416784422
- No Modal, GPU, paid provider API, billing change, or new secret used. Modal cost estimates remain research-only.
- Detailed run logs, prompt, per-image timings, hashes and earlier duplicate-workflow failures: `register/IMAGE_GENERATION_GPU_RESEARCH_AND_TESTS_20270101.md`, sections 9.1–9.3.
- Status: GREEN — implementation, 15-image verification and release completed; clean shared-prompt branch prepared for merge.


## Printing Again — consolidated end-to-end audit registered — 2027-01-02

- Production-specific audit and correction gates are recorded in `register/WHY_BIG_COMPANIES_PRINTING_AGAIN_20270102.md` (M4-R11), on feature branch `fix/printing-again-end-to-end-20270102`.
- Latest run #38 (`53194268632`) reused the cached Maya2 MP3 + 43 SD Turbo PNGs (19,907,061 bytes; cache HIT), passed audio decode and Hindi timing JSON validation (29 phrases / 252 tokens; 97.656 seconds), then failed in storyboard construction with `voice window too short: 01_digital_future.png`.
- Root cause: minimum-duration scene scheduling did not handle two semantically adjacent anchors close together under estimated phrase timing. No source assets need regeneration.
- Consolidated correction scope: deterministic minimum-duration scene scheduling + tests; durable versioned storyboard checkpoint restore/save; preserve dependency cache before render; validate all 43 images and create contact sheet; pre-mux render QC + final metadata/full-decode QC; publish only verified generated evidence.
- Locked: reuse existing narration and images; no TTS/image regeneration, Whisper/ASR, paid provider, new credentials, extra music, or source/release destruction.
- Status: REGISTERED / implementation pending; no final MP4 or Release success claimed.


## Printing Again — consolidated source implementation update — 2027-01-02

- M4-R11 source corrections are implemented on feature branch fix/printing-again-end-to-end-20270102 and recorded in the production register.
- Added deterministic short-window scene scheduling, strictly ordered semantic anchors, malformed/empty timing and missing-asset fail-closed checks, plus regression tests.
- Added validated storyboard, silent-render and final-video checkpoints. A retry can restore the latest verified stage; a final-cache hit validates SHA256 and full decode and skips both render and mux.
- Added all-43-image decode validation, contact sheet generation, 43-scene/full-caption coverage checks, pre-mux QC and final metadata/full-decode QC.
- Cache caps now allocate within the existing 8.5 GB planning budget: HF 7,000 MB; inputs 500 MB; toolchain 700 MB; storyboard 50 MB; silent render 125 MB; final package 125 MB. Oversized stage caches fail closed and are skipped.
- Feature branch latest commit: 455d336f52d6bf1487ed1791c29b953e1c44f162. Runtime tests, full render, Release upload/readback remain pending; do not report GREEN until verified.


- **M4-R11 final readback:** production register records exact 43 storyboard image references, corrected 43-scene validation, input-cache fallback repair, checksum verification and latest workflow commit `74392a8d82c59eada5b6b94b74917b86a87237e7`. Runtime execution remains pending; no GREEN claim.


## 2027-01-02 — Printing Again PR #187 and prior-run evidence update

- Production register remains the detailed source of truth: `register/WHY_BIG_COMPANIES_PRINTING_AGAIN_20270102.md`, branch `fix/printing-again-end-to-end-20270102`.
- PR #187: https://github.com/sanskaroot/root-media-cloud/pull/187; head `5d633dbc13122b2dceb4ad12f46f65381b7ad92e`; open, not merged at this readback.
- Rechecked failed prior run #38 / job `164726564410`: input cache HIT; existing Maya2 narration + all 43 PNGs reused; narration full-decode passed; measured duration 97.656 s; authored Hindi timing JSON validated (29 phrases / 252 tokens); failure was the old builder's `voice window too short: 01_digital_future.png`. This failure predates the PR correction and is not evidence against the new builder.
- PR head workflow checks observed: most unrelated contract suites successful; two SANSKAROOT KIDS render checks failed and two Whisper preflight runs were still in progress at readback. These are not the Printing Again render workflow. No merge or new render triggered yet.
- Explicit next gate: resolve/confirm PR check policy and merge the reviewed correction; then run the Printing Again workflow on the merged head, confirm storyboard checkpoint, then render/mux/QC/Release. Preserve the input cache; do not regenerate TTS or images.
- Status: REGISTER UPDATED; PR merge/render pending. No final MP4/Release claimed.


---

## 2027-01-02 — Asset-first video production pipeline registered

- Detailed plan: `register/ASSET_FIRST_VIDEO_PIPELINE_AI_SEEMA_20270102.md`.
- Source: YouTube Short `SgcDA9PK5UU`, `AI की सीमा || आचार्य प्रशांत`, 141 seconds, channel `@ShriPrashant`.
- Registered staged process: original script → narration/voice → storyboard/design → topic-matched assets → per-video GitHub Release → central JSON library with stable asset/token IDs and SHA-256/provenance → final render after prerequisites are ready.
- Existing registry: `library/assets/printing-again-v1.json` (uses `asset_id`); formal metadata contract: `production-library/asset-library/asset-manifest.v1.schema.json`.
- Existing Cloudflare five-image workflow run `53191744548` completed, but its five generic prompts are unrelated. Do not reuse those images for this video.
- YouTube transcript connector returned `planLimitReached`; no exact transcript was retrieved. A separate one-credit transcription route is not used without approval. Any production script must be an original adaptation, not a verbatim transcript.
- No Cloudflare inference, new voice generation, asset download, per-video Release or render has started. GitHub connector has no direct workflow-dispatch or Release upload operation; a dedicated workflow must be manually dispatched when implemented.
- **Status:** REGISTERED / PARTIAL. Source metadata verified; script/voice/storyboard/assets/release/render pending. Free-first; no new billing or credentials.



---

## 2027-01-02 — AI की सीमा asset-first production package

- Detailed execution register: `register/ASSET_FIRST_VIDEO_PIPELINE_AI_SEEMA_20270102.md`.
- Transcript: ProClipper job `3747` completed for `SgcDA9PK5UU`; Hindi transcript retrieved after user approved one credit. 26 transcript credits remained. Only paraphrased source ideas were used; no verbatim transcript stored as narration.
- Original Hindi script, storyboard, design notes, five Cloudflare prompts, credits and voice intake requirements committed under `videos/ai-ki-seema-sgcda9pk5uu/`.
- Created `library/library.json`; imported all 43 existing records from `library/assets/printing-again-v1.json`, preserving the source file and adding stable legacy `token_id` aliases. New records append only after actual image validation and SHA-256.
- Added manual-only workflow `.github/workflows/ai-ki-seema-cloudflare-assets.yml`; exactly five sequential Cloudflare FLUX.1 Schnell requests, explicit `confirm_generation=yes`, no retries, image decode/480×854 validation, checksums, dedicated per-video Release `ai-ki-seema-sgcda9pk5uu-assets-v1`, then append to central library.
- Workflow is committed and readback verified, but not dispatched. No Cloudflare inference, generated image, Release upload or new library asset record is claimed yet. User must manually start the Actions workflow and set `confirm_generation=yes`; stop on provider/quota/auth errors. No paid upgrade, billing change or new secret.
- Voice recording and final rendering remain pending.
- **Status:** PARTIAL — script/storyboard/prompts/workflow/library implemented; image generation, per-video Release, voice recording and final render pending.


- **Workflow readback:** GitHub Actions recognizes `.github/workflows/ai-ki-seema-cloudflare-assets.yml` as active (workflow ID `477138068`). Manual dispatch URL: https://github.com/sanskaroot/root-media-cloud/actions/workflows/ai-ki-seema-cloudflare-assets.yml. Workflow has not yet run; zero generated assets and no video Release claimed.


---

## 2027-01-02 — Mandatory library-first image reuse + AI Ki Seema 25 Hero Visuals

- Permanent rule for every video: inspect `library/library.json` BEFORE image generation; match by token ID, semantic tags, scene/subject metadata and verified asset file/release; reuse suitable existing images; generate only unmatched concepts. Prompt-only records do not count as existing image files.
- AI Ki Seema (`SgcDA9PK5UU`) audit: 43 current library entries were inspected; all belong to Printing Again (`kn2DN16uOys`); no suitable match for the 25 requested concepts. Existing five AI Ki Seema prompts are not generated assets. Result: 0/25 reusable matches; 25 concepts pending generation.
- Approved cost discipline: existing Cloudflare FLUX.1 Schnell, one sequential request per missing concept, minimum 4 steps, concise descriptive prompts, no retries on errors; preserve provider originals and create only a local 480x854 derivative—never spend another inference request just to get 480p/720p. Post-inference resize does not reduce Neurons. Capture actual provider usage when exposed; never invent a Neuron total or assume free quota.
- No generation has run yet. Upgrade and validate the current five-image workflow to perform a library-first preflight and generate only missing concepts; then user manually dispatches it. No paid upgrade, new secret, or billing change.
- Detailed register: `register/ASSET_FIRST_VIDEO_PIPELINE_AI_SEEMA_20270102.md`.


### 2027-01-02 — AI Ki Seema 25-image workflow implementation

- 25 unique visual prompts prepared and registered with stable tokens/reuse keys; central library audit found no exact reusable match in the 43 existing Printing Again assets.
- Cloudflare workflow upgraded for library-first SHA-verified reuse, missing-only sequential generation, 4-step FLUX.1 Schnell requests, one local 480x854 derivative, original preservation, no retries, provider usage capture and future semantic reuse keys.
- Commits: prompts `e87524c35f39a83e81f35a94af3d975e286754d9`; workflow `2a0b5cb95899caa08fd371139d95b81c83aee518`.
- Static readback verified 25 prompts/unique IDs, manual-only trigger, library preflight, checksum validation, four-step request and reuse metadata.
- No Cloudflare request/image download/Release/library append has run yet. User must manually dispatch with `confirm_generation=yes`: https://github.com/sanskaroot/root-media-cloud/actions/workflows/ai-ki-seema-cloudflare-assets.yml. No guaranteed neuron total or free quota is claimed; no billing changes or new credentials.
- Detailed record: `register/ASSET_FIRST_VIDEO_PIPELINE_AI_SEEMA_20270102.md`.


---

## 2027-01-02 — New asset-first video registered: xCya2QmemlY

- Detailed register: `register/ASSET_FIRST_VIDEO_PIPELINE_XCYA2QMEMLY_20270102.md`.
- Source: https://youtube.com/shorts/xCya2QmemlY (YouTube ID `xCya2QmemlY`).
- Required sequence: Hindi transcript → original narration script → complete hero-word inventory → central-library semantic reuse audit → missing-only Cloudflare image generation → validated downloads/SHA-256 → per-video Release + library append.
- Current library readback: 68 records, SHA `e1acc891eda907c47e83b809bfc072b02aaa582a`. Existing AI Ki Seema assets are not presumed relevant; every reuse requires verified semantic match and valid release file/hash.
- Free-first guard: existing Cloudflare Workers AI FLUX.1 Schnell only; sequential minimum-4-step requests; local resize only; no retry on quota/auth/provider errors; no new billing/credentials.
- No transcript request or image inference was made at registration time. No images are claimed generated/downloaded yet.
- **Status:** REGISTERED / PARTIAL; transcript, script, hero concepts, library audit, prompts and image workflow pending.


### 2027-01-02 — xCya2QmemlY crypto-heist script and image workflow

- Detailed register: `register/ASSET_FIRST_VIDEO_PIPELINE_XCYA2QMEMLY_20270102.md`.
- ProClipper Hindi transcript job `3750` completed for `xCya2QmemlY`; one transcript credit used, 25 remain.
- Original Hindi narration, source/fact-check notes, storyboard, design, rights notes and 22 unique hero prompts committed under `videos/binance-crypto-heist-xcya2qmemly/`.
- Library audit: 68 entries; no verified topic-matching assets for this crypto-heist storyboard (0/22 reuse, 22 concepts pending generation). AI Ki Seema visuals are not relevant; legacy records without hashes are not reusable.
- Manual-only Cloudflare workflow `.github/workflows/binance-crypto-heist-assets.yml` is active in Actions (workflow ID `477152349`), 22 sequential FLUX.1 Schnell requests max, 4 steps, local 480x854 resize, no retries, existing secrets only, dedicated Release and append-only library update.
- **No image inference/download/Release has run yet.** User must manually dispatch with `confirm_generation=yes`: https://github.com/sanskaroot/root-media-cloud/actions/workflows/binance-crypto-heist-assets.yml. No paid upgrade, new credential or billing change.
- **Status:** PARTIAL — script and workflow verified; images, Release, voice and render pending.


- **Follow-up verification:** semantic reuse tags added to all 22 prompts; workflow now matches semantic tags against the central library, uses a 60-minute timeout and retains 4-step sequential requests/no retries. Latest prompt commit `391f994addebe14d948994d68546c649c65d1899`; workflow commit `4537ff38bb0481be5c75718624e8ea1588a4129d`. Static checks passed. Library remains at 68 records; no images generated/downloaded yet.


---

## 2027-01-02 — New asset-first video registered: X3TnasSHx88

- Detailed register: `register/ASSET_FIRST_VIDEO_PIPELINE_X3TNAS_SHX88_20270102.md`.
- Source: https://youtube.com/shorts/X3TnasSHx88.
- Required order: Hindi transcript → original script → complete hero-word inventory → semantic library reuse audit → missing-only Cloudflare image generation → validated download/SHA-256 → dedicated Release and library append.
- Root register read before work; prior SHA `5b6391af51aa4d28b9436a8cc6f6c6a93c45d85f`.
- Central library read before work: 68 records, SHA `e1acc891eda907c47e83b809bfc072b02aaa582a`; exact semantic matches to be checked after script/hero concepts exist.
- ProClipper currently reports 25 transcript credits. Existing Cloudflare secrets only; no paid upgrades, new credentials or billing changes.
- No transcript request or image inference at registration time.
- **Status:** REGISTERED / PARTIAL; all production stages pending.


### 2027-01-02 — X3TnasSHx88 washing-machine safety video
- Detailed register: `register/ASSET_FIRST_VIDEO_PIPELINE_X3TNAS_SHX88_20270102.md`.
- ProClipper Hindi transcript job `3751` completed; 71-second source; one credit used, 24 remain.
- Original Hindi script, source/safety research, storyboard, design, credits and 18 unique tagged hero prompts committed under `videos/washing-machine-electric-shock-x3tnasshx88/`.
- Library audit: 68 records; 0/18 topic-matching verified reuse; 18 concepts pending generation.
- Manual-only workflow `.github/workflows/washing-machine-safety-assets.yml` active in Actions (ID `477155478`); 4-step sequential FLUX.1 Schnell, local 480x854 derivative, SHA-256, no retries, dedicated Release and append-only library update.
- Safety editorial guardrail: never advise touching/unplugging suspect wet appliance; RCCB is additional protection, not earthing replacement; electrician inspection required.
- **No images generated/downloaded yet.** User manual dispatch required with `confirm_generation=yes`: https://github.com/sanskaroot/root-media-cloud/actions/workflows/washing-machine-safety-assets.yml. No paid upgrade, new secrets or billing changes.
- **Status:** PARTIAL — script/prompts/workflow verified; images, Release, voice and render pending.


### 2027-01-02 — X3TnasSHx88 washing-machine asset workflow result
- GitHub Actions run [53204217153](https://github.com/sanskaroot/root-media-cloud/actions/runs/53204217153) completed **success**; all generation, Release and library append steps passed.
- 18 concepts generated; 18 originals + 18 local 480x854 derivatives; dedicated Release contains 46 assets (36 hero images + 10 support files): https://github.com/sanskaroot/root-media-cloud/releases/tag/washing-machine-electric-shock-x3tnasshx88-assets-v1.
- Central library count increased from 68 to 86; append commit `f00b648`. A non-fatal README metadata 404 was recovered by uploader refresh; not a workflow failure. No retry needed.
- Do not rerun the batch. Rights review, voice and final render remain pending.
- Detailed evidence: `register/ASSET_FIRST_VIDEO_PIPELINE_X3TNAS_SHX88_20270102.md`.
- **Status:** GREEN — asset generation/Release/library registration succeeded; final video not yet rendered.

### 2027-01-02 — Binance Crypto Heist workflow failure diagnosis and repair
- Failed run `53203827856` inspected; generation and Release succeeded, final library append failed because `git push` was rejected as non-fast-forward (`fetch first`) after concurrent main-branch update.
- Dedicated Release verified: `binance-crypto-heist-xcya2qmemly-assets-v1` contains 54 files: 22 originals, 22 local 480x854 derivatives and 10 support files. Do not regenerate images.
- Race-safe library append implemented: fetch latest main, rebuild append against latest library, idempotently preserve matching token/SHA records, reject conflicting hashes, and bounded retry for concurrent push races.
- Workflow fix commit: `2e04016888872af175f632240e8b17e92de14154`; workflow blob SHA: `2cc177ec0340f848d6cd8c8854689e44c4333ed9`.
- Manual rerun still required to register assets; library-first reuse should prevent repeat inference for assets already present in the central catalogue. No new credentials/billing changes.
- **Status: PARTIAL** — Release assets GREEN; central library registration awaiting rerun verification.
### Binance no-inference library registration recovery
- Added `.github/workflows/binance-crypto-heist-register-assets.yml` (commit `13dfd3691c28fe174810ccef3bfb16836a7456f6`). It registers the 22 already-generated assets from the existing Release usage report, validates source and count, preserves matching token/SHA records, rejects conflicts, and retries concurrent main updates. No Cloudflare inference or image regeneration.
- Dispatch only this registration workflow with `confirm_registration=yes`: https://github.com/sanskaroot/root-media-cloud/actions/workflows/binance-crypto-heist-register-assets.yml. Do not rerun the original generation workflow for recovery.
- Status remains PARTIAL until Actions success and central-library readback prove all 22 records.