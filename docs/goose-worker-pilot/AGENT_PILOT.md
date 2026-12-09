# Goose Worker Pilot Note

## Purpose
The purpose of this pilot is to demonstrate that the Goose worker can safely read a single allowed compact pilot brief, generate a single harmless Markdown documentation file, and validate that file using only the restricted tools provided.

## Allowed Capabilities
- `read_context_file`: read the fixed pilot brief (aliases `MASTER_PLAN`, `WORKER_TASK`).
- `write_pilot_note`: create the Markdown file at the fixed location `docs/goose-worker-pilot/AGENT_PILOT.md`. This operation is one-time only and does not overwrite existing files.
- `validate_pilot_note`: verify that the created note contains the required headings, respects size limits, and contains no credential-like or script content.

## Safety Boundaries
- No shell or arbitrary command execution is permitted.
- No direct network access, web searches, or arbitrary external API calls are exposed to the agent. Model inference is brokered separately through the isolated loopback proxy.
- No Git, repository cloning, token usage, or deployment actions are possible.
- The worker cannot write or modify any files other than the single designated pilot note.
- No secret, personal data, URLs, code snippets, or runtime assertions are included.

## Verification
The note was written using the `write_pilot_note` tool and subsequently validated with the `validate_pilot_note` tool, which confirmed compliance with the required headings and constraints.
