# Cloudflare Workers AI — single-image smoke test (2027-01-02)

## Scope and authorization
User explicitly requested a one-image Cloudflare image-generation test while the existing "Why Are Big Companies Printing Everything Again?" motion render continues independently.

Confirmed GitHub Actions secret names (names only; secret values are not readable or copied):
- `CLOUDFLARE_ACCOUNT_ID`
- `CLOUDFLARE_API_TOKEN`

## Execution boundary
- One image only; smoke test, not production pipeline integration.
- Use GitHub Actions and the two pre-existing repository secrets only.
- Never print, echo, upload, or log either secret value.
- Do not add secrets, change billing, enable paid services, or modify the existing SD Turbo pipeline.
- Keep the current motion-render workflow untouched.
- Publish the generated test image and non-sensitive response metadata only if the inference call succeeds.
- Cloudflare model ID and request schema must be confirmed against current official documentation before implementation.
- No automatic fallback to another provider/model.

## Acceptance
- Workflow syntax validated.
- Cloudflare API call uses the documented Workers AI endpoint and a documented image model.
- Exactly one generated image returned and validated as a non-empty image file.
- No secret value appears in logs or artifacts.
- Record workflow run URL, model ID, image dimensions, output SHA-256 and status.
- Mark GREEN only after successful inference and image validation; otherwise PARTIAL/BLOCKED with exact evidence.

## Implementation
- Added isolated workflow: `.github/workflows/cloudflare-single-image-test.yml`.
- Model: `@cf/black-forest-labs/flux-1-schnell`; official model-specific REST endpoint; one request, 4 steps.
- Prompt: cinematic financial-document archive / digital resilience test image.
- Secrets are read only from GitHub Actions secret context and injected as process environment variables. They are never echoed or included in artifacts.
- Output is signature-checked as PNG/JPEG, decoded and verified with Pillow; metadata records model, dimensions, format, byte count and SHA-256.
- Successful output is published to Release tag `cloudflare-single-image-test-20270102`.
- Workflow is triggered by this register update on main or manually via workflow_dispatch.

## Cost guard
Cloudflare's published pricing states Workers AI includes 10,000 Neurons/day on Free; usage beyond that requires Workers Paid and is priced per model. FLUX.1 Schnell is listed at $0.0000528 per 512x512 tile and $0.0001056 per step. This smoke test is capped at one inference request and 4 steps; actual account plan/free-quota status is not readable from this repository integration. Stop on any billing/plan-required error; no retries or fallback. Source: https://developers.cloudflare.com/workers-ai/platform/pricing/

## Status
Implementation committed; workflow run evidence and generated image are pending. Do not mark GREEN until the single inference, image validation and Release publication succeed.

## First execution and correction
- Run: https://github.com/sanskaroot/root-media-cloud/actions/runs/53189298351
- Cloudflare request reached the response-decoding/image-save stage; no HTTP/API error was returned. The job then failed because the runner did not have Pillow installed (`ModuleNotFoundError: No module named 'PIL'`). No Release asset was published.
- Corrected the workflow by pinning Python 3.11 and installing Pillow 11.1.0 before the single image request. HTTP error logging was also changed to emit only structured Cloudflare error code/message fields, never raw response bodies.
- One controlled retry is required because the first runner's temporary output was discarded after job failure. The retry remains capped at one request and four steps; no further automatic retries or fallback.

- Retry workflow fix commit: `30a832f09a76c93be49bcda15aafbb80ba0c757f`.
- The updated workflow is active, but the subsequent register push did not create a new run in GitHub Actions. Manual dispatch is therefore required for the single controlled retry.
- Manual run page: https://github.com/sanskaroot/root-media-cloud/actions/workflows/cloudflare-single-image-test.yml


## Retry correction — 2027-01-02

- Initial run failed after the Python/Pillow dependency was installed: the HTTP error handler contained literal escaped newline characters and caused a Python SyntaxError before the Cloudflare request.
- Corrected the handler to suppress response bodies and report only the HTTP status code, avoiding accidental diagnostic disclosure.
- Added the workflow file itself to the push path filter so a workflow correction triggers a fresh smoke-test run.
- Correction commit: 616709b0035a9bd443817ec1488e83d26e0bc968.
- Secret values are not readable through the connected GitHub interface. The prior runner log showed both secret environment variables masked; the workflow's non-empty checks passed before the syntax error, but this is not a verification of token permissions or Cloudflare account entitlement.
- Pending: one fresh Cloudflare inference, image validation, and Release publication.
