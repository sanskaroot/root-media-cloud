# Wan 2.2 Modal.com Production Register — Verified Pipeline & Cost Benchmark

> **Status:** **VERIFIED & ACTIVE** (`2026-12-31`)  
> **Scope:** Low-cost vertical video generation using `Wan-AI/Wan2.2-T2V-A14B-Diffusers` + `lightx2v/Wan2.2-Lightning` (4-step dual LoRA) on Modal H100, paired with **Maya2 cloned Hindi voice (`sanskaroot-voice-v1`)** + **GitHub Actions mastering & Release publishing**.

---

## 1. Architecture & Why It Works (Zero Re-Download, Zero Idle Servers)

1. **One-time CPU Model Download (`wan22-models` Modal Volume):**
   - Cached ~72 GB (`Wan-AI/Wan2.2-T2V-A14B-Diffusers` + `Wan2.2-T2V-A14B-4steps-lora-250928/{high,low}_noise_model.safetensors`).
   - Downloaded on **CPU-only** (4 cores, 8 GB RAM) to avoid paying H100 rates during download (~`$0.04` total vs ~`$0.72` on H100).
   - Modal Volume storage is **FREE up to 1 TiB/month** (`$0.09/GiB/month` above 1 TiB).
   - Always pass `--skip-download` on future runs.
2. **Warm H100 Batch Video Generation (`tools/wan22-modal/wan22_doc_1min.py`):**
   - Uses `WanPipeline` (`torch.bfloat16`) + `AutoencoderKLWan` (`torch.float32`).
   - Dual LoRA loading:
     - `high_noise_model.safetensors` → `load_into_transformer_2=False`
     - `low_noise_model.safetensors` → `load_into_transformer_2=True`
     - `pipe.set_adapters(["high", "low"], adapter_weights=[1.0, 1.0])`
   - Encodes **all prompts up front**, then moves `pipe.text_encoder` to CPU (`~11.4 GB` VRAM freed) so both 14B MoE experts stay warm inside the 80 GB H100 (`73.2 GB` peak VRAM).
   - Resolution must be divisible by `16` → use **`352×640`** (not `360×640`).
   - Settings: `81 frames` @ `16 fps` (~5.0s/clip), `num_inference_steps=4`, `guidance_scale=1.0`, `flow_shift=3.0`.
   - Saves clips + stitched `wan22_doc_raw_352x640.mp4` (`~3.8 MB` for 60.7s) to `wan22-outputs` Volume.
   - **Important:** Wan 2.2 generates **silent video only** — always pair with Maya2 voice + ambient audio!
3. **Modal → GitHub Transfer & Final Voiced Mastering (`tools/wan22-modal/build_wan22_doc_voiced.py`):**
   - **How the video moves from Modal to GitHub (no persistent server needed):**
     1. Pull compact raw MP4 from Modal Volume via `modal volume get wan22-outputs <run_id>/wan22_doc_raw_352x640.mp4 ...` (`~3.8 MB`).
     2. Commit the compact raw MP4 + scripts to `sanskaroot/root-media-cloud` (`git push origin main`).
     3. Trigger GitHub Actions workflow `.github/workflows/wan22-doc-1min-voiced.yml` (`workflow_dispatch`).
     4. Inside GitHub Actions (free CPU runner):
        - Calls deployed Maya2 endpoint (`MODAL_VOICE_URL` + `MODAL_VOICE_API_KEY`, `seed=42`) to synthesize 12 Hindi narration lines aligned to 5.0s slots.
        - Applies `master_broadcast_voice` studio EQ + synthesizes warm ambient drone pad, mixes & normalizes to **`-14.0 LUFS`**, `AAC 192 kbps`.
        - Upscales `352×640 @ 16fps` → **`1080×1920 @ 30fps`** (`lanczos` + `unsharp=3:3:0.35:3:3:0.0`, H.264 `yuv420p`, `preset=slow`, `crf=18`).
        - Publishes final MP4 directly to **GitHub Releases** via `GITHUB_TOKEN` (permanent direct download link, **zero server cost**).
   - **Note on temporary web servers:** Never leave Modal download web endpoints running — stop immediately with `modal app stop <app-name>` if ever used. Use **GitHub Releases** for permanent direct MP4 links.

---

## 2. Verified Live Benchmarks (Modal H100 SXM5 = `$0.001192/sec`)

| Run | Clips | Resolution | Load + Encode | Avg / 5s Clip | Total GPU Time | Total H100 Cost | Peak VRAM | Modal Run |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `mini_3clips_360p` | 3 (15s) | `352×640` | `103.6s` | `11.09s` (`~$0.013`) | `137.41s` | **`$0.1638`** (~₹15.4) | `73.19 GB` | `ap-kBHrnvwNeo9rD8vL6UaJNq` |
| `doc_1min_360p_to_1080p` | 12 (60.7s) | `352×640` → `1080×1920` | `111.22s` | **`9.19s`** (`~$0.0108`) | `242.32s` | **`$0.2888`** (~₹27) | `73.20 GB` | `ap-cjxlThdioExc1zXeZPXGJT` |

- **`$30/month` free Modal Starter credit capacity (measured):**
  - Warm H100 render only: **~2,700+ clips (5s)** (~225 min of footage)
  - Full 1-minute Shorts (including ~110s model load per batch): **~100+ full 1-min Shorts/month**

---

## 3. Verified Voiced Final Release (2026-12-31)

- **GitHub Commit:** `1710ab1` (`main`)
- **GitHub Actions Workflow:** `.github/workflows/wan22-doc-1min-voiced.yml`
- **Successful Run:** `https://github.com/sanskaroot/root-media-cloud/actions/runs/52898534532` (`conclusion: success`)
- **GitHub Release:** `https://github.com/sanskaroot/root-media-cloud/releases/tag/wan22-doc-1min-voiced`
- **Direct MP4 Download:** `https://github.com/sanskaroot/root-media-cloud/releases/download/wan22-doc-1min-voiced/wan22-doc-1min-voiced-1080x1920.mp4` (`30,741,323 bytes` / `29.3 MiB`)
- **Modal Apps Status:** All Wan 2.2 apps cleanly `stopped` (`wan22-doc-downloads`, `wan22-doc-1min-360p`, `wan22-lightning-batch-test`).

---

## 4. Gotchas / Mandatory Rules for Next Run

1. **Always use `--detach`** with `modal run` so local heartbeat blips never interrupt long jobs.
2. **Never call `pipe.enable_vae_tiling()`** directly on `WanPipeline` (`AttributeError` in `diffusers`); guard with `hasattr` if needed.
3. **Never rely on Wan 2.2 for audio** — it outputs silent video; always run `build_wan22_doc_voiced.py` (or equivalent Maya2 + BGM/SFX mux) before publishing.
4. **Keep raw transfer small** — transfer the compact `352×640` raw MP4 (`~3.8 MB`) into Git, let GitHub Actions upscale to `1080×1920 @ 30fps`, and publish the big final MP4 (`~29 MB`) only to **GitHub Releases**.
5. **Recommended future formula (Hybrid):** Use **`v7.4` HTML/SVG engine** for sharp UI/text/Hindi labels, **Wan 2.2** for 3–4 cinematic hero B-roll shots, and **Blender `bpy` (EEVEE on Modal L40S)** for 3D cutaways.

---

## 5. Howrah Bridge + Gutkha — 36 Hero-Word Loops (MP4 + Animated WebP) & Voiced Assembly (`2027-01-01`)

> **Status:** **COMPLETE & VERIFIED**  
> **Scripts:** `tools/wan22-modal/wan22_hero_words_webp.py` (Modal H100 batch, resume-safe) + `tools/wan22-modal/build_gutkha_hero_video.py` (scene-synced FFmpeg assembler)

### Process Followed (End-to-End)
1. **Deduplicated Hero-Word Selection:** Extracted **36 unique visual hero words/concepts** across all 11 scenes from `videos/howrah-bridge-gutkha-3d/voice-script.txt` and `storyboard.md` (excluding repeated tokens and connector words). Followed storyboard guardrails (no person spitting, no brands/logos, non-graphic medical illustration).
2. **Resume-Safe Modal H100 Render (`wan22_hero_words_webp.py`):**
   - Reused cached `wan22-models` Modal Volume (**zero re-download**).
   - Settings: `352×640`, **`33 frames` @ `16 fps`** (`~2.06s` GIF-style loop; satisfies Wan 2.2 `4k+1` frame rule), `num_inference_steps=4`, `guidance_scale=1.0`, `flow_shift=3.0`.
   - Dual output per word: raw **MP4** (for Blender/FFmpeg editing) + looping **Animated WebP** (24-bit color GIF replacement, `-q:v 72`, `-loop 0`).
   - Added resume-skip logic: skips any word whose `mp4/` + `webp/` pair already exists and is non-empty, and encodes prompts **only** for pending items.
   - Run 1 (`ap-2SIsiTWnmof5kmjn1c0VBF`): rendered words `01–14`, stopped on local cancel signal.
   - Run 2 (`ap-hI36VNxDk70wCWyFPFuw62`): skipped `14` existing words, rendered remaining `22` words (`15–36`) cleanly.
3. **Scene-Synced Voiced Assembly (`build_gutkha_hero_video.py`):**
   - Downloaded canonical Maya2 voiceover from GitHub Release **`howrah-bridge-3d-voice-v1`** (`voice_mastered.mp3`, `107.448s`, SHA-256 `be1f692e4508a3d6d30951f864368d5b72bbdbf1918f5f575be77d5dd2b3eb93`, **zero TTS regeneration**) + `voice_manifest.json`.
   - Mapped each scene's hero-word clips to that exact scene's audio duration (S01: 5, S02: 3, S03: 3, S04: 6, S05: 3, S06: 3, S07: 1, S08: 4, S09: 2, S10: 3, S11: 3).
   - Smooth slot pacing: trim (`<=1.0×`), gentle slow-motion (`1.0–1.75×`), or forward+reverse boomerang loop (`>1.75×`) so there are no frozen frames or harsh jumps.
   - Upscaled `352×640 @ 16fps` → **`1080×1920 @ 30fps`** (`lanczos` + `unsharp=3:3:0.35:3:3:0.0`), H.264 `yuv420p`, `AAC 192 kbps @ 48 kHz`, `+faststart`.

### Verified Live Benchmark & File-Size Findings (`gutkha_hero_words_36_webp`)

| Metric | Value |
| :--- | :--- |
| **Total hero words** | **`36 / 36`** (`14` skipped + `22` newly rendered on resume) |
| **Resolution / length** | `352×640`, `33 frames` @ `16 fps` (`2.06s` / clip = `74.2s` raw AI footage) |
| **Model load + encode** | `109.22s` (encode: `11.29s`) |
| **Avg speed / word** | **`3.62s`** GPU gen + **`~0.79s`** WebP convert = **`4.41s`** total |
| **Resume H100 run (22 words)** | `206.21s` (~`3.4 min`) = **`$0.2458`** (~₹21) |
| **Marginal cost / word** | **`$0.00526`** (~**45 पैसे / word**) |
| **Estimated single-run 36 words** | **`$0.3194`** (~₹27–₹28) |
| **Peak VRAM** | `73.23 GB` |
| **All 36 MP4s total size** | **`3.47 MB`** (~99 KB / word) |
| **All 36 Animated WebPs total size** | **`17.32 MB`** (~493 KB / word — **5× larger than MP4**) |

### 1-Min Batch vs 36 Hero-Words Comparison

| Comparison | `1-min batch` (12 × 5.06s) | `36 Hero-Words` (36 × 2.06s) |
| :--- | :---: | :---: |
| **Total AI footage generated** | `60.7s` | `74.2s` |
| **Final voiced video duration** | `60.7s` | **`107.4s`** |
| **Single-run H100 cost** | `$0.2888` (~₹25) | `$0.3194` (~₹27–₹28) |
| **Marginal cost / generated sec** | `~$0.0021/s` | `~$0.0021–0.0025/s` |
| **Best use case** | Slow cinematic establishing shots | Fast-paced Shorts/Reels explainers & reusable word assets |

### Outputs & Artifacts
- **Modal Volume:** `wan22-outputs/gutkha_hero_words_36_webp/{mp4,webp,summary.json}` (`36` MP4 + `36` WebP).
- **Local summary:** `tools/wan22-modal/outputs/gutkha_hero_words_36_webp/summary.json`.
- **Final voiced MP4 (`ffprobe` verified):** `tools/wan22-modal/outputs/gutkha_hero_words_36_webp/howrah_bridge_hero_words_voiced_1080x1920.mp4` (`H.264 1080×1920 @ 30fps`, `AAC 48 kHz`, **`107.416s`**, **`41.80 MiB`** / `43,830,913 bytes`).
- **GitHub Actions Workflow:** `.github/workflows/gutkha-hero-words-release.yml` (reuses `howrah-bridge-3d-voice-v1` + 36 committed raw MP4s, publishes to GitHub Release via `GITHUB_TOKEN`).
- **GitHub Release:** `https://github.com/sanskaroot/root-media-cloud/releases/tag/gutkha-hero-words-preview-v1`
- **Direct MP4 Download:** `https://github.com/sanskaroot/root-media-cloud/releases/download/gutkha-hero-words-preview-v1/howrah_bridge_hero_words_voiced_1080x1920.mp4`
- **Modal Run IDs:** `ap-2SIsiTWnmof5kmjn1c0VBF` (words 01–14), `ap-hI36VNxDk70wCWyFPFuw62` (words 15–36 resume).

