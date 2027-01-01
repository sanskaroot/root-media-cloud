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
