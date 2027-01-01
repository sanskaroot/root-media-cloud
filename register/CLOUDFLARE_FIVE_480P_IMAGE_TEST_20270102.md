# Cloudflare Workers AI — Five 480p Image Test (2027-01-02)

## Status
PARTIAL — workflow dispatched and inference job is running; no finished images or usage total verified yet.

## Register-first plan
Planning record was committed first on branch `feat/cloudflare-five-480p-image-test-20270102`:
- Plan commit: `1c132c317faedf80435b3ba2237c3b60af23f1cf`

## Implementation
- Workflow: `.github/workflows/cloudflare-five-480p-image-test.yml`
- Workflow commit: `96aef9b6fb0ea69fcfc689402403887f1e28f121`
- Model: `@cf/black-forest-labs/flux-1-schnell`
- Five different cinematic prompts, four steps each.
- Existing GitHub secrets only; secret values are never printed.
- Each original API image is verified, center-cropped to 16:9 and resized to 854x480 JPEG.
- Original images, 480p derivatives, prompts and usage report are intended for Release `cloudflare-five-480p-test-20270102`.

## Execution evidence
- Workflow run: https://github.com/sanskaroot/root-media-cloud/actions/runs/53191744548
- Run ID: `53191744548`
- Job ID: `164718481356`
- Latest observed state: `in_progress`; dependency install succeeded; generation step still running.
- No Release or five-image output verification yet.

## Important size and billing clarification
Cloudflare's official FLUX.1 Schnell API schema exposes `prompt` and `steps`, not `width`/`height`. Therefore 854x480 is a post-inference derivative; resizing does not reduce the model inference Neurons.

Official pricing page (updated 2026-12-23): https://developers.cloudflare.com/workers-ai/platform/pricing/
- 10,000 Neurons/day free allocation; resets at 00:00 UTC.
- FLUX.1 Schnell listed at 4.80 Neurons per 512x512 tile and 9.60 Neurons per step.
- Pricing estimate for the API's 1024x1024 output (4 tiles), four steps: 172.8 Neurons/image under the tile-by-step interpretation; five images = 864 Neurons, 8.64% of daily free allocation.
- This is a pricing estimate, not a measured meter total. Workflow records usage-related response headers/body fields if present. If Cloudflare does not return a usable usage field, the Cloudflare dashboard remains necessary for account-level measurement.

## Security / execution boundary
- No credentials printed or copied into repository.
- No new provider, model, API key or paid service introduced.
- Five API calls only; post-processing is local CPU/Pillow.
- No claim of completed generation until workflow and Release verification pass.

## Next verification
Check run `53191744548`, confirm exactly five original images and five 854x480 derivatives, inspect usage report and Release inventory, then update this register with final usage and SHA evidence.
