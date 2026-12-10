# Goose 10s Vertical Slice — Context Reduction Register

**Date:** 2026-12-10  
**Branch:** `feat/goose-10s-hyperframes-vertical-slice`  
**Related PR:** #63  
**Scope:** Retry the already-registered synthetic 10-second HyperFrames scene with a smaller Goose prompt/reference budget after the prior Groq request failed with HTTP 429 TPM.

## Change
- Keep the existing fixed task, one-file create-once writer, deterministic validator, isolated extension container, and trusted render/QC stages.
- Reduce Goose context from six reference reads to only the task plus one concise master-plan excerpt.
- Remove schema and benchmark reference reads because the fixed source validator and trusted runner already enforce the relevant technical contract.
- Keep the source limit at 12,000 UTF-8 bytes and retain the exact same scene/content and security constraints.
- Keep the existing provider and token limits. Authorize exactly one new push-trigger marker for this materially reduced context; this is a single controlled execution attempt, not an automatic retry loop. Stop on any provider rate-limit or malformed tool-call failure. No paid services.

## Security and execution boundaries
- Goose remains without shell, arbitrary filesystem, network, Git, GitHub token, or secret access.
- The host-side loopback proxy remains the only provider credential boundary; Goose receives only the dummy proxy token.
- The worker can create exactly one fixed HTML file once; no overwrite or additional write path.
- No private assets, real voice, external URLs, publishing, deployment, or changes to private RME/BullRoot.

## Verification
- PR preflight and actionlint must pass on the exact resulting head.
- The actual Goose run must show its completion marker and pass the deterministic scene validator.
- HyperFrames lint/render, FFmpeg encode, ffprobe QC, sampled-frame motion, and black-frame checks remain separate acceptance gates.
- A successful PR preflight is not Goose execution evidence; Goose completion is not MP4/QC evidence.

## Rollback
Revert only the task/worker context-reduction commits on this feature branch. Do not reset or force-push. Preserve prior branch history and PR #63.

## Approval boundaries
No merge to main, paid provider, billing, new credential, public publishing, or destructive Git action is authorized by this registration.


## One-time execution trigger — 2026-12-10
- The four earlier marker paths have already been consumed and must not be edited or reused.
- Exactly one new marker path, `dispatch-vertical-slice-retry-05.once`, is authorized solely to execute the context-reduced task once.
- The workflow must retain exact branch, exact path, exact commit-message marker, test-only PR behavior, and least-privilege permissions.
- If this attempt fails, stop and report the provider/tool error; do not create another marker without a new user decision.
