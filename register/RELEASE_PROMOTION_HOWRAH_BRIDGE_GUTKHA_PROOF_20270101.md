# Release promotion: Blender proof artifact → GitHub Release — 2027-01-01

## User instruction
Move the existing Howrah Bridge + Gutkha Blender proof from GitHub Actions Artifacts into a permanent GitHub Release. **Strict order:** download the exact artifact; create/upload the Release asset; verify the Release asset exists and its byte size and SHA-256 match the downloaded ZIP; only then delete the exact Actions artifact. If any step or verification fails, stop and preserve the artifact.

## Target identity (locked)
- Repository: `sanskaroot/root-media-cloud`
- Source workflow run: `53076196544`
- Source artifact ID: `18374744897`
- Source artifact name: `howrah-bridge-gutka-blender-proof`
- Source artifact size: `7,525,684` bytes
- Source artifact digest reported by GitHub: `sha256:b92ecb98fd9b54a3b50a00bcabc6c926d59995b905954ad638647b4a324ddd75`
- Release tag: `howrah-bridge-gutka-proof-20270101`
- Release asset: `howrah-bridge-gutka-blender-proof.zip`
- The artifact expires 2027-01-08. This is a proof bundle, not the final 1080×1920/30fps episode.

## IMPLEMENTED — guarded promotion workflow
- File: `.github/workflows/promote-howrah-bridge-gutkha-proof.yml`
- Commit: `8ad23ae762b8128c809e910f648585b7255dd884`
- Readback blob SHA: `ac26379e74a6086d9190860f89d7b88901a8acc9`
- GitHub workflow ID: `476354181`; state: `active`; GitHub API recognizes the workflow.
- Trigger: manual `workflow_dispatch` only. It has not been dispatched.
- Permissions: `actions: write`, `contents: write`; uses the workflow's `GITHUB_TOKEN`, no external credentials or secrets.
- Target run, artifact ID/name/size/digest, Release tag and asset name are hardcoded. No arbitrary target inputs.
- Steps: verify exact artifact metadata; download ZIP; verify size and source digest; create Release if missing or upload asset without clobbering; read back Release asset and size; independently download Release asset and compare SHA-256; re-check exact artifact identity; delete only artifact ID `18374744897`; verify its endpoint returns 404.
- Fail-closed sequencing: deletion is in the final step and cannot run unless all prior Release verification steps succeed.

## TEST EVIDENCE
- Registration file was committed before workflow implementation.
- Workflow file was fetched back from GitHub and its blob SHA recorded above.
- GitHub REST workflow lookup confirms ID `476354181`, state `active`.
- The workflow has not run yet. No Release asset has been created/uploaded by this workflow, no Release checksum has been verified, and no Actions artifact has been deleted.

## SECURITY & EXECUTION-BOUNDARY
- Only one fixed artifact ID can be deleted after Release asset verification.
- No render, TTS, model download, cloud GPU, paid service, secret creation, YouTube upload, unrelated Release or artifact cleanup.
- Preserve the four proof MP4s inside the ZIP. This is proof-only, not the final episode.

## REUSED
- Existing artifact from run `53076196544`; no media regenerated.
- Existing GitHub Actions workflow token only.

## BLOCKER
- The connected GitHub toolset exposes repository read/write and artifact download, but does not expose workflow dispatch, Release binary upload, or Actions artifact DELETE. The safe workflow is committed and active, but needs a manual dispatch through GitHub Actions to execute. The paired desktop device was last reported offline.
- Until the workflow run passes and the Release asset is independently verified, keep artifact `18374744897` untouched.

## STATUS
- Workflow implementation: GREEN (commit + GitHub workflow readback verified).
- Promotion and artifact deletion: BLOCKED / NOT RUN.
- Release URL / asset ID: not yet available.
- Artifact `18374744897`: PRESERVED.
