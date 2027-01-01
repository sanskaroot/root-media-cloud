# Kaggle Wan 2.1 T2V 1.3B Pilot Register

**Date:** 2027-01-01  
**Branch:** `feat/kaggle-wan21-t2v-pilot`  
**Scope:** Prepare a mobile-friendly Kaggle Notebook for a bounded Wan 2.1 T2V 1.3B GPU feasibility pilot. This is an experimental research route and does not replace the registered Wan 2.2 + Modal H100 production pipeline.

## Register-first decisions

- Model: `Wan-AI/Wan2.1-T2V-1.3B`.
- First run: one GPU, three short prompt tests; do not assume two T4 cards combine VRAM.
- Hardware: detect the actual accelerator with `nvidia-smi`; use FP16 on T4 (compute capability 7.5; no native BF16), and record actual memory.
- Resolution: start at the model's documented 480p landscape profile (832×480); do not claim portrait 9:16 support without a separate validated configuration.
- Memory: use Diffusers CPU offload and conservative frame count; record OOM and peak VRAM. The model card's ~8.19GB estimate is not a guarantee; Diffusers documentation reports a higher practical estimate.
- Output: per-clip MP4, JSON manifest, timings, environment/hardware report and a ZIP of generated pilot outputs in `/kaggle/working`.
- Resume: skip only a clip with a non-empty MP4 that passes ffprobe; write a manifest checkpoint after each clip.
- No automatic GitHub Release upload in the first version. No GitHub token, Kaggle secret, external credential, paid provider or new billing setup.
- Two-T4 parallel worker mode is deferred until the single-GPU pilot is verified. Two cards do not provide one pooled 32GB memory space.
- Kaggle quota is floating; actual available quota and accelerator choices in the user's account are authoritative.
- Kaggle Terms of Use restrict use to internal/personal/non-commercial use unless otherwise permitted in writing. Therefore, do not use Kaggle outputs for monetized/commercial Root Media Cloud production without written permission. Continue using the already registered authorized production route for commercial deliverables.

## Acceptance gates

1. Notebook is valid JSON and opens as an `.ipynb`.
2. First cells explain Kaggle settings: Internet ON, GPU accelerator selected, and run all.
3. Runtime preflight reports Python, PyTorch, CUDA, GPU model, VRAM, free disk and package versions.
4. Three prompt rows are processed independently with durable per-clip manifest updates.
5. Each generated MP4 is non-empty and ffprobe-readable; no clip is counted complete from a started process alone.
6. Summary records generation time, peak VRAM if available, file size, dimensions, frame rate and failures.
7. Notebook can be imported/opened from repository in Kaggle; exact account-specific Kaggle execution has not yet been tested.

## Implementation record

- REGISTER FIRST: this register was committed before notebook implementation.
- IMPLEMENTED: `notebooks/kaggle/wan21_t2v_13b_pilot.ipynb` (13 cells; 6 executable cells) and `notebooks/kaggle/README.md` (import/run guide plus one-click Kaggle import URL).
- INTEGRATED: three-prompt Wan 2.1 1.3B pilot; 832×480, 33 frames @ 16fps, FP16, FP32 VAE baseline, CPU offload, ffprobe validation, per-clip manifest checkpoints and ZIP export. GPU 0 only; no pooled dual-GPU assumption.
- REUSED: Kaggle-provided PyTorch/CUDA; public Hugging Face model download. No Modal or Wan 2.2 production assets changed.
- TEST EVIDENCE: GitHub readback succeeded; notebook JSON parses as nbformat 4, with 13 cells and 6 code cells. Notebook/README paths and content were read back from branch. No Kaggle execution, model load, MP4 generation or visual QC has been performed yet.
- SECURITY & EXECUTION-BOUNDARY: no credentials, secrets, GitHub token, Release upload, paid provider or new billing. Kaggle is research-only pending written commercial-use permission.
- SHA: register-first commit `bdacb231ebc9665ae32f8e8151403548208ab4f3`; master register commit `87b44e4a23a3eaf4043ad95d96020b739041aa13`; notebook commit `ccf1eb118c5117b22a227e162a78176127a3298a`; README commits `bc1ac10535b1f8e44c95dca856764c6a1b64a05e` and `d190f777bfc8ad2a9fe21445e723eb72ce3230b5` (direct Kaggle import link).
- BLOCKERS: one-time Kaggle import and GPU execution in the user's Kaggle account; actual runtime compatibility/performance and visual QC remain unverified.
- STATUS: PARTIAL — repository notebook is ready; actual Kaggle GPU run is pending.
