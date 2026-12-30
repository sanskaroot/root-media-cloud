# Wang Deshun Biography Short — Production Registration

**Date:** 2026-12-31  
**Repository:** `sanskaroot/root-media-cloud`  
**Status:** REGISTERED — implementation not started

## User brief
Create an original Hindi motivational biography Short based on the user-provided transcript about Wang Deshun. The source reference is YouTube Short `j1LEty8n1ng`. Recreate the story and emotional arc, not the source video's exact edit, footage, graphics, or narration.

## Creative direction
- Core message: **सफलता की कोई उम्र नहीं होती।**
- Arc: early hardship and bus-conductor work → English learning at 44 → fitness at 50 → new skills and runway/modeling milestones → aviation ambition → closing challenge to viewers.
- Use an original scene composition for every narration sentence/key beat; no repeated card template.
- Hindi narration, energetic but credible motivational documentary tone.
- Portrait Short, target 720x1280 at 30 fps, H.264/yuv420p, AAC; final duration determined by narration and pacing.
- Keep captions word-synchronised where supported; use continuous visual motion and change the visual beat at least every 4 seconds.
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
1. Inspect existing v7.4 short-video workflows, scene builders, voice client, caption/QC tools and reusable assets.
2. Verify the biographical claims from reliable public sources before locking the script.
3. Prepare a sentence-to-scene storyboard and final Hindi script; keep the supplied transcript's central meaning while correcting obvious name/transliteration errors.
4. Implement only the minimum reusable workflow/assets needed for this production.
5. Run syntax, voice, audio, full-decode, caption and motion QC; report actual evidence only.
6. Commit and publish a final Release asset only after the production passes QC.

## Safety and execution boundary
- No workflow dispatch, paid API call, secret read/write, public YouTube upload, release deletion, or destructive action is authorized by this registration.
- Existing credentials may be referenced by secret name only; never expose values.
- No claim of completion until the final MP4 is rendered, decoded and QC evidence is available.

## Initial status
**REGISTERED.** No storyboard, script, workflow, media asset or production code has been changed yet.
