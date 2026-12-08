# Goose CLI GitHub Actions Bootstrap — Task Register

**Date:** 2026-12-09  
**Status:** REGISTERED / IMPLEMENTED ON FEATURE BRANCH / RUNTIME NOT VERIFIED  
**Repository:** `sanskaroot/root-media-cloud` (PUBLIC)  
**Feature branch:** `feat/goose-cli-bootstrap`  
**Base:** Goose Blueprint PR #20 head `5108bc2e2c2c721739a527e30a13062328cd9c20`  
**Dependency:** PR #20, which itself targets the unmerged register branch from PR #19. This implementation PR must remain stacked and unmerged until the dependency chain is resolved and the user approves.

## 1. User intent and bounded outcome

Start the Root Media Cloud Goose lane without connecting an LLM provider or granting Goose repository-write access. First prove that a standard GitHub-hosted Ubuntu runner can install and identify a pinned Goose CLI binary non-interactively.

This is an infrastructure/bootstrap check only. It is not a coding-agent run.

## 2. Existing work reused

- Reuse the public repository and its existing manual-only GitHub Actions pattern.
- Reuse the registered split deployment design in `register/GOOSE_ROOT_MEDIA_CLOUD_GITHUB_ACTIONS.md`.
- Reuse standard GitHub-hosted `ubuntu-24.04`; no OCI VM, self-hosted runner, laptop install, or private repository access.
- Goose official install script supports `GOOSE_VERSION` and `CONFIGURE=false`; pin the tested CLI to `v1.62.0`.
- Official source: https://github.com/aaif-goose/goose
- Official install script: https://github.com/aaif-goose/goose/blob/main/download_cli.sh
- Release: https://github.com/aaif-goose/goose/releases/tag/v1.62.0
- Goose project license: Apache-2.0; upstream LICENSE at tag v1.62.0 was inspected.

## 3. Implementation scope

Add one workflow: `.github/workflows/goose-cli-bootstrap.yml`.

- Trigger: `workflow_dispatch` only; no push, pull_request, schedule, issue_comment or external trigger.
- Runner: standard GitHub-hosted `ubuntu-24.04`.
- Concurrency: one run; cancel-in-progress false.
- Timeout: 10 minutes.
- Permissions: `contents: read` only.
- Install pinned Goose CLI v1.62.0 with the official installer, non-interactively (`CONFIGURE=false`) into a runner-local directory.
- Verify `goose --version`, `goose --help`, executable path, binary SHA-256, runner OS/architecture and basic CPU/RAM/disk facts.
- Write a compact machine-readable JSON evidence report and upload it as a short-retention (3-day) Actions artifact.
- Do not checkout or modify repository source during this bootstrap check unless technically required; do not commit generated reports.

## 4. Explicit non-goals / prohibited actions

- Do not configure a model provider, send an inference request, call `goose run`, or create a Goose session.
- No API key, provider secret, GitHub write token, new credential, new account, paid API/model/service, billing or payment method.
- No Goose task execution, code editing, commit, branch creation by the workflow, PR creation, main push, auto-merge, deployment or publishing.
- No access to private ROOT Media Engine, BullRoot, OCI BullRoot VM, private assets, production recordings or other repositories.
- No self-hosted runner, Docker daemon, GPU, external storage or persistent agent.
- Do not dispatch the workflow automatically. User must explicitly authorize a runtime test.

## 5. Security and cost boundary

The repository is public. Workflow inputs/logs/artifacts must contain no private content or credentials. Keep token permissions read-only. Use only the standard public GitHub-hosted runner; do not assume model inference is free (no inference is performed in this task). Artifact retention is limited to 3 days. Any provider integration and any write-enabled Goose execution require separate register entries and explicit user approval.

## 6. Acceptance gates

1. Workflow YAML parses and contains only `workflow_dispatch`.
2. Job uses `ubuntu-24.04`, one concurrency slot, bounded timeout and `contents: read`.
3. Installer is the official Goose installer with `GOOSE_VERSION=v1.62.0` and `CONFIGURE=false`.
4. No provider environment variable, secret reference, inference command or write permission exists.
5. Static/security review confirms no untrusted PR/fork trigger and no private repository access.
6. After user-authorized manual dispatch: install succeeds; `goose --version` reports v1.62.0; `goose --help` exits 0; binary SHA-256 and runner resource evidence are recorded; artifact is inspectable.
7. Runtime remains NOT VERIFIED until the workflow is manually dispatched and its logs/artifact are inspected. A successful install alone does not authorize a model provider or Goose coding tasks.

## 7. Rollback / recovery

Disable or revise only this new workflow on the feature branch if the check fails. Preserve logs and diagnostic evidence. Do not delete branches, existing artifacts, workflows, accepted renders or prior benchmark work.

## 8. Result record — implementation committed; runtime pending

- REGISTER-first commit (index update): `3879606fcf06000bc061fa605c183b6a26e1c68f`.
- Task register commit: `22f2c42753c073e222b3fcdc607e3baa1cf4f960`.
- IMPLEMENTED workflow commit: `043888b612c2c456fb8d0bc6045dbfd487843b46`.
- Version-evidence hardening commit: `454da341d63bb0865be96e95ffd0534794e47f8b`.
- Files: `.github/workflows/goose-cli-bootstrap.yml`; this task register; `REGISTER.md`.
- Draft implementation PR: [#21](https://github.com/sanskaroot/root-media-cloud/pull/21), stacked on PR #20; do not merge.
- Static source review: manual-only trigger; `ubuntu-24.04`; `contents: read`; concurrency one; 10-minute timeout; installer script pinned to Goose tag `v1.62.0`; `GOOSE_VERSION=v1.62.0`; `CONFIGURE=false`; CLI version/help and binary SHA capture; compact JSON runner report; three-day evidence artifact.
- Upstream Goose LICENSE at `v1.62.0` verified as Apache-2.0.
- No provider, model, key, inference request, `goose run`, GitHub write token, repository checkout, code-editing task, PR creation by the workflow, deployment or publishing.
- Static source review only; YAML/action execution has not yet been validated by a workflow run.
- Runtime workflow run: NOT DISPATCHED / NOT VERIFIED. User authorization required before manual dispatch.
- SECURITY & EXECUTION-BOUNDARY EVIDENCE: source-level review completed; runtime evidence pending.
- Status: **PARTIAL — IMPLEMENTED ON FEATURE BRANCH; RUNTIME NOT VERIFIED.**
- Blocker: PR #20 → PR #19 dependency chain; no user-authorized runtime dispatch or provider selection.

