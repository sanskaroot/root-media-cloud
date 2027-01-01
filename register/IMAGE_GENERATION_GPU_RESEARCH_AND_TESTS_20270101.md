# Image Generation & GPU Benchmark Register — 2027-01-01

- **Task ID:** RMC-IMAGE-GENERATION-RESEARCH-AND-TESTS-20270101
- **Date:** 2027-01-01 (Asia/Kolkata)
- **Repository:** `sanskaroot/root-media-cloud`
- **Status:** PARTIAL — evidence consolidated; Modal image-model pilot not yet executed
- **Protocol:** REGISTER FIRST → WORK SECOND → RESULT THIRD
- **Scope:** Today's SDXS/CPU image tests, SDXS animation/GIF tests, Gemini + NVIDIA API experiments, and the user's Modal GPU/model pricing research.

## 1. REGISTER FIRST — operating constraints

1. Preserve existing SDXS workflows, scripts, artifacts and releases; do not replace working baselines.
2. No image generation inside ChatGPT. Repository workflows or explicitly authorized compute only.
3. No provider API calls, Modal GPU jobs, paid usage, billing changes, or new credentials without explicit user approval.
4. Never print or store API keys. Existing GitHub secrets are referenced only by secret name.
5. Separate verified measurements from user research estimates and unverified claims.
6. Every provider pilot must be manual-only, capped to the requested number of images, with no automatic retries or hidden batch expansion.
7. Save generated files and manifests as repository artifacts/releases according to the relevant workflow; do not claim success from an HTTP 200 alone.
8. For any image result, verify the actual image file, dimensions, format, non-zero size, and inspectable output before marking the test successful.

## 2. Earlier proven/referenced baselines to preserve

### 2.1 SDXS CPU 10-prompt pilot

- Workflow: `.github/workflows/sdxs-10-prompt-cpu-pilot.yml`
- Generator: `tools/sdxs-cpu/generate_batch.py`
- Model: `rupeshs/sdxs-512-0.9-openvino`
- Runtime: OpenVINO CPU; 512×512.
- Successful run: `53166041698`.
- Result: 10 PNG files; reported per-image generation times approximately 1.96–2.97 seconds; batch approximately 21.19 seconds.
- Release: https://github.com/sanskaroot/root-media-cloud/releases/tag/sdxs-10prompt-preview-3
- Artifact: https://github.com/sanskaroot/root-media-cloud/actions/runs/53166041698/artifacts/18412890731
- Status: GREEN for this exact CPU benchmark only. It is not evidence that SDXS can produce premium high-resolution imagery.

### 2.2 SDXS camera-motion GIF pilot

- Workflow: `.github/workflows/sdxs-gif-motion-pilot.yml`
- Generator: `tools/sdxs-gif/generate_keyframe.py`
- Successful run: `53167925011`.
- Output: 512×512, 72 frames, 24 fps, 3 seconds, approximately 7.7 MiB.
- Reported wall time: 2m39s.
- Release: https://github.com/sanskaroot/root-media-cloud/releases/tag/sdxs-camera-motion-gif-4
- Artifact: https://github.com/sanskaroot/root-media-cloud/actions/runs/53167925011/artifacts/18413123136
- Limitation: this is a keyframe plus camera push/zoom treatment, not genuine subject animation. Do not describe it as video-like character/object motion.
- Status: GREEN for camera-motion GIF output; PARTIAL for genuine animation requirements.

### 2.3 Wan 2.2 Modal video route

- Existing registered Wan 2.2 + Modal H100 route remains the established moving-video lane.
- Earlier register/history reports 36/36 short clips verified. Reuse the existing cached model volume and registered script; do not redownload or recreate the pipeline.
- The historic estimate of approximately ₹0.45 per 2-second clip is a previous benchmark/estimate, not a guaranteed future charge. Confirm current Modal usage/billing before any new job.
- Do not substitute this video route for static image benchmarking.

### 2.4 Blender CPU route

- Blender 5.2.5 CPU has been used for procedural 3D/transparent asset output.
- Existing user-reported benchmark: approximately 21 seconds per clip, ₹0 compute charge on GitHub-hosted runner, native alpha output. Treat exact timing as tied to the registered test and runner, not a universal guarantee.
- Blender is the deterministic 3D/alpha lane, not a diffusion text-to-image model.

## 3. Today's SDXS / local image-model investigations

The following are captured from the 2027-01-01 work history and must remain distinct from successful benchmark results:

1. SDXS Turbo/SDXS-based image attempts: user reported repeated failures (including a 14-attempt failure sequence). The individual failed attempt logs and exact run IDs are not present in this register snapshot; do not invent them.
2. SDXL Turbo was tried as another candidate and reported failed. Exact run ID, error body, and output manifest need repository-run evidence before a technical root cause can be asserted.
3. `sd.cpp + FLUX.2 Klein GGUF` was selected as a further candidate and a trial was initiated/discussed. No successful output or verified timing is established in the evidence available for this record.
4. Decision: keep these lanes recorded as failed/attempted/investigative, not production-ready. Do not rerun unchanged attempts. Inspect the exact failure log and model/runtime compatibility first.

## 4. Gemini + NVIDIA API test series — today's provider experiments

### 4.1 Implementation

- Workflow: `.github/workflows/gemini-nvidia-image-test.yml`
- Generator: `tools/provider-image-test/generate.py`
- Workflow ID: `476926265`
- Manual `workflow_dispatch` only.
- Input `approve_provider_usage` must be explicitly set to `yes`; the workflow acknowledges possible provider quota/billing consumption.
- Secrets are referenced by names `GEMINI_API_KEY` and `NVIDIA_API_KEY`; values must never be read into logs or register.
- Gemini model initially configured: `gemini-3.1-flash-image`.
- NVIDIA initial model: `black-forest-labs/flux.2-klein-4b`.
- Workflow was corrected so Gemini and NVIDIA are attempted independently, failures are collected, and the diagnostic artifact uploads before the combined job fails. One request per provider; no automatic retry loop.

### 4.2 PR and code history

- PR #181 merged to main: `ca34032bb1ec2a6af3ebac2a30b4a9a1d4963c06`.
- PR #182 merged to main: `2bb5b68ce4b701e8f72861d64d713eb11218da9a`.
  - Added bounded/sanitized Gemini provider diagnostics.
  - Made NVIDIA run even when Gemini fails.
  - Ensured artifact upload occurs before final combined failure.
- PR #183 merged to main: `155272e0b41ce8f12b21a09f6d54c6205652943c`.
  - Changed test prompt to benign alpine lake landscape.
  - Added bounded NVIDIA finish-reason diagnostics.
- Relevant PRs:
  - https://github.com/sanskaroot/root-media-cloud/pull/181
  - https://github.com/sanskaroot/root-media-cloud/pull/182
  - https://github.com/sanskaroot/root-media-cloud/pull/183

### 4.3 Verified runs

| Run | Run ID | Result | Evidence |
|---|---:|---|---|
| #2 | 53171949695 | Gemini HTTP 429; NVIDIA skipped due to earlier fail-fast sequencing | https://github.com/sanskaroot/root-media-cloud/actions/runs/53171949695 |
| #3 | 53172460755 | Gemini HTTP 429; NVIDIA HTTP 200 but `CONTENT_FILTERED`; no image | https://github.com/sanskaroot/root-media-cloud/actions/runs/53172460755 |
| #4 | 53173057924 | Gemini HTTP 429; NVIDIA HTTP 200 but `CONTENT_FILTERED`; no image; diagnostic artifact uploaded | https://github.com/sanskaroot/root-media-cloud/actions/runs/53173057924 |

Run #4 artifact:
https://github.com/sanskaroot/root-media-cloud/actions/runs/53173057924/artifacts/18415300689

Run #4 manifest facts:
- Gemini: HTTP 429; provider status `RESOURCE_EXHAUSTED`; quota metric `generativelanguage.googleapis.com/generate_content_free_tier_input_token_count` was reported exceeded in the first diagnostic.
- NVIDIA: HTTP 200, `finish_reason=CONTENT_FILTERED`; no image was returned/saved.
- The prompt was a benign alpine lake landscape with no people, animals, text or watermark.
- HTTP 200 indicates the request was accepted by the API, not that image generation succeeded.

### 4.4 Run #5 — SD3 Medium fallback and improved Gemini diagnostic

- User supplied execution report says generator was edited to retain a longer Gemini diagnostic message and NVIDIA model changed to `stabilityai/stable-diffusion-3-medium`.
- Run ID reported: `53173706254`.
- Run URL: https://github.com/sanskaroot/root-media-cloud/actions/runs/53173706254
- Independent verification: run jobs/logs were read back and artifact `18415073745` (793 bytes) was downloaded; its `manifest.json` was inspected. Gemini returned HTTP 429 / `RESOURCE_EXHAUSTED`, with `generate_content_free_tier_requests`, `limit: 0`, model `gemini-3.1-flash-image`, including daily and per-minute free-tier limit messages. NVIDIA returned HTTP 404 for `stabilityai/stable-diffusion-3-medium`; the manifest identifies the model but does not expose a precise 404 cause. The job log confirms both provider attempts ran, the artifact upload succeeded, and the combined job failed because both providers failed. No image file was generated. Artifact SHA-256: `00e51e27c645294f188f3bad8fdd6efa8a7f55f85bdf6a1d6bfa0170b00f6a89`.
- Independent verification completed: Run #5 jobs and logs were read back; artifact ID `18415073745` (793 bytes) was downloaded and its `manifest.json` inspected.
- Run #5 Gemini: HTTP 429, provider status `RESOURCE_EXHAUSTED`; sanitized manifest reports `generate_content_free_tier_requests`, `limit: 0`, model `gemini-3.1-flash-image`, with both daily and per-minute free-tier request limit messages. The 800-character diagnostic is still bounded/truncated, but enough evidence exists to establish a zero Free Tier request allowance for this model/project at test time. This does not prove all Gemini image models or future project configurations are Free Tier locked.
- Run #5 NVIDIA: HTTP 404 for `stabilityai/stable-diffusion-3-medium`; manifest only identifies the model and status, so the precise reason for the 404 remains unknown.
- Job log confirms both provider attempts ran, artifact upload succeeded, and the final combined step failed because both provider steps failed.
- No valid PNG/JPEG output was generated in Run #5.
- Run #5 artifact: https://github.com/sanskaroot/root-media-cloud/actions/runs/53173706254/artifacts/18415073745
- Artifact SHA-256: `00e51e27c645294f188f3bad8fdd6efa8a7f55f85bdf6a1d6bfa0170b00f6a89`.

### 4.5 Provider decisions

- Do not make another Gemini call unless the user explicitly approves a new test after reviewing current quota/billing state. Do not enable billing automatically.
- Do not make another NVIDIA call merely to retry the same FLUX.2 Klein prompt/model. First verify the currently supported endpoint, model availability, request schema and provider status.
- NVIDIA FLUX.2 Klein `CONTENT_FILTERED` is an observed result for this workflow. External forum reports are contextual evidence only; they do not prove a global provider bug or explain this account's response.
- A provider HTTP success is not a successful image generation. Success requires an actual decoded image file and manifest verification.

## 5. Modal static-image research supplied by the user — NOT YET BENCHMARKED

The user supplied the following research estimates for candidate Modal GPUs/models. These are planning hypotheses, not measurements produced by this repository's own pilot. Prices, availability, warm latency, cold start, memory fit and model compatibility must be verified against current Modal pricing/docs and a controlled pilot before adoption.

| Candidate | Proposed GPU | Proposed inference | User-supplied warm speed | User-supplied estimate per 100 images | Current evidence status |
|---|---|---|---|---|---|
| SDXS-512-DreamShaper | T4 | 1 step, 512×512, CFG=0 | 0.1–0.3 s/image | ₹0.50–₹1 | Research estimate only |
| SD Turbo + TAESD | T4 | 1–4 steps, 512×512, CFG=0 | 0.2–0.6 s/image | ₹1–₹2 | Research estimate only |
| Hyper-SD SDXL | L4 | 4–8 steps, 768×1344 or 1024×1024 | 1.5–4 s/image | ₹3–₹7 | Research estimate only |

Other user-supplied pricing assumptions:
- Modal T4: $0.000150/second.
- Modal L4: $0.000206/second.
- Modal H100: $0.001192/second.
- Currency conversion assumption: ₹85/USD.
- Approximate warm GPU-only image cost claimed: SDXS/SD Turbo ₹0.01–₹0.02 per image; Hyper-SD SDXL ₹0.03–₹0.07 per image.
- Cold-start/model-load estimate claimed: 15–60 seconds per batch, additional ₹0.20–₹1.50 per batch.
- User compared Wan 2.2 H100 short clips at approximately ₹0.45 per 2-second clip.
- User's research states $30/month Modal credit allowance; this must not be treated as a guaranteed free GPU budget or as authorization to incur charges. Verify account eligibility, payment method requirement, current credit balance, overage rules and GPU availability before running.

### 5.1 Proposed quality/use-case mapping (hypothesis)

- SDXS-512-DreamShaper: rough drafts, icons, stickers, bulk prompt iteration; not presumed suitable for premium hero images.
- SD Turbo + TAESD: fast 512×512 drafts with a possible detail improvement; requires direct visual comparison.
- Hyper-SD SDXL: candidate for higher-quality cinematic stills and vertical 9:16 artwork; verify exact checkpoint, LoRA/adapter, scheduler, step count, dimensions, VRAM and prompt behaviour.
- Hindi/Devanagari typography must be composited separately using the registered text-rendering pipeline (SVG/HTML/Pillow/Blender), not entrusted to diffusion output.

### 5.2 Controlled pilot plan — approval gate

No Modal execution is authorized by this registration alone. Before any pilot:
1. Inspect current Modal account/credit/billing state and current GPU price/availability.
2. Confirm whether the user explicitly authorizes compute usage and any possible overage.
3. Confirm exact model/checkpoint source, license, model-loading method and supported GPU memory.
4. Implement a manual-only, single-image test with strict maximum image count = 1 per approved model.
5. No hidden retries, no parallel replicas, no batch expansion, no automatic fallback.
6. Record cold-start separately from warm inference; record actual wall time and GPU-seconds.
7. Calculate cost from actual billable seconds and current price, not the estimates above.
8. Save image, metadata, seed, prompt, model revision, scheduler, steps, dimensions, GPU type, runtime and cost.
9. Compare visual quality using the same prompt/seed where technically meaningful; report actual images for user inspection.
10. Stop immediately if billing/credit cap cannot be established.

## 6. Work-second / result-third — current consolidated decision

- **GREEN:** SDXS CPU 10-PNG benchmark at run 53166041698; camera-motion GIF at run 53167925011; Wan 2.2 historical 36/36 clip result as previously registered.
- **PARTIAL:** Gemini/NVIDIA diagnostic workflow is implemented and artifacts are captured, but provider outputs failed; Run #5 details await independent artifact/log readback.
- **BLOCKED:** premium static diffusion image lane is not yet proven by a Modal pilot. User-supplied T4/L4 timings and per-image costs remain estimates.
- Keep the existing SDXS CPU and Blender routes available as low-cost deterministic fallbacks, with their known quality/motion limitations.
- Next technical action, when approved: verify Run #5 artifact and inspect the current Modal model/GPU path, then register a one-image cost-capped pilot before implementation.

## 7. Security and execution boundary

- Do not reveal `GEMINI_API_KEY`, `NVIDIA_API_KEY`, Modal tokens, or any other secret.
- No billing toggles, plan changes, new credentials, or paid jobs without explicit approval.
- No API retries in a loop.
- No claim of successful generation without actual image files and visual inspection.
- Keep provider diagnostics sanitized and bounded; never persist raw authorization headers or secret-bearing request/response content.

## 8. Evidence references

- SDXS 10-PNG run: https://github.com/sanskaroot/root-media-cloud/actions/runs/53166041698
- SDXS camera-motion GIF run: https://github.com/sanskaroot/root-media-cloud/actions/runs/53167925011
- Gemini/NVIDIA run #2: https://github.com/sanskaroot/root-media-cloud/actions/runs/53171949695
- Gemini/NVIDIA run #3: https://github.com/sanskaroot/root-media-cloud/actions/runs/53172460755
- Gemini/NVIDIA run #4: https://github.com/sanskaroot/root-media-cloud/actions/runs/53173057924
- Gemini/NVIDIA run #5 (independent artifact inspection pending): https://github.com/sanskaroot/root-media-cloud/actions/runs/53173706254
- Provider workflow: https://github.com/sanskaroot/root-media-cloud/actions/workflows/gemini-nvidia-image-test.yml


## 9.1. Prompt and reproducibility contract — final

The user explicitly required one prompt, not a different prompt per model. The verified run used this exact same prompt for SDXS, SD Turbo + TAESD, and Hyper-SD SDXL:

> A cinematic photorealistic scene of an ancient Indian sandstone stepwell at sunrise, symmetrical geometric stairs descending toward a still pool, warm golden light, subtle atmospheric haze, detailed weathered sandstone, natural earthy colors, realistic architectural photography, balanced composition, no people, no text, no watermark.

- Seeds reused across all three models: 42, 43, 44, 45, 46.
- Exactly five PNGs per model; 15 total.
- All images 512×512 PNG, valid decode, non-empty, SHA-256 recorded.
- Model jobs ran sequentially on standard `ubuntu-24.04` CPU runners; no Modal, GPU, paid image API, API key, or automatic retries.
- Hyper-SD SDXL used two-step LoRA at 512×512 for same-size comparison; this is not a native 1024px/vertical-resolution quality test.

## 9.2. Verified unified benchmark results — Run #4

- **Workflow run:** [53177475468](https://github.com/sanskaroot/root-media-cloud/actions/runs/53177475468)
- **Run conclusion:** success; all three model jobs and aggregate job passed.
- **Run head SHA:** `9bba9a3d103ed8c83d40c807d78855928c6c14c3`.
- **Aggregate artifact:** [three-model-cpu-benchmark-complete-4](https://github.com/sanskaroot/root-media-cloud/actions/runs/53177475468/artifacts/18416784422), artifact ID `18416784422`, 6,652,164 bytes; archive SHA-256 `a79c193400d77a8211340c55dc48cb1c3dfa91c71372a9f1e864be29dec0f404`.
- **GitHub Release:** [three-model-cpu-benchmark-4](https://github.com/sanskaroot/root-media-cloud/releases/tag/three-model-cpu-benchmark-4), prerelease, 22 assets: 15 PNGs, three manifests, shared prompt, SHA-256 list, summary JSON and Markdown.
- **Aggregate result:** GREEN; 15/15 images passed final PNG and SHA-256 verification.

| Model | Exact model/adapter | Steps | Pipeline load incl. download (s) | Five-image generation batch (s) | Per-image inference (s) |
|---|---|---:|---:|---:|---:|
| SDXS-512-DreamShaper | `IDKiro/sdxs-512-dreamshaper` + bundled TAESD VAE | 1 | 8.440 | 19.491 | 3.621–3.779 (mean 3.670) |
| SD Turbo + TAESD | `stabilityai/sd-turbo` + `madebyollin/taesd` | 1 | 26.209 | 23.631 | 4.502–4.612 (mean 4.555) |
| Hyper-SD SDXL | `stabilityai/stable-diffusion-xl-base-1.0` + `ByteDance/Hyper-SD/Hyper-SDXL-2steps-lora.safetensors` | 2 | 80.758 | 159.686 | first image 62.413; warm images 23.662–24.371 (warm mean 24.029) |

### 9.2.1. Resource and visual findings

- SDXS peak process RSS: 2,701,884 KiB (approximately 2.58 GiB).
- SD Turbo peak process RSS: 5,743,468 KiB (approximately 5.48 GiB).
- Hyper-SD SDXL peak process RSS: 15,375,252 KiB (approximately 14.66 GiB), close to the standard runner's available RAM. Keep Hyper-SD SDXL sequential; do not parallelize it or increase resolution on the same runner without a separate resource test.
- Visual spot-check of all five images per model: SDXS gave usable architectural images at the fastest rate; SD Turbo was slightly slower and showed more stylized/less consistent stepwell geometry; Hyper-SD SDXL gave the richest architectural detail in this 512×512 comparison but has the highest RAM and warm-up cost.
- The first Hyper-SD SDXL inference is a cold/warm-up outlier (62.413 s); the following four are approximately 24 s each. Do not use the first-image time as the steady-state rate.
- The user's GitHub CPU timing estimates (SDXS 5–20 s, SD Turbo 10–30 s, Hyper-SD 1–3 min per image) were all slower than these observed timings. Modal T4/L4 price/performance estimates remain untested; this Actions benchmark does not validate Modal costs.

### 9.2.2. Per-model evidence artifacts

- SDXS artifact ID `18416683728`: https://github.com/sanskaroot/root-media-cloud/actions/runs/53177475468/artifacts/18416683728
- SD Turbo artifact ID `18416447309`: https://github.com/sanskaroot/root-media-cloud/actions/runs/53177475468/artifacts/18416447309
- Hyper-SD SDXL artifact ID `18417636214`: https://github.com/sanskaroot/root-media-cloud/actions/runs/53177475468/artifacts/18417636214
- Aggregate artifact ID `18416784422`: https://github.com/sanskaroot/root-media-cloud/actions/runs/53177475468/artifacts/18416784422

## 9.3. Workflow corrections and branch hygiene

- The first unified workflow attempts produced zero jobs and zero artifacts because of unsupported runner-context use in workflow environment. This was corrected; the successful Run #4 passed Python syntax compilation, runner preflight, all model generation steps, artifact upload, aggregate QC and Release publication.
- A concurrent branch-side change briefly introduced three separate workflows with three distinct prompts and a malformed literal `\\n` in Python source. Those three separate runs (53177927742, 53177933362, 53177938364) failed before model loading and produced no images. They are not part of the successful 15-image benchmark.
- The clean follow-up branch retains one shared-prompt generator and one unified workflow only. The workflow is manual `workflow_dispatch` after the authorized benchmark; no push-triggered repeat.
- No paid API, Modal GPU, billing change or new secret was used.


## 10. Three-model CPU benchmark — corrected implementation and measured comparison (2027-01-02)

This section supersedes conflicting statements in Sections 9.1 and 9.3 about a single shared prompt, sequential jobs, and manual-only triggering for this new three-model run. Preserve the older successful Run #4 (53177475468) as its own historical benchmark; it used a shared prompt and is not the same experiment as Run #10/#13.

### 10.1. Actual implementation and reproducible process

- Repository: `sanskaroot/root-media-cloud`; workflow: `.github/workflows/three-model-cpu-image-benchmark.yml`.
- Generator: `tools/three-model-cpu-benchmark/run.py`; aggregator/QC: `tools/three-model-cpu-benchmark/finalize.py`.
- Each model runs as an independent GitHub Actions job on `ubuntu-24.04`; all inference is CPU-only, PyTorch float32, 2 CPU threads, 512×512 output.
- Seeds per model: 42, 43, 44, 45, 46. The seed set is consistent, but the prompts are deliberately model-specific; therefore this is a practical model/workflow comparison, not a strict same-prompt visual benchmark.
- Each model writes its own `prompt-<model>.txt` and `manifest-<model>.json`. The manifest records model ID, adapter/VAE, prompt, seed, resolution, inference and save times, output file, byte count, SHA-256 and QC.
- Every generated image is opened and verified as a real PNG at 512×512. The aggregate stage downloads all three job artifacts, reopens every image, checks dimensions and format, recalculates SHA-256, and checks that all five expected seeds exist for each model.
- Model setup:
  - SDXS: `IDKiro/sdxs-512-dreamshaper`, bundled TAESD VAE, 1 inference step, guidance 0.
  - SD Turbo: `stabilityai/sd-turbo` + `madebyollin/taesd`, 1 inference step, guidance 0.
  - Hyper-SD SDXL: `stabilityai/stable-diffusion-xl-base-1.0` + `ByteDance/Hyper-SD/Hyper-SDXL-2steps-lora.safetensors`, fused LoRA, DDIM trailing timestep spacing, 2 inference steps, guidance 0.
- No Modal, paid GPU, provider image API, or new secret was used.

### 10.2. Three model-specific prompts

- SDXS: “A tiny red vintage delivery bicycle parked beside a cheerful yellow flower stall on a narrow Amsterdam canal street, early morning sunlight, charming European travel photography, crisp realistic details, natural colors, no people, no text, no watermark.”
- SD Turbo: “A majestic snow leopard resting on a dark rocky ledge in the Himalayas, distant misty mountain ridges behind it, soft overcast daylight, wildlife documentary photography, realistic fur texture, natural composition, no text, no watermark.”
- Hyper-SD SDXL: “An elegant futuristic glass greenhouse in the middle of a lush tropical garden after rain, warm interior lights glowing through the glass, reflective stone pathway, cinematic architectural photography, intricate botanical detail, no people, no text, no watermark.”

### 10.3. Measured timing — Run #10, CPU, 5 images/model

Workflow run: https://github.com/sanskaroot/root-media-cloud/actions/runs/53180117561

All three model jobs succeeded. The aggregate stage verified 15/15 PNGs, all SHA-256 values and dimensions, and uploaded aggregate evidence. The Release step alone failed because it still referenced the removed `collected/shared-prompt.txt` path. This is a publication-path defect, not an image-generation or image-QC failure.

| Model | Model load (s) | 5-image batch (s) | Load + batch (s) | Mean inference/image (s) |
|---|---:|---:|---:|---:|
| SDXS-512-DreamShaper | 12.157 | 10.933 | 23.090 | 1.991 |
| SD Turbo + TAESD | 28.469 | 23.055 | 51.524 | 4.454 |
| Hyper-SD SDXL | 91.089 | 189.532 | 280.621 (4m 40.621s) | 37.632 |

- Fastest: SDXS. Its five-image generation batch was about 2.11× faster than SD Turbo and 17.33× faster than Hyper-SD SDXL.
- SD Turbo took about 2.11× SDXS batch time.
- Hyper-SD SDXL took about 8.22× SD Turbo batch time.
- These measurements are for the observed GitHub-hosted CPU runner and this exact model configuration. They are not Modal/GPU speed or cost estimates.
- User reviewed the generated results and reported that all three models produced good results. Keep that qualitative feedback distinct from objective QC: all 15 files passed technical PNG/hash checks.

### 10.4. Fixes and lessons from failed attempts

1. Three earlier independent attempts (runs 53177927742, 53177933362, 53177938364) failed before model loading because `run.py` contained a malformed literal newline/backslash sequence and Python raised a SyntaxError. Corrected the source and added a Python compilation gate before dependency installation/model inference.
2. Replaced the one-shared-prompt assumption with a prompt dictionary keyed by model. Each model now records its own prompt file and manifest. The same seed list is retained for repeatability, but do not call the experiment a same-prompt apples-to-apples visual comparison.
3. Removed job dependencies so SDXS, SD Turbo and Hyper-SD SDXL can execute independently; one model's failure does not prevent the others from running.
4. Added a separate Hugging Face model-weight cache per model to the later workflow revision, preventing cache-key collisions and avoiding unnecessary repeat downloads when GitHub cache restore succeeds.
5. Corrected the Release asset pattern from the stale shared prompt filename to `collected/prompt-*.txt`. The first complete image run's aggregate artifact was successfully uploaded even though Release publication failed; the corrected workflow run #13 is the verification of the new cache and release path.
6. Do not cancel a useful active generation run just because a newer source commit is queued. Wait for model jobs and artifact upload; then verify the latest corrected run and publish.
7. Keep model-specific prompts, manifests, timing and SHA-256 evidence together in the release/aggregate artifact so future comparisons are reproducible.

### 10.5. Evidence and current status

- Run #10 (all 3 model jobs success; 15/15 aggregate PNG/hash QC passed; Release path failed): https://github.com/sanskaroot/root-media-cloud/actions/runs/53180117561
- Run #10 aggregate artifact: https://github.com/sanskaroot/root-media-cloud/actions/runs/53180117561/artifacts/18418295942
- Run #10 SDXS artifact: https://github.com/sanskaroot/root-media-cloud/actions/runs/53180117561/artifacts/18417504555
- Run #10 SD Turbo artifact: https://github.com/sanskaroot/root-media-cloud/actions/runs/53180117561/artifacts/18418680063
- Run #10 Hyper-SD SDXL artifact: https://github.com/sanskaroot/root-media-cloud/actions/runs/53180117561/artifacts/18418596133
- Corrected cached/release workflow run #13: https://github.com/sanskaroot/root-media-cloud/actions/runs/53180191930
- Run #13 current commit: `c903fc29d3c82d6f7db81c848aab97891842cbad`.
- At the time of this register update, Run #13 SDXS and SD Turbo jobs had succeeded and Hyper-SD SDXL was still running. Do not mark corrected Release publication GREEN until Run #13 aggregate QC and Release job complete successfully.
- Benchmark generation/QC result: GREEN for Run #10 (15/15 images). Corrected Release/cache pipeline: PARTIAL pending Run #13 completion.
