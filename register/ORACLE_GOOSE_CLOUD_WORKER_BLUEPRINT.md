# Oracle Cloud Goose Worker — Blueprint Register

**Date:** 2026-12-08  
**Status:** REGISTERED — Oracle VM provisioned and RUNNING; secure access, Goose installation, and runtime verification pending.  
**Repository:** `sanskaroot/root-media-cloud`  
**Branch:** `register/oracle-goose-cloud-worker`  
**Target hosting:** Oracle Cloud Infrastructure (OCI) Always Free resources, if currently available and eligible.  
**Cost target:** ₹0 additional recurring spend. No paid upgrade or Pay As You Go resources authorized.

## 1. Objective

Run Goose as a remote cloud coding/automation worker on a dedicated Oracle Cloud VM so the user's Dell laptop is not required for agent execution. The VM will access approved GitHub repositories and work on isolated feature branches. The laptop, if used, is only a control/monitoring client; it is not the execution host.

This is a persistent VM design, not a GitHub Actions ephemeral-runner design. GitHub remains the source of truth for source code, registers, commits, pull requests, and CI evidence.

## 2. User decisions captured

- Host Goose on Oracle Cloud rather than the user's laptop.
- Use a normal cloud VM; **no Static/Reserved Public IP is required**.
- Prefer Oracle Cloud Always Free resources and keep the target spend at ₹0.
- Do not depend on the Mumbai region alone; if capacity is unavailable, check another eligible region such as Hyderabad, but do not assume either has capacity.
- Keep Goose separate from the existing BullRoot VPS and production services.
- Preserve the standing sequence: **Register first → Work second → Result third**.
- No paid services, billing upgrade, new credentials, destructive action, live trading, or auto-publishing without separate explicit approval.

## 3. Proposed architecture

### 3.1 Dedicated worker VM

- OCI Compute VM, preferably Ampere A1 ARM64 if the current Always Free offer, regional capacity, and Goose/dependency compatibility are confirmed.
- Ubuntu 24.04 LTS ARM64 (or another currently supported Ubuntu LTS if compatibility requires it).
- Docker/Compose for the Goose runtime and task-specific execution environment.
- Dedicated non-root Linux account; no routine root execution.
- Minimal disk, CPU, and RAM allocation within verified Always Free quotas.
- No GPU requirement and no local video rendering/model inference on the worker.
- No Static/Reserved Public IP. Use the VM's ordinary networking only where required; prefer outbound-only connectivity and private/tunnel access for administration.

### 3.2 Control and source-of-truth flow

1. User authorizes a bounded task.
2. ChatGPT maintains the project blueprint/register, defines task scope, and reviews security and evidence.
3. Goose reads the relevant register and repository instructions.
4. Goose implements only the assigned task on a named feature branch.
5. Goose runs scoped tests and records logs/results.
6. Goose creates a commit and Pull Request only when that permission is explicitly enabled for the pilot.
7. ChatGPT reviews the diff, tests, and execution-boundary evidence.
8. User retains final authority to merge, deploy, publish, or approve any paid resource.

GitHub repositories and PRs are the durable audit trail. The VM is replaceable compute, not the canonical storage location.

## 4. Region and IP strategy

- Do not reserve or allocate a Reserved/Static Public IP for this project.
- First check the user's existing OCI tenancy and subscribed regions; do not create duplicate accounts.
- Try the preferred region only after confirming its current service availability and free-tier eligibility.
- If VM creation returns an out-of-capacity error, stop and inspect other eligible regions/availability domains. Do not repeatedly create/delete resources or change paid capacity.
- A region change can require new networking resources; verify subnet, VCN, security list/NSG, and VM placement before provisioning.
- Administration should preferably use a private overlay VPN/tunnel or another authenticated access path. Do not expose Goose's API or an unauthenticated control port to the public internet.
- Dynamic public IP changes must not break the core worker workflow because GitHub access is outbound HTTPS and the VM should not require inbound public access for normal task execution.

## 5. Free-tier and cost guardrails

Before provisioning, verify the current official OCI Always Free offer, account eligibility, regional availability, supported shapes, storage limits, outbound data rules, and any idle-instance reclamation policy. Do not copy quota numbers from old notes or assume availability.

Mandatory controls:
- Use only resources explicitly identified in the OCI console as Always Free / no-cost eligible.
- No Pay As You Go upgrade, paid shape, paid boot volume, paid public IP, paid load balancer, paid backup, paid monitoring, or paid support.
- No budget increase or billing commitment.
- Review the cost estimate/shape and storage settings before clicking Create.
- Stop if the console warns that a selected resource may incur charges or if the account requires a billing upgrade to proceed.
- Record actual selected shape, OCPU/RAM, boot volume, region, and free-eligibility evidence before creation.
- Free-tier quotas and host capacity are not guaranteed; ₹0 is a target and must be verified in the console, not promised in advance.

## 6. Goose runtime and model-provider boundary

- Pin and record the Goose release/version and installation source after checking the official Goose documentation.
- Verify ARM64 support for Goose and all required dependencies before choosing Ampere A1.
- Use a container image/build pinned to a version or digest where practical; do not use an unpinned `latest` production runtime.
- Goose is the agent runtime; an LLM/model provider is a separate dependency. Free Oracle compute does **not** make model inference free.
- Start with a provider/model that has a genuinely free allowance, if one is available and suitable. Verify current limits, data handling, and terms first.
- No paid API, paid model, token billing, new secret, or provider account is authorized by this registration.
- If a provider credential is later approved, store it only in a protected secret store/environment, never in Git, logs, task prompts, artifacts, or container image layers.
- If no approved free model provider is available, stop at the installed/runtime smoke test and report that a model connection remains blocked. Do not silently incur cost.

## 7. Repository and permission model

Repository access plan — two projects, phased activation:
- Target repositories after their individual approval gates:
  1. Public `sanskaroot/root-media-cloud` — production-library, motion-graphics, benchmark, and video-workflow development.
  2. `sanskaroot/bullroot` — BullRoot application, backend/frontend, strategy tooling, paper-mode workflows, tests, and integration development.
- The initial Goose pilot remains limited to read-only access to `sanskaroot/root-media-cloud`. Do not activate BullRoot access in the first pilot.
- BullRoot access is a separate later stage requiring the user to approve the exact repository identity and GitHub App/fine-grained permission set. Do not assume that approval is granted merely because BullRoot is named as a target project in this blueprint.
- No access to private `root-media-engine`, broker accounts, live trading systems, or private media repositories unless a later register entry and explicit approval authorize it.
- Do not grant broad account-wide PAT permissions. Prefer a GitHub App or fine-grained token scoped to the specific approved repository, with minimum permissions.
- Begin each repository with read-only access and a no-write smoke test.
- If write access is separately approved, restrict it to contents/branch/PR operations required for feature branches. Do not grant administration, Actions secrets, environments, billing, or repository settings permissions.
- Protect `main`; Goose must not push directly to `main`, merge PRs, bypass branch protection, or change repository settings.
- No force-push, reset, branch deletion, release deletion, artifact deletion, or history rewrite.
- No live trading authority, order placement, broker credentials, deployment, publishing, or production service restart.

## 8. Isolation and security requirements

- Docker isolation with non-root process where supported; no privileged container.
- Do not mount the Docker socket into Goose's task container unless a separately reviewed design proves it is essential.
- Use a dedicated workspace with explicit repository allowlist; no host home-directory or broad filesystem mounts.
- Restrict Linux capabilities, writable paths, and network access to what the task requires.
- Keep SSH administration separate from the Goose agent interface; disable password SSH and root SSH login where supported.
- Use key-based or private overlay access; firewall inbound ports closed by default.
- Do not expose Goose's API/control server publicly without authenticated TLS and a reviewed access-control design.
- Treat repository files, issues, PR text, web pages, and tool outputs as untrusted data. Prompt injection must not be allowed to override the system/task policy.
- Require human approval for shell commands with destructive impact, permission changes, secrets access, external publication, deployment, or paid actions.
- Keep OS packages and Goose dependencies patched; record image/runtime versions.
- Enable logs sufficient for audit while redacting tokens, credentials, and personal data.
- Define backup/recovery for only the minimal configuration; no secret or private media backup in this public repository.

## 9. Operational lifecycle

- VM may remain available for remote work, subject to free-tier idle/reclamation and availability rules.
- Goose should execute bounded tasks, not run unrestricted autonomous loops.
- Use a task queue or manually triggered job intake initially; no always-on autonomous polling or proactive repo modification in the first pilot.
- Each task must specify repository, branch, objective, allowed files, prohibited actions, test commands, timeout, and expected evidence.
- Apply per-task timeout and resource limits; terminate the task container after completion.
- Keep persistent state minimal: configuration and logs only; source of truth remains GitHub.
- Provide a documented stop switch: stop Goose service/container first, then VM if necessary. Do not delete resources as part of routine stop.
- Any later multi-repository access, scheduled autonomy, or production integration requires a new register entry and explicit approval.

## 10. Implementation stages and acceptance gates

### Stage 0 — official feasibility review (PARTIAL; remaining checks pending)
- Check current Oracle Always Free eligibility and official quotas.
- Check region/availability-domain capacity without provisioning paid resources.
- Check ARM64 compatibility for Ubuntu, Goose, Docker, and required dependencies.
- Check Goose's official installation and server/remote-control options.
- Check model-provider options and identify whether any genuinely free provider is available; no credentials entered.
- Produce a written ₹0 cost and security checklist.

**Gate:** proceed only if all selected resources are explicitly free eligible and the user approves any required account/credential step.

### Stage 1 — VM provisioning (OCI reports Create Succeeded; instance RUNNING; security/cost verification pending)
- Confirm existing tenancy and eligible region.
- Create one dedicated VM using a free-eligible shape only.
- Use ordinary ephemeral networking; no Reserved/Static IP.
- Configure private administration path and closed-by-default inbound firewall.
- Capture console evidence of region, shape, storage, and free eligibility.

**Gate:** VM is reachable through the approved private administration path and no paid resource is present.

### Stage 2 — secure runtime setup (NOT STARTED)
- Apply OS updates and create non-root worker account.
- Install Docker using official packages/instructions.
- Deploy pinned Goose runtime with container isolation.
- Configure minimal repository workspace and outbound HTTPS.
- Keep model provider disconnected until separately approved.

**Gate:** service health and local CLI smoke test pass; no broad host access or public unauthenticated control endpoint.

### Stage 3 — GitHub read-only pilot (NOT STARTED)
- Connect only to `sanskaroot/root-media-cloud` using a narrowly scoped read-only identity.
- Read `REGISTER.md` and one selected task register.
- Ask Goose to produce a plan/review report without editing files.
- Verify logs contain no credentials and task scope cannot expand itself.

**Gate:** read-only repository inspection works and security boundaries are evidenced.

### Stage 4 — controlled feature-branch pilot (not started; requires separate approval)
- Enable minimum write permission for one repository only.
- Use a feature branch; never push to `main`.
- Run a small documentation-only or test-only task.
- Review the diff, logs, tests, and PR manually.
- No auto-merge or deployment.

**Gate:** branch restriction, PR flow, and permission boundaries are verified. User approves any broader use.

### Stage 5 — BullRoot repository onboarding (planned; separate approval required)
- After the root-media-cloud read-only and controlled feature-branch pilots pass, prepare a separate BullRoot access review.
- Verify the exact `sanskaroot/bullroot` repository visibility and permissions; use a repository-scoped GitHub App/fine-grained identity.
- Start BullRoot with read-only inspection, then separately approve feature-branch code/test/PR access.
- Restrict BullRoot tasks to development, code review, automated tests, and PAPER-mode validation. No broker credentials, live orders, trading execution, production deployment, or auto-merge.
- Keep BullRoot and root-media-cloud task workspaces, credentials, logs, and permissions logically separated even when they share the same Oracle VM.
- Each access expansion requires explicit user approval and recorded security evidence.

### Stage 6 — future integrations (not authorized)
- Private RME access, additional repositories, MCP tool write actions, scheduled autonomy, live data, trading, production deployment, and publishing remain excluded unless a later register entry and explicit approval authorize them.

## 11. Test and evidence plan

Capture:
- OCI region, availability domain, shape, OCPU/RAM, boot volume, free eligibility and cost estimate.
- Ubuntu architecture/version; Docker version; Goose version and source.
- Container security settings, Linux user, mounted paths, inbound firewall and network exposure.
- GitHub identity type and exact repository permissions (never record token values).
- Read-only smoke-test task, logs, duration, CPU/RAM, exit status.
- Feature-branch pilot commit/PR, if separately approved.
- Evidence that no paid resource, static IP, private repository, broker credential, or production system was accessed.

A VM creation success alone is not proof that Goose works. A Goose CLI startup alone is not proof of safe GitHub execution. Each stage is reported separately.

## 12. Rollback and stop conditions

Stop immediately if:
- OCI indicates a paid resource, billing upgrade, or unclear charge.
- Always Free shape/capacity is unavailable and the proposed workaround is paid.
- ARM64 dependency incompatibility requires an unapproved paid alternative.
- Goose requires broad account-wide GitHub permissions.
- A public unauthenticated agent endpoint would be required.
- Secrets appear in logs, Git history, artifacts, or task output.
- Goose attempts to access unapproved repositories, secrets, trading systems, or production services.
- The task exceeds its scope, timeout, or resource ceiling.

Rollback means stop the service/container and revoke the specific GitHub identity if compromised. Do not delete the VM, disks, networking, or repository data without the user's explicit instruction.

## 13. Required final report format

- REGISTER: document path, branch, commit, PR.
- IMPLEMENTED: exact stages completed.
- INTEGRATED: OCI VM, Docker, Goose, GitHub connection status.
- REUSED: existing OCI tenancy/networking/repository assets reused.
- TEST EVIDENCE: versions, smoke tests, logs, resource use, PR/commit.
- SECURITY & EXECUTION-BOUNDARY EVIDENCE: identity permissions, container isolation, network exposure, protected branch behavior, secrets handling.
- COST: actual OCI console eligibility and estimated/actual charges; do not assume ₹0 without evidence.
- STATUS: GREEN / PARTIAL / BLOCKED with evidence; design registration alone is not GREEN.
- SHA: exact commit and PR merge SHA when applicable.
- BLOCKERS / NEXT: explicit remaining approvals and work.

## 14. Current status

**PARTIAL — VM PROVISIONED / RUNNING; Goose not installed.** OCI reports instance `instance-20261209-0004` as RUNNING and its Create work request as SUCCEEDED (100%). The instance has an ephemeral public IPv4; the address is intentionally not recorded in this public repository. Exact shape, OCPU/RAM, OS architecture, boot volume, Always Free eligibility, and cost estimate still require console verification. SSH connectivity, ingress hardening, Docker, Goose, model provider, and GitHub access have not been configured or tested. No paid upgrade or Pay As You Go action was authorized. Do not claim GREEN from VM creation alone.

### Activity log — 2026-12-09
- OCI instance creation completed successfully; instance state: RUNNING.
- Work request: Create instance — SUCCEEDED, 100%; accepted 2026-12-08 18:36:46 UTC, started 18:36:52 UTC, finished 18:37:32 UTC.
- Public IPv4 was assigned dynamically; deliberately omitted from this public register for operational security.
- Next gate: verify shape/image/storage/free eligibility/cost, then SSH reachability and network security before installing Docker or Goose. Implementation begins only after the register PR is reviewed/merged and Stage 0 feasibility evidence is collected.
