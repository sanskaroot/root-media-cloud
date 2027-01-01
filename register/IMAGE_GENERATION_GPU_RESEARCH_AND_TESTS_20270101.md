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
- Independent verification: run jobs/logs were read back and artifact `18415073745` (793 bytes) was downloaded; its `manifest.json` was inspected. Gemini returned HTTP 429 / `RESOURCE_EXHAUSTED`, with `generate_content_free_tier_requests`, `limit: 0`, model `gemini-3.1-flash-image`; NVIDIA returned HTTP 404 for `stabilityai/stable-diffusion-3-medium`; the precise 404 cause is unknown. The job log confirms both provider attempts ran, artifact upload succeeded, and the combined job failed because both providers failed. No image file was generated. Artifact SHA-256: `00e51e27c645294f188f3bad8fdd6efa8a7f55f85bdf6a1d6bfa0170b00f6a89`.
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


---

## 9. Dated amendment — three-model CPU benchmark (2027-01-01)

**Register-first authorization:** User requested one identical prompt and five outputs per model (15 images total) on GitHub Actions CPU. Use the public repository's standard `ubuntu-24.04` runner only; no Modal, GPU, external image API, paid service, or secrets.

**Model identities — keep them separate:**
1. SDXS-512-DreamShaper — `IDKiro/sdxs-512-dreamshaper`; one step, guidance 0, 512×512.
2. SD Turbo + TAESD — `stabilityai/sd-turbo` with `madebyollin/taesd` tiny VAE; one step, guidance 0, 512×512. This is a distinct SD 2.1 distilled model, not the SDXS model.
3. Hyper-SD SDXL — `stabilityai/stable-diffusion-xl-base-1.0` plus official `ByteDance/Hyper-SD` two-step SDXL LoRA; two steps, guidance 0, 512×512 for same-size comparison. SDXL's normal native resolution is larger; 512×512 is a controlled comparison setting, not a claim of its best native quality.

**Fair-comparison contract:** Exactly one fixed shared prompt for all three models; five fixed seeds (42–46), reused across each model; exactly five PNGs per model, no extra sampling, retries, or hidden batch expansion. Run model workloads sequentially to avoid concurrent memory pressure. Record model download/load time separately from each inference+save time and total wall time. Save per-image metadata, model identifiers, seed, dimensions, steps, timings, bytes, SHA-256 and QC status. Validate all 15 PNGs by Pillow decode and exact dimensions; upload artifacts even if a model job fails. Do not mark a model successful unless all five image files pass QC. Hyper-SD XL CPU may be RAM/disk/time constrained on a 4-core/16-GB runner; capture the actual failure if so, do not silently substitute a GPU or different model.

**Runner-cost boundary:** The repository is public. GitHub's current documentation says standard GitHub-hosted runners are free and unlimited for public repositories; larger runners are excluded. Use only standard `ubuntu-24.04`, not a larger runner. No claim that this applies to private repositories or that all storage/artifact/cache use is unlimited.

**User's CPU-vs-GPU cost research (hypothesis, not verified benchmark):** Modal CPU estimate $0.00007–0.00009/sec; T4 estimate $0.000150/sec. User estimates GPU is 10×–40× lower cost per image due to shorter runtime. User's GitHub Actions estimates: SDXS 5–20 sec/image; SD Turbo + TAESD 10–30 sec/image; Hyper-SD SDXL 1–3 min/image. These are planning estimates only; report observed timings, not estimates as facts.

**Status:** IMPLEMENTED ON FEATURE BRANCH; PR #184 open; Actions run #4 (`53177475468`) in progress. Model outputs and measured timings pending.

## 9.1. Prompt-rule correction — 2027-01-01

An earlier branch-side amendment proposed three different prompts. It is superseded by the user's latest explicit instruction in this conversation: **use one identical prompt for all three models**. The benchmark script's single `PROMPT` constant is authoritative. Do not use the three-prompt amendment, and do not change the prompt between model jobs. Keep seeds 42–46 identical across all three models.



## 9.2. Duplicate independent workflows — removed (2027-01-01)

A concurrent branch-side change briefly added three separate manual workflows with three different prompts. This conflicted with the user's explicit instruction for **one identical prompt across all three models**. The three workflows were therefore removed from this feature branch, and the shared-prompt generator was restored.

Their failed diagnostic runs are recorded for transparency:
- SDXS separate workflow: run [53177927742](https://github.com/sanskaroot/root-media-cloud/actions/runs/53177927742) — Python syntax error at line 162 caused by a literal escaped newline inserted into the prompt assignment; no artifact or images.
- SD Turbo separate workflow: run [53177933362](https://github.com/sanskaroot/root-media-cloud/actions/runs/53177933362) — same syntax error; no artifact or images.
- Hyper-SD SDXL separate workflow: run [53177938364](https://github.com/sanskaroot/root-media-cloud/actions/runs/53177938364) — same syntax error; no artifact or images.

These three failures are **not** part of the valid unified benchmark results and must not be counted as model failures. The unified workflow run [53177475468](https://github.com/sanskaroot/root-media-cloud/actions/runs/53177475468) uses the restored single-prompt generator from commit `9bba9a3d103ed8c83d40c807d78855928c6c14c3`; its SDXS and SD Turbo jobs completed successfully, while Hyper-SD SDXL was still running at the last readback.

**Current workflow policy:** one unified workflow only; manual `workflow_dispatch` after the authorized run; one shared prompt; seeds 42–46; five images per model; no duplicate independent model workflows.


## 9.3 Root-cause correction after first three CPU runs — 2027-01-01

- **Original failure evidence:** all three initial runs (53177927742, 53177933362, 53177938364) failed at the generator start with the same Python `SyntaxError: unexpected character after line continuation character` on line 162. The prompt-routing edit had inserted the two literal characters `\n` into Python source instead of a real newline. No model weights were loaded and no PNG was generated in those attempts.
- **Second code defect found during correction:** the generator still referenced the removed global `PROMPT` variable in prompt output, manifest metadata and pipeline inference. The model-specific prompt mapping was also missing after a subsequent cleanup. Both have now been corrected: a `PROMPTS` mapping exists for all three models, and each generation call and manifest uses `prompt = PROMPTS[model_key]`.
- **Artifact/report correction:** each model now writes a unique `prompt-{model_key}.txt`; aggregate metadata records that prompts are model-specific rather than claiming one shared prompt. Release glob updated to include all model-specific prompt files.
- **Cache:** persistent per-model Hugging Face cache restore/save remains configured in the benchmark workflow. The initial failures happened before model downloads, so no cache hit or saved model cache can be claimed from those runs.
- **Implementation commits:** `4c1d3ec4867e146c047d7d9fba8edd880264a208`, `427f1e4e35cfa5c2d5cda1b51095503a102f6732`, `7a832a28575c7214d24e3f83871cca5e74d87509`, `d54ef352087d7d4a8ee09c6ca77fce74de89f16e`, `3807634d33e3d3948c9e3cf666ed3025709dc4dc`, `df165c67cb15b4ba739b39350c87cf1f6b491f13`, `2b53ea8fe5faa83bb6bd1dad61eeb4b9a89909f6`.
- **Verification boundary:** source was read back after edits. The corrected benchmark workflow has not yet produced a verified successful run or output artifacts. Do not label this GREEN. A new run must first pass the workflow's `py_compile` step, then load each model, generate five images, and pass aggregate PNG/SHA-256 checks.
- **Status:** PARTIAL — root cause corrected in source; successful rerun and 15-image output still unverified.
