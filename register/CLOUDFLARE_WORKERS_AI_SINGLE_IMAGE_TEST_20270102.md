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


## Successful inference evidence and usage estimate — 2027-01-02

- Successful workflow run: https://github.com/sanskaroot/root-media-cloud/actions/runs/53189788174
- Job ID: `164712258588`; the job log confirms the Cloudflare call returned an image and the release upload completed.
- Exact API route: `POST https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/@cf/black-forest-labs/flux-1-schnell`.
- Request body: `{"prompt":"[prompt stored in output/prompt.txt]","steps":4}`; one inference request, no retry/fallback in the successful run.
- Prompt purpose: cinematic editorial image of a financial-institution archive desk, printed bank statement/property folder, blurred server room, paper-vs-digital resilience, no readable text/logos/watermark.
- Secret handling: existing `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN` were masked in runner logs; values were not written to metadata or artifacts.
- Runner evidence: returned JPEG, 1024×1024, 608,662 bytes as reported by the inference job; Pillow verification passed; image was uploaded to the Release.
- Run log's generated-file SHA-256: `97153b3d702b44dfcd14e515b22c5fc3b694eec470ea548f63e088a94312f419`.
- Release asset: https://github.com/sanskaroot/root-media-cloud/releases/download/cloudflare-single-image-test-20270102/cloudflare-flux-1-schnell-test.jpg
- Release page: https://github.com/sanskaroot/root-media-cloud/releases/tag/cloudflare-single-image-test-20270102
- IMPORTANT integrity follow-up: the inference log reports 608,662 bytes and SHA-256 above, while the GitHub Release API currently reports 490,686 bytes and a different asset digest. This discrepancy is not reconciled yet. Treat the generated image and release upload as successful, but do not claim the Release binary is byte-identical to the runner output until re-downloaded and hashed.
- Image file and metadata are stored in the Release. The generated image is a standalone test asset, not yet wired into the production motion pipeline.

## Cloudflare Workers AI usage accounting (estimate, not account-meter proof)

- Cloudflare calls its compute unit a **Neuron**, not an image token. The 10,000 daily free allocation is shared across Workers AI models and resets at 00:00 UTC. Free-plan requests stop when the daily allocation is exceeded; Paid usage above the allocation is listed at $0.011 per 1,000 Neurons.
- Official pricing source (checked 2027-01-02): https://developers.cloudflare.com/workers-ai/platform/pricing/
- Official FLUX.1 Schnell pricing row: 4.80 Neurons per 512×512 tile plus 9.60 Neurons per step.
- This test returned a 1024×1024 image (four 512×512 tiles) with 4 steps. Applying the published unit rates as 4 tiles × 4.80 + 4 steps × 9.60 gives an estimated **57.6 Neurons**.
- Estimated share of the 10,000-Neuron daily free allowance: **0.576%**. Theoretical capacity at the same resolution/steps: **173 images/day** (10,000 ÷ 57.6, rounded down), assuming no other Workers AI usage and no separate account/model rate limits.
- Estimated equivalent usage value: **$0.0006336** at the published $0.011/1,000-Neuron rate; on Workers Free, usage within the daily free allowance is $0.
- Actual per-request Neuron usage was NOT captured in the successful workflow metadata/log output, and the Cloudflare account dashboard usage is not accessible through this GitHub connection. Therefore 57.6 Neurons and 173 images/day are pricing-based estimates, not a measured billing record or guaranteed daily quota. Other Workers AI use consumes the same daily allowance.
- Do not interpret Neurons as LLM prompt/output tokens. No 10,000-token budget was consumed by this image request.
- Next instrumentation improvement: if the Cloudflare inference response exposes a usage/Neuron field, persist that numeric field in metadata; otherwise compare the account dashboard before/after one isolated request. Also re-download the Release image and verify the size/SHA discrepancy.

## Final smoke-test status

- Inference and Release publication: GREEN based on run/job log evidence.
- Account usage metering: PARTIAL; exact per-request Neurons not captured.
- Release binary integrity match: PARTIAL; runner-vs-Release byte count and digest discrepancy requires investigation.
