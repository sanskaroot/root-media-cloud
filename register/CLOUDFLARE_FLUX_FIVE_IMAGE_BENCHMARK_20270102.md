# Cloudflare Workers AI — Five Image Benchmark (2027-01-02)

## Status
PARTIAL — register-first plan. No inference has run yet.

## Objective
Generate five distinct, high-quality test images using the already configured GitHub Actions secrets `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN`, via Cloudflare Workers AI model `@cf/black-forest-labs/flux-1-schnell`. Use four inference steps per image, validate every returned image, preserve prompts and metadata, and publish outputs to a dedicated GitHub Release.

## Prompt set
1. Cinematic deep-ocean research station at blue hour, bioluminescent marine life, realistic documentary photography.
2. Futuristic Indian megacity rooftop during monsoon, electric mobility and illuminated skyline, premium cinematic realism.
3. Ancient library hidden inside a colossal tree, warm shafts of sunlight, intricate natural architecture, photorealistic fantasy editorial.
4. Astronaut standing beside a weathered lunar lander, Earth rising over the horizon, scientifically grounded cinematic photography.
5. Macro photograph of a hummingbird hovering beside a vivid flower after rain, intricate feather detail, natural bokeh.

All prompts prohibit text, logos and watermarks. These are benchmark prompts, not production-video assets.

## Locked execution
- Provider/model: Cloudflare Workers AI / `@cf/black-forest-labs/flux-1-schnell`.
- Inference steps: 4 per image.
- Batch size: exactly 5 requests, one per prompt.
- Secrets: read only from GitHub Actions secret context; never print values.
- Output: five images, five prompt text files, aggregate JSON metadata, per-image hashes and any usage/billing fields returned by API; publish to a dedicated Release.
- Validation: base64 integrity, PNG/JPEG signature, Pillow decode/verify, dimensions, format, bytes and SHA-256.
- No new credentials, paid services, or changes to existing single-image test.

## Cost measurement plan
Capture any usage/Neuron/billing metadata returned by the API response. If the response omits it, mark actual usage as unavailable and calculate a clearly labelled estimate from the official Cloudflare pricing table using the returned image dimensions and steps. Do not infer actual account-meter usage from estimates.

## Evidence
Pending workflow execution and Release verification.
