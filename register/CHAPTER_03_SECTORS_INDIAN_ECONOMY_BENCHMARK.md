# Chapter 3 — Sectors of the Indian Economy (Build & Final Benchmark Report)

**Date:** 2026-12-26  
**Repository:** `sanskaroot/root-media-cloud`  
**Official Reusable SOP:** `register/MASTER_EDUCATIONAL_VIDEO_BENCHMARK.md`  
**Status:** **v2 RENDERED, USER-APPROVED & LOCKED AS OFFICIAL FINAL BASELINE BENCHMARK**

---

## v1 Baseline (Silent 15-Clip Draft)
- **Project:** `videos/chapter-03-sectors-of-indian-economy/`
- **Workflow:** `.github/workflows/chapter-03-sectors-indian-economy.yml`
- **PR #148:** Merged `2026-12-25T17:10:56Z` (15 modular 10s clips, dark theme, Three.js + GSAP + HyperFrames).
- **Run `51820012156`:** Failed because `hyperframes render` requires a project directory with `index.html` instead of a single `.html` path (all 15 clips passed lint with **0 errors, 0 warnings**).
- **PR #149:** Merged `2026-12-26T01:29:06Z` (fixed workflow loop to copy each `clip-${i}.html` → `index.html` and invoke `hyperframes render .`).
- **Run `51877700337`:** **SUCCESS** — Artifact ID `17884776817`, `chapter-03-sectors-indian-economy`, `26,974,275 bytes` (~25.7 MiB).

---

## v2 Official Final Baseline (Nature Theme + Upgraded Educator + Full Indian TTS)
- **Project:** `videos/chapter-03-sectors-v2/` (18 audio-synced scenes covering 100% of Topic 3)
- **Workflow:** `.github/workflows/chapter-03-sectors-v2-tts.yml`
- **PR #151:** Merged `2026-12-26T01:58:17Z` (https://github.com/sanskaroot/root-media-cloud/pull/151)
- **Run `51880836367`:** **SUCCESS** (https://github.com/sanskaroot/root-media-cloud/actions/runs/51880836367)
  - Artifact ID: `17885984250`
  - Artifact Name: `chapter-03-sectors-indian-economy-v2`
  - Artifact Size: **`127,407,507 bytes` (~121.5 MiB)**
- **Key Upgrades Achieved:**
  - [x] Light, fresh daylight theme with high-contrast readable cards
  - [x] Larger, bolder typography + bottom live narration caption strip
  - [x] Nature-inspired animation (sun rays, rolling emerald hills, deterministic floating Three.js leaves & golden pollen motes)
  - [x] Upgraded expressive Indian female educator character (tailored teal-emerald blazer, gold leaf brooch, jhumkas, pointer, blinking, breathing, speaking lip-sync)
  - [x] Full script narrated via Indian neural TTS (`edge-tts` `en-IN-NeerjaNeural`, rate `-4%`)
  - [x] Audio-driven dynamic scene durations measured via `ffprobe`
  - [x] Deterministic caption, educator, and `.active-cue` card highlight sync
  - [x] FFmpeg loudness normalization (`-14 LUFS`, AAC `192k`)
