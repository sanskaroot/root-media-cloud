# Master Explainer Engine Benchmark v4.2 — Rapid-Cut World-Level Standard

**Date:** 2026-12-27  
**Repository:** `sanskaroot/root-media-cloud`  
**Status:** **LOCKED ACTIVE STANDARD (SUPERSEDES v4.1 FULL STATIC BUILD)**  
**Golden Visual Quality Reference:** `explainer-engine-v4/sample-10s/` (4 distinct kinetic beats in 10s — **1 cut every ~2.5s**)

> **MANDATORY RULE #0 — READ BEFORE EVERY VIDEO:**  
> Before writing a single line of video code, storyboard, or workflow YAML, **every human and AI agent MUST read `REGISTER.md` (Golden Hard Rules) and this latest benchmark document completely.** Building a video without reading the latest benchmark is strictly prohibited.

---

## 1. Honest Audit Report — Why `claude-full-v4-1` (Run `#52034341433`) Failed Quality

| Metric | `sample-10s` (User Approved) | `claude-full-v4-1` (REJECTED — Static) |
|---|---|---|
| **Cut / Visual Change Interval** | **Every `2.3–2.6s`** (4 shots in 10s) | **Every `37–68s`** (only 16 shots in 14 min!) |
| **Motion After Entrance** | Continuous action for the entire 10s (timer, arrow, typing, cursor click, checkmarks) | Entrance finished in **`~1.8–2.5s`**; remaining **`40–65s` completely DEAD/STATIC** |
| **Camera Angle / Punch Zoom** | Punch zoom (`1.0→1.12`), light sweep on every cut, varied framing | Only **1 light sweep at `0.08s`** across the whole 66s scene; zero camera cuts |
| **Audio (Azure `centralindia`)** | Working (`560 chars`) | Working (`8,677 / 450,000 chars`, ~1.9% of F0 free tier) |

**Root Cause (One Line):**  
While fixing the pilot's voice-overlap bug, we grouped **entire 40–68 second paragraphs into a single static HTML layout** whose animation ended after ~2 seconds, turning the video into a frozen slideshow.

**Lesson:** Fixing audio overlap must **NEVER** sacrifice visual pacing or shot density.

---

## 2. World-Level v4.2 Mandatory Fixes (Non-Negotiable)

### A. Sentence-Level Rapid Cuts (Hard Cap: `≤ 5.0s` per Shot)
- **Never** leave one layout on screen for 10s, 30s, or 60s.
- A **14-minute video** must contain **~150–200 distinct kinetic shots** (each **`2.5–5.0s`** long — hard cap **`5.0s`** unless explicitly split into multi-beat sub-shots).
- Every sentence or key phrase triggers a **fresh visual cut or camera angle change**.

### B. Mandatory Virtual Camera Rig & Continuous Motion
Every single shot must include:
1. **Camera Motion:** Smooth `punch-in zoom (1.0 → 1.08/1.12)`, `lateral pan/drift`, or alternating shot scale (`wide ↔ close-up ↔ split-screen`).
2. **Cut Transition:** `light-sweep` + synthesized `whoosh` SFX on shot changes (never monotonous static cuts).
3. **Active Foreground Action:** At least one continuous visual event throughout the shot — ticking counter, live character-by-character typing, moving mouse cursor + click, self-drawing SVG arrows/flowcharts/checkmarks, glowing highlight pulse, or animated kinetic word reveals.

### C. Audio Architecture — Zero Overlap + Single Consistent Speaker
- Generate **one short Azure `hi-IN-SwaraNeural` MP3 per sentence/beat** (strictly sequential — measured with `ffprobe`).
- For long sentences (`> 5.0s`), split the **visuals** into 2+ rapid `2.5–4.0s` sub-shots **playing smoothly under that single sentence's audio** — so audio stays seamless & natural while visuals keep cutting every 2.5–4 seconds!
- Keep consistent warm single-speaker prosody (`general` style, gentle `±1–3%` rate/pitch variation — no jarring voice shifts).
- Stay strictly inside **Azure F0 Free Tier (`500,000 chars/month`)** with hard safety cap at **`450,000 chars/month`** (`azure_tts.py`). Auto-fallback to free `edge-tts` if needed.
- Mix synthesized SFX (`whoosh`, `pop`, `chime`) cleanly and normalize final output to **`-14 LUFS`, `AAC 192k`**.

### D. Fail-Closed Anti-Static-Frame QC Gate (Required in CI)
Every production GitHub Actions workflow **MUST** run an automated FFmpeg motion audit before publishing to GitHub Releases:
- Sample frame differences across the rendered MP4 at `1 fps`.
- **Fail the build** if any window longer than **`4.0 seconds`** is effectively static (mean pixel delta below threshold).
- Never publish or label a video "complete" if it fails the anti-static gate.

### E. Pilot-First Gate (Always Verify Before Full Render)
1. Build the **first `60 seconds`** (~15–20 rapid-cut kinetic shots, every 3–4s a brand-new cut + camera angle + Azure voice + SFX + Anti-Static QC pass).
2. Inspect contact sheet + deliver direct `.mp4` Release link.
3. Get user confirmation (*"yes, this beats `sample-10s`!"*) **before** rendering the full 14-minute documentary.

---

## 3. Golden Hard Rules Quick Checklist (Pre-Flight Before Every Video)
- [ ] Read `REGISTER.md` + this latest v4.2 benchmark completely first (**Rule #0**).
- [ ] Never commit `.mp4`, `.mov`, raw audio, or `renders/` to Git (**Rule #1**).
- [ ] Publish final `.mp4` directly from GitHub Actions via `gh release upload` (**Rule #2**).
- [ ] Set `retention-days: 3` on temporary Actions artifacts (**Rule #3**).
- [ ] Keep Azure usage strictly under `450,000 chars/month` F0 free tier (**Rule #6**).
- [ ] **No shot longer than `5.0s`** without a visual cut / camera angle change (**Rule #7**).
- [ ] **Zero audio overlap** + consistent single-speaker tone (**Rule #8**).
- [ ] **Anti-Static-Frame QC gate passes** before uploading final Release MP4 (**Rule #9**).
