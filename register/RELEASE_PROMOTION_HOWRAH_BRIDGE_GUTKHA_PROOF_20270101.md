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
- Proposed Release tag: `howrah-bridge-gutka-proof-20270101`
- Proposed Release asset: `howrah-bridge-gutka-blender-proof.zip`
- The artifact expires 2027-01-08. This is a proof bundle, not the final 1080×1920/30fps episode.

## Implementation route
- Use a manual-only GitHub Actions workflow with narrowly scoped `actions: write` and `contents: write` permissions.
- Workflow must target only the fixed repository, run ID, artifact ID and artifact name above. No arbitrary IDs, tags or filenames supplied by dispatch inputs.
- Download the artifact ZIP and calculate SHA-256 and byte size.
- Create the Release if the exact tag does not already exist; if it exists, do not overwrite an unrelated asset. Upload the exact ZIP asset.
- Read back the Release asset through GitHub API and verify exact name, size and digest (where GitHub exposes it). Independently download the Release asset and recompute SHA-256 for byte-for-byte verification.
- **Only after all checks pass**, call the GitHub Actions artifact DELETE endpoint for artifact ID `18374744897`.
- Re-list the artifact endpoint and verify that ID is absent. If Release upload or verification fails, do not delete.
- Do not delete any other artifact, Release, asset, source file, workflow, branch or Git history. Do not trigger a render or regenerate media.
- Preserve the current four proof MP4s inside the ZIP. Do not claim the proof is the final episode or a final-quality 1080×1920/30fps render.

## Acceptance and report gates
1. This registration commit precedes workflow implementation.
2. Inspect the workflow source and verify manual-only trigger, exact hardcoded target IDs, least-privilege token permissions, fail-closed sequencing and no secrets.
3. Run the workflow manually only after implementation is reviewed.
4. Confirm Release URL, asset ID, size and SHA-256.
5. Confirm source artifact ID `18374744897` is absent only after Release asset verification.
6. Report IMPLEMENTED / INTEGRATED / REUSED / TEST EVIDENCE / SECURITY & EXECUTION-BOUNDARY / SHA / BLOCKERS.

## Current status at registration
- Existing artifact is still present and must be preserved until the ordered promotion succeeds.
- The connected GitHub tools currently expose artifact download and repository-file writes, but no direct Release binary upload or Actions artifact DELETE operation. A repository-owned manual GitHub Actions workflow is the planned execution route.
- No Release has yet been created, no asset uploaded, and no artifact deleted.
- Status: REGISTERED; implementation pending.
