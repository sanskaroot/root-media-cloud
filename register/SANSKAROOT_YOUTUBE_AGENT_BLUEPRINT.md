# Sanskaroot YouTube Agent (SYA) — Implementation Blueprint

**Status:** B1 PARTIAL — scope registered; initial config contract added  
**Repository:** `sanskaroot/root-media-cloud` (existing repository; no separate repo)  
**Register:** `REGISTER.md`  
**Date:** 2026-12-20

## 1. Purpose
Create a free-first, resumable YouTube production agent within Root Media Cloud. It accepts an approved topic/channel request, researches and drafts a script, generates narration, prepares visuals, invokes the existing Root Media Engine production lane, runs technical QC, then uploads privately to YouTube. Public publishing is disabled by default and is not part of the initial automation.

## 2. Architecture decisions
- **Source of truth:** Git repository for code, schemas, non-secret policy/config and audit documentation.
- **Compute/scheduler:** GitHub Actions on Ubuntu runners; manual-first. Scheduled runs are added only after manual runs pass.
- **Durable state:** persistence adapter interface. GitHub upload ledger is already implemented for YouTube idempotency. Supabase/PostgreSQL is a proposed adapter for multi-stage job state, locks and audit logs, but remains OPTIONAL until project creation, free-tier availability, secrets and a live connectivity test are confirmed. Do not make the pipeline dependent on an unconfigured database.
- **AI routing:** OmniRoute OpenAI-compatible adapter; endpoint/model names supplied through repository configuration/secrets, never hard-coded from guesses.
- **Media:** call existing RME/HyperFrames/GSAP/FFmpeg/FFprobe/Piper workflows via narrow adapters. Do not create a second renderer or modify established RME scripts.
- **YouTube:** reuse `.github/workflows/youtube-release-uploader.yml` and `tools/youtube-uploader/upload.py` after an audit. Preserve resumable transfer, private default, explicit public confirmation and GitHub-committed idempotency ledger.
- **Artifacts:** Actions artifacts for short-lived intermediate output, minimal retention; no large media committed to Git. Supabase Storage only if separately configured and proven useful.

## 3. Repository layout (scoped additions)
- `sya/`: CLI, orchestration, state transitions, recovery and policy.
- `agents/`: research, script, voice, visuals, production, QC, SEO and upload adapters.
- `integrations/omniroute/`, `integrations/supabase/`, `integrations/rme/`, `integrations/youtube/`.
- `config/sya/`: channels, models, publishing and production settings.
- `.github/workflows/sya-manual.yml`, later `sya-scheduled.yml` and `sya-cleanup.yml`.
- `database/schema.sql`: only if/when Supabase is selected and configured.
All paths are additive; audit for conflicts before creating each file.

## 4. State machine
Job states: `PENDING → RUNNING → COMPLETED`; terminal/error states: `FAILED`, `BLOCKED_POLICY`, `BLOCKED_QC`, `CANCELLED`. Each stage has `PENDING/RUNNING/PASS/FAILED/SKIPPED`. A stage may be skipped only when its validated output and content hash are recoverable. A YouTube upload must be reconciled against the existing idempotency ledger before retry. Locks use owner/run ID plus expiry and must be released in a finally/cleanup path; expired locks are recoverable only after checking the owning run.

## 5. Security and publishing policy
- Default to dry-run and private visibility.
- Public publishing is hard-disabled in initial config. Do not use an environment flag alone to bypass the policy.
- Require approved channel IDs, bounded daily/weekly quotas, QC pass, processing success, duplicate check and explicit human authorization before any future public-release feature.
- No secret values in logs, job JSON, artifacts or Git.
- Use least-privilege GitHub workflow permissions and pinned third-party actions where repository conventions permit.
- Emergency stop is checked at workflow entry and again before expensive/render/upload stages.
- Do not upload private user recordings to public repositories or unapproved providers.

## 6. Free-tier and runtime guardrails
GitHub-hosted runners are ephemeral and quota-limited. Add explicit timeout, single-worker media profile, concurrency group, retries with bounded backoff, artifact retention and usage accounting. Supabase free-tier limits and GitHub Actions quotas can change; verify current account limits before relying on them. No paid fallback or billing activation without explicit approval. CPU-only runners should not perform full Blender scenes; use the established HyperFrames + FFmpeg path.

## 7. Batch acceptance gates
- **B1:** repository/RME audit, this blueprint, safe config defaults. No RME script changes.
- **B2:** manual dry-run, state store, lock/idempotency contract, emergency stop. Live Supabase is a separate evidence gate.
- **B3:** actual research/script JSON, Piper audio and SEO metadata; provider adapter tests.
- **B4:** actual RME-rendered MP4 + FFprobe QC report.
- **B5:** authorized real private YouTube test upload; processing verification and idempotency reconciliation. No public flip.
- **B6:** schedule, interruption/resume test, cleanup restricted to SYA-owned temporary artifacts.

## 8. Current known reuse / blockers
- Existing YouTube uploader and manual workflow are present and must be reused, not duplicated.
- Existing film/research/voice contracts and HyperFrames + FFmpeg production workflows exist. Map and reuse them during B1/B2.
- No Supabase project URL/key, OmniRoute API key, YouTube OAuth secrets or approved channel IDs have been verified in repository configuration. Never infer their presence from documentation.
- The existing uploader docs state OAuth secrets were not configured and no live upload/publication had been performed at that documentation point; re-check actual workflow evidence before claiming current status.

## 9. Reporting
For each batch report: IMPLEMENTED / INTEGRATED / REUSED; TEST EVIDENCE; SECURITY & EXECUTION-BOUNDARY EVIDENCE; commit SHA; blockers. GREEN requires runtime evidence, not documentation or mocks alone.
