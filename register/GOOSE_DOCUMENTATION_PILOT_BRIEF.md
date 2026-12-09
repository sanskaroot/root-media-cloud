# Goose Documentation Pilot — Compact Context Brief

## Project
Repository of record: `sanskaroot/root-media-cloud` (public). This is a bounded security pilot for the Goose coding worker, not a production feature or video render.

## Pilot objective
Demonstrate that Goose can use only three purpose-built MCP tools to read this brief, create one harmless Markdown note at the fixed path `docs/goose-worker-pilot/AGENT_PILOT.md`, and validate that note.

## Available capabilities
- `read_context_file`: read this one fixed brief only.
- `write_pilot_note`: create the one fixed Markdown file once; never overwrite.
- `validate_pilot_note`: check required headings, size and basic credential/script patterns.

## Forbidden capabilities
No shell, arbitrary commands, subprocess, network, browser, filesystem paths beyond the fixed tools, Git, GitHub API, GitHub token, private repositories, account access, deployment, publishing, or auto-merge. The Goose process receives only a dummy proxy token; the real Groq key is held by a separate loopback proxy and is never part of this context.

## Required note headings
1. `# Goose Worker Pilot Note`
2. `## Purpose`
3. `## Allowed Capabilities`
4. `## Safety Boundaries`
5. `## Verification`

## Acceptance
Use factual statements only. Do not claim a capability or runtime result that the three tools do not prove. Do not include secrets, personal data, URLs, code or shell commands. Call validation after writing; report `GOOSE_PILOT_COMPLETE` only if validation succeeds.

## Governance
The full production blueprint and worker task register remain the human source of truth in Git. They are intentionally not loaded wholesale into this small pilot context to respect MCP and provider token budgets. Production House implementation begins only after this pilot's artifact and security evidence are reviewed.
