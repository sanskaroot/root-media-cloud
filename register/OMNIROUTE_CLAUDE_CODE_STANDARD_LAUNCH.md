# OmniRoute → Claude Code CLI — Standard Launch Procedure

**Status:** REGISTERED; live Gemini smoke test passed; interactive session launch opened; long-running interactive conversation not independently verified  
**Date:** 2026-12-18  
**Repository:** `sanskaroot/root-media-cloud`  
**Branch:** `register/omniroute-claude-code-launch-standard-20261218`  
**Base commit:** `147f9afa4d2dbaeec6287721801d55fdf459fd3d`  
**Purpose:** Preserve the exact Windows launch path that successfully routed Claude Code CLI through the user's existing local OmniRoute gateway.

## User decision

The user explicitly requested that this working method be saved in Root Media Cloud and used as the default method in future sessions. Do not substitute Kaggle, browser login, direct Anthropic login, or another provider route when the requested workflow is OmniRoute → Claude Code CLI.

## Verified machine and gateway details

- Windows paired laptop; OmniRoute v3.8.54 installed at the npm global shim:
  `%APPDATA%\npm\omniroute.cmd`
- Local gateway port: `20128`
- Dashboard: `http://127.0.0.1:20128/dashboard`
- OpenAI-compatible API base shown by OmniRoute: `http://localhost:20128/v1`
- Selected working model ID: `gemini/gemini-3.1-flash-lite`
- OmniRoute dashboard and server were observed running; dashboard loaded in the browser.
- `omniroute models` listed `gemini/gemini-3.1-flash-lite`.
- Default `claude-opus-5` attempt returned HTTP 400: model not enabled or quota insufficient. Do not assume the default Opus alias works.

## Standard Windows launch

Run from PowerShell or CMD, using the installed npm shim path (avoid relying on PATH if the command is not resolved):

```powershell
& "$env:APPDATA\npm\omniroute.cmd" launch --port 20128 --model gemini/gemini-3.1-flash-lite
```

If OmniRoute is not already running, start its server using the installed CLI:

```powershell
& "$env:APPDATA\npm\omniroute.cmd"
```

Wait for the terminal to report **OmniRoute is running** and the dashboard/API addresses. Then open:

```text
http://127.0.0.1:20128/dashboard
```

Do not treat a 404 from the bare root URL `http://127.0.0.1:20128/` as proof the service is down; the dashboard route is `/dashboard`.

## Verified smoke test

The following non-interactive CLI invocation returned exit code 0 and the exact expected response `OMNIROUTE_GEMINI_OK`:

```powershell
& "$env:APPDATA\npm\omniroute.cmd" launch --port 20128 --model gemini/gemini-3.1-flash-lite -p "Reply exactly: OMNIROUTE_GEMINI_OK" --output-format text
```

A second live request returned `नमस्ते!` with exit code 0. This confirms a real model response through OmniRoute, not merely installation or dashboard availability.

An interactive terminal was also opened with the standard `launch` command. A persistent interactive conversation was not separately verified in this run, so do not overstate that test.

## Known warnings / limitations

- The successful request emitted `[claude-code:unrecognized_model]` for the Gemini model even though the response returned successfully. Record this warning; do not hide it or claim it is resolved.
- The default `claude-opus-5` model was unavailable or out of quota during this test. Use the explicitly listed Gemini model ID above unless a fresh model-list check proves another route works.
- Startup took approximately 48.5 seconds on this run; allow time for initialization.
- OmniRoute printed a warning that `REQUIRE_API_KEY` in the package-level `.env` is ignored when the user-level `%USERPROFILE%\.omniroute\.env` sets it first. Do not edit either env file as part of routine launch.
- Do not switch to `/login` for direct Anthropic authentication when the intent is to use OmniRoute routing.

## Security and operating rules

- Preserve existing OmniRoute configuration, provider credentials, model aliases, quota/failover settings, and environment files.
- Never read out, copy, commit, screenshot, or log API-key/token values. Never place secrets in this public repository.
- Do not install/reinstall OmniRoute, rotate keys, edit environment variables, change billing, or add paid services without separate explicit authorization.
- Keep the route local: `127.0.0.1:20128`; do not expose the gateway publicly.
- If startup fails: inspect process/port and recent application logs; use the existing installed CLI; avoid destructive cleanup or configuration rewrites.
- Use this OmniRoute → Claude Code route as the user's default coding CLI workflow for Root Media Cloud tasks. Keep the separate direct-provider method as a manual fallback only, not an automatic replacement.

## Evidence classification

- **IMPLEMENTED:** No repository runtime implementation; this is an operational runbook registration.
- **REUSED:** Existing OmniRoute v3.8.54 installation, existing user configuration, existing Gemini provider/model.
- **TEST EVIDENCE:** Dashboard loaded; model list contained Gemini ID; exact smoke test returned `OMNIROUTE_GEMINI_OK` (exit 0); second request returned `नमस्ते!` (exit 0).
- **PARTIAL:** Interactive terminal launch opened, but a sustained interactive chat turn was not separately evidenced.
- **SECURITY & EXECUTION-BOUNDARY EVIDENCE:** No API keys exposed; no configuration changes, new installs, paid services, billing, or public gateway exposure.
- **BLOCKERS:** Resolve or investigate the non-fatal `unrecognized_model` warning only if it begins affecting real interactive work. Do not change the known-good route preemptively.

## Acceptance / future reuse

1. Start OmniRoute and wait for the explicit running message.
2. Open the dashboard at `/dashboard`.
3. Launch Claude Code through the command above with the explicit Gemini model ID.
4. Run a harmless prompt and require a real model response before starting repository work.
5. If the smoke test fails, stop and report the exact error; do not silently switch providers or modify credentials.
6. For any Root Media Cloud repository task, preserve the user's register-first workflow before code changes.

**Status:** REGISTERED; Gemini route live-smoke-tested PASS; interactive session PARTIAL due to warning and lack of a sustained interactive-turn capture.
