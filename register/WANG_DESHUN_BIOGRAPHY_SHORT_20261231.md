# Wang Deshun Biography Short — Production Registration

**Date:** 2026-12-31  
**Repository:** `sanskaroot/root-media-cloud`  
**Status:** PARTIAL — storyboard, narration builder, motion engine and manual preview workflow committed; render pending

## User brief
Create an original Hindi motivational biography Short based on the user-provided transcript about Wang Deshun. The source reference is YouTube Short `j1LEty8n1ng`. Recreate the story and emotional arc, not the source video's exact edit, footage, graphics, or narration.

## Creative direction
- Core message: **सफलता की कोई उम्र नहीं होती।**
- Arc: early hardship and bus-conductor work → English learning at 44 → fitness at 50 → new skills and runway/modeling milestones → aviation ambition → closing challenge to viewers.
- Use an original scene composition for every narration sentence/key beat; no repeated card template.
- Hindi narration, energetic but credible motivational documentary tone.
- Portrait Short, target 720x1280 at 30 fps, H.264/yuv420p, AAC; final duration determined by narration and pacing.
- Every spoken sentence gets a distinct bespoke scene; animate the exact spoken key words (not just sentence-level cards) using faster-whisper word timestamps. Hindi words must animate as whole tokens/phrases so matras never split.
- Motion design must be sentence- and word-led: word reveals, kinetic emphasis, timeline counters, parallax on authentic stills, and meaningful scene transitions. Keep continuous background/foreground/text motion; change visual beat at least every 2–4 seconds and never allow a static frame run above 4 seconds.
- Prioritize authentic Wang Deshun photos/video clips. Download only assets with a verifiable reuse license or written permission; record creator, original source URL, license, attribution and modifications in `credits.md`. Do not treat a news article's public availability or a YouTube fair-use disclaimer as a reuse license. If authentic clips cannot be cleared at zero cost, use clearly labelled contextual stock/illustrative visuals rather than misrepresenting them as Wang.
- Avoid invented quotes, unsupported details, and unverified brand/company claims. Verify biographical milestones before final script lock; label uncertain claims or omit them.

## Mandatory standards
- Read `REGISTER.md`, `register/MASTER_VOICE_CLONE_BENCHMARK_V1.md`, and `register/MASTER_EXPLAINER_ENGINE_V7_4_SENTENCE_TO_SCENE_BENCHMARK.md` before implementation.
- Apply voice benchmark v3.0 only if the self-hosted LoRA endpoint and required secrets are already available at zero additional cost. Never invoke paid Modal Model APIs or incur new billing.
- If the existing clone endpoint is unavailable, use a free fallback already supported by the repository; do not claim cloned voice was used unless verified.
- Follow v7.4 sentence-to-scene zero-repeat, motion cadence, caption and QC requirements, adapted to portrait format.
- Prefer GitHub Actions rendering and existing repository tooling; do not render heavily on the user's low-resource laptop.
- Use GitHub Releases for final media delivery; do not upload bulky render outputs as Actions artifacts.
- No new credentials, paid services, public upload, or channel mutation.

## Register-first implementation plan
1. Inspect existing v7.4 short-video workflows, scene builders, voice client, caption/QC tools and reusable assets; follow `Agent.md` and `.claude/skills/root-video/SKILL.md`.
2. Search for authentic subject photos/video with explicit free reuse terms; download only verified assets and preserve source/license metadata.
3. Verify biographical claims from reliable public sources before locking the script.
4. Prepare `script.md`, `storyboard.md`, `design.md`, `credits.md`, and `film.json` with sentence/word-level motion mapping.
5. Implement only the minimum reusable workflow/assets needed for this production; use free Edge TTS fallback unless a zero-cost cloned voice endpoint is already proven.
6. Render a 20–30 second preview first, inspect it and request user approval before full render.
7. Run syntax, voice, audio, full-decode, caption and motion QC; report actual evidence only.
8. Commit and publish a final Release asset only after the production passes QC.

## Safety and execution boundary
- No paid API call, secret read/write, public YouTube upload, release deletion, or destructive action is authorized by this registration.
- A manually scoped preview workflow may be dispatched only after its source and workflow are committed. Because this GitHub connection cannot dispatch Actions, a push-triggered preview run is authorized only on `feat/wang-deshun-short-20261231` and only for `videos/wang-deshun-biography/**` or its own workflow file; full render requires approval of the preview.
- Existing credentials may be referenced by secret name only; never expose values.
- No claim of completion until the final MP4 is rendered, decoded and QC evidence is available.

## Initial status
**PARTIAL.** Sentence/word-sync production pipeline is implemented and committed. The preview workflow is active and manual-only; no render has been dispatched. Authentic Wang Deshun media remains blocked on reuse permission; the preview uses clearly labelled Pexels illustrative footage.
