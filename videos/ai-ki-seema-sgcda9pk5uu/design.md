# Design & Asset Specification — AI की सीमा

- Canvas: 9:16 vertical; final master 1080×1920 at 30 fps.
- Cloudflare first-batch delivery: retain original model response plus 480×854 JPEG derivative. Derivative sizing is post-inference and does not reduce inference usage.
- Provider/model: Cloudflare Workers AI, `@cf/black-forest-labs/flux-1-schnell`, 4 steps.
- Batch: exactly 5 images, sequential requests, no automatic retries.
- Image treatment: crop to 9:16, resize to 480×854, JPEG quality 92. Preserve originals.
- Image validation: magic bytes, Pillow verify/decode, exact derivative dimensions, non-zero size, SHA-256.
- Do not log credentials, account IDs, authorization headers, or raw provider error bodies.
- Stop on HTTP 401/403/429, quota, plan, billing, or provider errors; no paid upgrade or billing change.
- Rights status: pending review; generated assets are not automatically cleared for commercial redistribution. Mark commercial use and redistribution false until rights review.
- Release: `ai-ki-seema-sgcda9pk5uu-assets-v1`.
- Registry token IDs are stable internal asset identifiers; they are not Cloudflare API tokens or credentials.
