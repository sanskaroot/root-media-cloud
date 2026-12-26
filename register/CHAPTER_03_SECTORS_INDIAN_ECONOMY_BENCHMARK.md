# Chapter 3 — Sectors of the Indian Economy (Master Benchmark Register)

**Date:** 2026-12-26  
**Repository:** `sanskaroot/root-media-cloud`  
**Project Folder:** `videos/chapter-03-sectors-of-indian-economy/`  
**Workflow:** `.github/workflows/chapter-03-sectors-indian-economy.yml`  
**Status:** v1 **RENDERED & VERIFIED** on GitHub Actions; v2 **UPGRADE REQUIREMENTS REGISTERED** (Master Benchmark).

---

## 1. How v1 Was Built (Architecture & Production Report)

1. **Format & Engine Stack**
   - Resolution & Framerate: `1280×720` (16:9 landscape), `24 fps`, H.264/yuv420p.
   - Core Libraries: **Three.js `0.160.0`** (deterministic 3D stage & camera parallax), **GSAP `3.14.2`** (`paused: true` timeline registered on `window.__timelines.root`), and **HyperFrames `0.10.72`** (headless Chrome frame-by-frame capture & lint).
   - Assembly: **FFmpeg** concat demuxer combining all 15 clips into a single `150s` master MP4.

2. **Modular 15-Clip Structure (100% Chapter Coverage)**
   - `storyboard.md` — Beat-by-beat plan with camera continuity across all 15 clips.
   - `shared/studio.css` — Dark studio theme, ~38% translucent glass panels, typography & progress bar.
   - `shared/studio-engine.js` — Reusable Indian female educator SVG rig, Three.js lighting/grid/particle setup, and deterministic GSAP/Three.js sync loop (no `Math.random` or auto-running `requestAnimationFrame`).
   - `clip-01.html` to `clip-15.html`:
     - **Clip 01:** Intro & 5 Economic Sectors (`Primary`, `Secondary`, `Tertiary`, `Quaternary`, `Quinary`)
     - **Clip 02:** Primary Sector (Role & Importance)
     - **Clip 03:** Secondary Sector (Role & Importance)
     - **Clip 04:** Tertiary Sector (Role & Importance)
     - **Clip 05:** Quaternary & Quinary Sectors
     - **Clips 06–08:** All 16 Revolutions in Primary Sector (detailed cards + summary table data)
     - **Clip 09:** GDP Contribution of Sectors (`1950-51` to `2021-22`, 10 years animated bar chart)
     - **Clip 10:** Employment Growth Rate in Secondary Sector (`1960s-70s` to `2020s`)
     - **Clips 11–12:** All 10 Sunrise Sectors of India
     - **Clip 13:** Organised vs Unorganised Sectors Comparison
     - **Clips 14–15:** All 6 Practice MCQs, Hints & Solutions + Series Outro

3. **Delivery & CI/CD Evidence**
   - **PR #148 (Initial series & workflow):** Merged `2026-12-25T17:10:56Z`.
   - **Run #51820012156 (Attempt 1):** Failed during render step — all 15 clips passed `hyperframes lint` (**0 errors, 0 warnings**), but `hyperframes render` required a project directory containing `index.html` instead of a single `.html` file path.
   - **PR #149 (Fix):** Updated workflow loop to copy each `clip-${i}.html` to `index.html` and invoke `hyperframes render .`. Merged `2026-12-26T01:29:06Z`.
   - **Run #51877700337 (Attempt 2):** **SUCCESS** (`https://github.com/sanskaroot/root-media-cloud/actions/runs/51877700337`).
     - Artifact ID: `17884776817`
     - Artifact Name: `chapter-03-sectors-indian-economy`
     - Artifact Size: `26,974,275 bytes` (~25.7 MiB) — contains all 15 individual MP4 clips and the concatenated `chapter-03-sectors-indian-economy-full.mp4`.
   - **Visual QC (Pre-render snapshots):** Inspected rendered PNG snapshots for `clip-01.html` and `clip-09.html` locally via `hyperframes snapshot`.

---

## 2. User Feedback & Master Benchmark v2 Requirements

The user reviewed the rendered output, praised the animations and overall execution, and locked the following **mandatory improvements for v2 and the Master Benchmark standard**:

| # | Area | v1 Baseline | v2 Master Benchmark Requirement |
|---|---|---|---|
| 1 | **Color Theme & Readability** | Deep dark navy studio (`#060d1a`) | **Lighter, crisp background & balanced contrast** so all text reads effortlessly with zero visual strain. |
| 2 | **Typography / Font Size** | 12.5px–20px card copy, 38px–48px titles | **Larger, bolder font sizes** across cards, tables, labels, and headlines for instant student legibility (especially on mobile/tablet). |
| 3 | **Visual Aesthetic & Freshness** | Tech/grid sci-fi studio aesthetic | **Nature-inspired motion & accents** (soft daylight/sky tones, organic foliage/leaves, sunlight rays, subtle breeze parallax) to give the video a fresh, inviting feel (*ताजगी*). |
| 4 | **Educator Character Design** | Simple flat geometric SVG avatar | **High-craft, expressive, attractive educator character** with natural proportions, warm styling, and rich teaching gestures (pointing, blinking, lip-sync/head nods) who actively teaches on screen. |
| 5 | **Narration / TTS Voice** | Silent visual master | **Indian-accent TTS narration** (e.g., neural Indian English/Hindi voice via free Edge TTS) generated directly from the chapter script. |
| 6 | **Full Script Coverage** | Condensed key-point labels inside 10s clips | **Read and explain the ENTIRE provided script completely** — every bullet point, revolution, table row, insight, and MCQ solution explained clearly without skipping. |
| 7 | **Dynamic Video Duration** | Fixed `10.0s × 15 = 150s` | **Audio-driven duration** — total video length and per-scene duration must match the actual TTS narration length (*जितना समय script पढ़ने में लगे*). |
| 8 | **Audio–Script–Visual Sync** | Fixed manual GSAP timestamps | **Exact sync between spoken audio, on-screen text, and animations** using word/sentence timestamps (e.g., Whisper.cpp / TTS boundary timings) so every keyword, bar, card, and highlight animates right when it is spoken. |

---

## 3. Next Implementation Checklist (v2)
- [ ] Prepare complete teaching narration script (`narration-script.txt`) covering 100% of Topic 3 content cleanly.
- [ ] Generate Indian-accent TTS audio + sentence/word timing JSON in GitHub Actions (free Edge neural voice).
- [ ] Redesign `shared/studio.css` with a bright, light, nature-inspired daylight palette and enlarged readable typography.
- [ ] Upgrade the educator character rig in `shared/studio-engine.js` with refined illustration, natural gestures, blinking, and speaking animation synced to audio.
- [ ] Add nature-inspired 3D/SVG ambient elements (soft sky gradients, floating sunlit motes/leaves, gentle breeze motion).
- [ ] Drive every scene's `data-duration` and GSAP timeline cues directly from measured TTS timestamps.
- [ ] Run `hyperframes lint`, inspect visual snapshots for readability & contrast, render final MP4 with muxed audio (-14 LUFS loudness normalized), and verify QC.
