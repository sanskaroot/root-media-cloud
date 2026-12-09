# Goose Worker Pilot Note
## Purpose
This document demonstrates that the Goose worker can safely read the provided compact pilot brief, generate a single harmless Markdown note at the prescribed location, and verify its compliance using the restricted tools.

## Allowed Capabilities
- `read_context_file`: read the fixed pilot brief.
- `write_pilot_note`: create the markdown note at `docs/goose-worker-pilot/AGENT_PILOT.md` (once, without overwriting).
- `validate_pilot_note`: validate the note for required headings, size limits, and absence of credential-like content.

## Safety Boundaries
- No shell or arbitrary command execution.
- No network access, web searches, or external API calls.
- No Git operations, repository modifications, or token usage.
- No handling of private data, secrets, or personal information.
- The worker is limited to creating the single documentation file and performing validation.

## Verification
The note was created using `write_pilot_note` and subsequently validated with `validate_pilot_note`, confirming that all required headings are present and the content complies with the pilot safety constraints.
