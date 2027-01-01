# SDXS 10-Prompt CPU Pilot — 2027-01-01

Status: REGISTERED / IMPLEMENTATION PENDING
Repository: sanskaroot/root-media-cloud
Branch: feat/sdxs-10-prompt-cpu-pilot-20270101
Model: rupeshs/sdxs-512-0.9-openvino (OpenRAIL++)
Runtime: OpenVINO CPU, 512x512, 1 inference step, guidance_scale=1.0
Batch policy: load model once, generate 10 prompts sequentially in one runner job.
Delivery: upload PNGs and logs to Actions artifact immediately after generation; publish preview Release before optional QC.
Safety: no paid compute, no Azure/Modal, no secrets, no changes to the existing FastSD, SDXL Turbo, or sd.cpp lanes.

## Why this pilot
The SDXS OpenVINO model card documents a one-step CPU-capable path via FastSD CPU and an OpenVINO Diffusers pipeline. The model repository is approximately 3.01 GB, so model download and Python dependency installation may dominate cold-start time. The reported sub-second benchmark elsewhere is not assumed to apply to GitHub's CPU runner.

## Ten fixed prompts
1. Cinematic photorealistic sunrise over the Himalayas, layered mountain silhouettes, golden atmospheric haze, natural colors, wide composition, no text, no watermark.
2. A highly detailed Bengal tiger standing in a misty green forest, natural wildlife photography, soft morning light, realistic fur, no text, no watermark.
3. A beautiful ancient Indian stepwell in Rajasthan, intricate sandstone geometry, warm late-afternoon sunlight, architectural photography, no people, no text.
4. A futuristic Indian smart city at blue hour, clean sustainable architecture, electric public transport, cinematic realism, no logos, no text.
5. A macro photograph of a honeybee on a purple flower, crisp pollen detail, shallow depth of field, natural daylight, no text, no watermark.
6. A small traditional fishing boat on a calm Kerala backwater, coconut palms reflected in water, monsoon-cloud light, cinematic landscape photography, no text.
7. A realistic red fox in a snowy pine forest, winter morning light, detailed fur, wildlife photography, no text, no watermark.
8. An elegant glass perfume bottle on a dark stone pedestal, premium studio product photography, controlled reflections, dramatic softbox lighting, no brand, no text.
9. A joyful Indian classical dancer in a graceful Bharatanatyam pose, richly detailed traditional costume, stage lighting, respectful cultural portrait, no text.
10. A dramatic view of Earth from low orbit with blue atmosphere and sunrise, scientifically inspired photorealism, crisp detail, no labels, no text.

## Acceptance criteria
- One model initialization for all 10 prompts.
- Exactly 10 non-empty 512x512 PNG files, one per prompt.
- Record per-image inference seconds, total generation seconds, dependency-install seconds, model-download seconds, model-load seconds, and workflow wall-clock.
- Upload images/logs/timing manifest as artifact immediately after generation.
- Publish preview Release before optional QC.
- Verify dimensions, file count, byte sizes, SHA-256 hashes, Actions run conclusion and Release asset URLs.
- Do not claim any timing or success until GitHub evidence exists.

## Known risk
Cold GitHub-hosted CPU runners are ephemeral; caching a multi-GB model may be slower or unavailable. This pilot records cold-start costs separately from steady-state per-image generation. If model loading or dependency setup fails, diagnose the exact failing step and retain logs.


## Implementation evidence (2027-01-01)
- Generator: `tools/sdxs-cpu/generate_batch.py` (one model load, ten sequential prompts).
- Workflow: `.github/workflows/sdxs-10-prompt-cpu-pilot.yml`.
- Generator commit: `792bf976ff49545e0d68ce02c58175de8488683b`.
- Workflow commit: `a1c052120090513199f349409aeffa0d74103c4c`.
- Register commit: `c4962ba9bd471b0b4634e4e9d9d015de65aa63ad`.
- Actions run: `53165663156` — https://github.com/sanskaroot/root-media-cloud/actions/runs/53165663156
- Last observed state: dependency installation in progress; model download and image generation had not started. No image or timing is claimed yet.
- Branch: `feat/sdxs-10-prompt-cpu-pilot-20270101`.

## Benchmark lock and comparative decision (2027-01-01)
- User's evaluation: SDXS output is currently preferred over the three previously tested lanes (FastSD baseline, SDXL Turbo, and sd.cpp + FLUX.2 Klein pilot). This is recorded as the user's visual-quality judgement, not an independently measured objective quality score.
- Measured SDXS CPU batch: 10 PNGs generated and saved in 34.263 seconds; mean 3.426 seconds/image; model load 4.85 seconds; model download approximately 22 seconds. One model initialization served the full batch.
- Prior measured generation+encode times: FastSD 203.51 seconds; SDXL Turbo 63.11 seconds. sd.cpp + FLUX.2 Klein has no verified successful generation timing in the evidence currently available, so no numeric three-way speed claim is made.
- Benchmark decision: SDXS OpenVINO CPU is the preferred 10-image PNG benchmark lane for Root Media Cloud prompt/image iteration, pending completion of the current corrected Release run. Keep FastSD, SDXL Turbo and sd.cpp experiments intact as comparison/fallback lanes; do not delete or overwrite them.
- Quality improvement strategy: iterate prompt craft, composition, lighting, subject specificity and negative constraints; compare the user's visual selections. Do not claim that prompt changes improve the model itself.
- Commercial-use gate: review the exact SDXS model card/license before commercial distribution; do not assume commercial clearance.

## GIF / motion experiment — planned
- A GIF is a sequence of frames, not a single still PNG. SDXS can generate source frames, but a coherent video-like animation requires temporal consistency between frames.
- First low-cost test: generate one SDXS keyframe, create a short 2–3 second camera-motion GIF (subtle push-in/pan) from that image using FFmpeg, and publish both source PNG and GIF to a separate preview Release. This tests the requested video-like motion without claiming true character/object animation.
- Follow-up only if the camera-motion test is acceptable: explore a multi-frame SDXS sequence with controlled prompt/seed variations and measure flicker/consistency. Do not replace the 10-PNG benchmark lane.
- Current run 53166041698 is still generating at the time of this register update. Preserve it; do not cancel.

## Benchmark lock — verified successful run (2027-01-01)
- User visually prefers SDXS over FastSD, SDXL Turbo and the sd.cpp + FLUX.2 Klein experiment. This is the user's qualitative judgement; no automated quality score is claimed.
- Successful corrected run: `53166041698`, commit `860ed93ca469822cbe94eee8c92eb645b6b2f2a1`.
- Release: https://github.com/sanskaroot/root-media-cloud/releases/tag/sdxs-10prompt-preview-3
- Media artifact: https://github.com/sanskaroot/root-media-cloud/actions/runs/53166041698/artifacts/18412890731
- QC artifact: https://github.com/sanskaroot/root-media-cloud/actions/runs/53166041698/artifacts/18412547538
- Verified: 10 PNGs, each 512x512, SHA-256 manifest recorded, Release and artifacts published.
- Measured run #3: model load 4.32 seconds; batch generation+save 21.19 seconds; per-image generation+save 1.963–2.969 seconds. This supersedes the initial 34.263-second batch measurement.
- Benchmark status: GREEN for 10-image PNG generation and Release delivery. SDXS is the preferred image-generation benchmark lane. Older lanes remain unchanged as fallbacks/comparisons.
- GIF pilot is separate. A 3-second 24-fps camera push-in is being tested from one SDXS keyframe. This is camera motion, not genuine object animation. Corrected FFmpeg filter graph commit: `54aabd5790a5f0a675b0014f059ce4362583e7c2`; corrected workflow run #2: `53166582042` (pending at register update).