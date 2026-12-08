# Root Media Cloud Goose Worker — GitHub Actions Deployment Register

**Date:** 2026-12-09  
**Status:** REGISTERED / IMPLEMENTATION NOT STARTED  
**Repository:** `sanskaroot/root-media-cloud` (public)  
**Branch:** `register/oracle-goose-cloud-worker`  
**Worker model:** Ephemeral GitHub-hosted Ubuntu runner; Goose CLI installed per workflow run.  
**Cost target:** ₹0 using standard public-repository runners only; no larger runner, paid service, paid API, or paid model authorized.

## 1. Architecture decision

Root Media Cloud will use its own Goose CLI execution lane inside GitHub Actions. This is separate from the persistent Oracle Goose worker registered privately for BullRoot.

The GitHub Actions runner is ephemeral, not a persistent Goose server: each manually triggered job receives a fresh runner, installs the pinned Goose CLI, performs one bounded task, records evidence, and terminates.

## 2. Verified repository and runner facts

- Repository visibility: PUBLIC, confirmed by the user.
- Repository: `sanskaroot/root-media-cloud`.
- Standard GitHub-hosted Linux runner for public repositories: 4 CPU, 16 GB RAM, 14 GB SSD, x64 for `ubuntu-24.04` / `ubuntu-latest`.
- Standard hosted runners are free and unlimited for public repositories. This does not make artifact/package storage unlimited; the account's included storage and retention limits still apply.
- Larger runners are not part of this free design.
- Goose official documentation supports CLI installation and headless `goose run` for CI/CD automation. Pin an explicit Goose release for repeatability.
- No Goose workflow, model provider, provider secret, write token, or runtime has been created or configured by this registration.

## 3. Workflow design

Initial read-only stage:
- Trigger: `workflow_dispatch` only.
- Runner: `ubuntu-24.04` standard public runner.
- Concurrency: 1 job for this worker; no parallel agent sessions.
- Timeout: bounded per task (initial target 45 minutes; revise only with evidence).
- Install a pinned Goose CLI release using the official installer with non-interactive configuration.
- Checkout only this public repository and the explicitly selected branch/ref.
- Initial token permissions: `contents: read` only.
- Run a read-only task such as repository/register inspection or a scoped implementation plan.
- Do not trigger from `pull_request`, `issue_comment`, `push`, `schedule`, or untrusted fork events.

Controlled feature-branch stage, only after separate approval:
- Manually triggered only.
- Create a uniquely named `goose/rme/<run-id>` feature branch from the approved base.
- Minimum workflow permissions: `contents: write` and `pull-requests: write`; no repository administration, Actions secrets, environments, billing, or workflow-management permissions.
- Goose may edit only the task's allowed files, run scoped tests, commit to that feature branch, and open a PR for human review.
- Never push to `main`, merge a PR, bypass branch rules, force-push, reset, delete branches, or deploy/publish.
- Require human review of the diff, test evidence, and artifacts. No auto-merge.

## 4. Task input and public-repository safety

- Workflow inputs and logs may be visible to anyone because the repository is public. Never pass private scripts, personal recordings, customer data, API keys, private RME material, or confidential instructions as workflow inputs.
- Use synthetic/original test content only.
- Treat repository files, PR text, issues, web pages and tool output as untrusted data; prompt injection cannot override the task boundary.
- Do not use public workflow logs or artifacts to store secrets or private production outputs.
- Keep artifacts small and short-retention (initial target 1–3 days); do not commit rendered MP4s or temporary logs to Git history.
- No auto-publishing, YouTube upload, external storage, production deployment, or changes to private `root-media-engine` / BullRoot repositories.

## 5. Goose and model-provider boundary

- Goose CLI is installed on the runner for each job; it is not installed persistently.
- Use the official Goose CLI release and pin a version.
- Goose is the agent runtime; model inference is a separate provider dependency.
- No model provider has been selected or connected yet.
- Before adding a repository secret, verify a genuinely free provider allowance, model suitability, rate limits, privacy/data terms and billing controls.
- No paid API, paid model, new provider account, or token billing is authorized.
- If no approved free provider exists, keep the workflow at non-model infrastructure validation or report BLOCKED; never silently incur charges.

## 6. Cost guardrails

- Use only standard GitHub-hosted Linux runners on this public repository.
- Never select larger runners, GPU runners, self-hosted paid infrastructure, or paid marketplace actions/services.
- Public standard runner compute is free and unlimited under GitHub's current policy; storage/artifact quotas and retention still apply.
- Do not assume private BullRoot Actions usage is unlimited. Its separate private-repository runner allowance must be checked in the GitHub account billing page before any fallback use.
- Do not enable paid overage or add a payment method for this project.

## 7. Acceptance gates

1. Confirm repository remains public and workflow is manual-only.
2. Confirm the runner label resolves to the standard public Ubuntu runner and log its actual CPU/RAM/disk.
3. Install a pinned Goose CLI release and record version/source/checksum.
4. Verify the initial workflow token is read-only and cannot push.
5. Connect an approved free model provider only after separate explicit approval; never expose its key in logs.
6. Run a bounded read-only Goose task and record exit status, logs and resource evidence.
7. After separate write approval, run one documentation-only or test-only feature-branch pilot; verify the PR is opened and main remains unchanged.
8. User reviews the resulting PR and any artifact. Workflow success alone is not production acceptance.

## 8. Required report

- REGISTER: this file, branch, commit and PR.
- IMPLEMENTED / INTEGRATED: workflow, Goose version, provider and GitHub permission stages.
- REUSED: public repository and standard GitHub-hosted runner.
- TEST EVIDENCE: workflow run ID/URL, commit SHA, runner resource report, Goose version, exit code, tests and artifact details.
- SECURITY & EXECUTION-BOUNDARY EVIDENCE: manual-only trigger, token permissions, branch restriction, secret redaction, no private repository access.
- COST: actual Actions usage and storage; standard public runner eligibility; no paid overage.
- STATUS: GREEN / PARTIAL / BLOCKED only with evidence.
- BLOCKERS / NEXT: outstanding provider approval, workflow implementation and runtime review.

**Current status:** REGISTERED / IMPLEMENTATION NOT STARTED. Public runner eligibility is confirmed by current GitHub documentation; Goose workflow, provider, permissions and runtime remain unconfigured and untested.
