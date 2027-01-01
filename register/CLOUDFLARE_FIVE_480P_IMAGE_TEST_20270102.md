# Cloudflare Workers AI — Five 480p Image Test (2027-01-02)

## Status
PLANNED — register-first record. No inference has run from this plan yet.

## Objective
Generate exactly five distinct, high-quality images using the existing Cloudflare Workers AI FLUX.1 Schnell credentials, then deliver 854x480 landscape derivatives and measure actual usage where the API exposes it.

## Locked execution boundary
- Provider/model: Cloudflare Workers AI `@cf/black-forest-labs/flux-1-schnell`.
- Exactly five inference requests; 4 steps each.
- Use existing GitHub Actions secrets `CLOUDFLARE_ACCOUNT_ID` and `CLOUDFLARE_API_TOKEN`; never print or expose secret values.
- No new credentials, paid provider, or alternative image model.
- Save original API images and 854x480 derivatives, prompt text, per-image metadata, and combined usage report to a dedicated GitHub Release.
- Never claim 480p inference pricing: the FLUX.1 Schnell API schema accepts only prompt and steps; it does not accept width/height. The API-generated image is post-processed to 854x480 (center-crop to 16:9, then resize). Post-processing does not reduce inference Neurons.
- Capture known usage response headers if present (including `cf-ai-neurons`); otherwise report header meter unavailable and clearly separate pricing-based estimates from measured usage.

## Five image prompts
1. Himalayan dawn: monumental snow peaks, tiny lone mountaineer, dramatic cloud sea, warm sunrise rim light, ultra-realistic cinematic landscape photography, 35mm documentary look, rich natural detail, 16:9 composition, no text, no logo, no watermark.
2. Monsoon megacity: elevated cinematic view of a modern Indian city at blue hour in heavy monsoon rain, glowing traffic trails reflected on wet streets, dramatic storm clouds, photorealistic architectural editorial photography, layered depth, 16:9 composition, no text, no logos, no watermark.
3. Ancient stepwell: immense ornate Indian stone stepwell descending into still water, a single shaft of golden sunlight cutting through atmospheric dust, exquisite carved geometry, cinematic architectural photography, photorealistic stone textures, 16:9 composition, no text, no logos, no watermark.
4. Ringed planet: solitary astronaut standing on a rugged alien ridge looking toward a colossal ringed planet and luminous nebula, scientifically grounded cinematic science-fiction concept art, spectacular scale, intricate surface detail, 16:9 composition, no text, no logos, no watermark.
5. Mangrove tiger: majestic Bengal tiger moving through a misty Sundarbans mangrove channel at golden hour, water reflections, natural wildlife documentary photography, lifelike fur and anatomy, telephoto lens, 16:9 composition, no text, no logos, no watermark.

## Cost research baseline
Official Cloudflare pricing lists FLUX.1 Schnell at 4.80 Neurons per 512x512 tile and 9.60 Neurons per step. The model API schema does not expose output dimensions. For a 1024x1024 API image (four 512x512 tiles) at four steps, a conservative tile-by-step interpretation is:
4 tiles × (4.80 + 9.60 × 4) = 172.8 Neurons per image.
Five images = 864 Neurons, or 8.64% of a 10,000-Neuron daily free allocation, if this interpretation applies. This is a pricing estimate, not a measured account meter; the workflow must record response usage headers if available and must not infer a measured total from output dimensions.

## Verification required
- Exactly five successful Cloudflare API responses.
- Verify original image format and dimensions.
- Verify each derivative is exactly 854x480.
- Record each image's bytes and SHA-256.
- Record any returned Neuron usage header per request and total it only when present.
- Release asset inventory and workflow run URL.
- Update this register with final status, evidence, release links, and any usage-measurement limitation.
