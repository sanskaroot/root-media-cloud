# Master Cinematic Explainer Benchmark v4 — Anti-Template Leap

**Date:** 2026-12-26  
**Repository:** `sanskaroot/root-media-cloud`  
**Status:** **REGISTERED — MANDATORY STANDARD FOR ALL FUTURE VIDEOS**  
**Triggered By:** Honest user review after rendering `Chapter 3 v2`, `Topic 4 v3`, and `Claude AI Masterclass`.

---

## 1. Honest Retrospective — Why v2 / v3 Plateaued

Even though backgrounds, themes, and JSON content changed between videos, the **underlying engine and visual shell stayed identical**:
1. **Repeated Shell:** Same top pill bar, same flat geometric SVG character on the left (or circular PiP), same bottom dark caption strip on every single scene.
2. **Static Card Grids:** Content was forced into the same card/table boxes where only a yellow/gold border moved from card to card — no true scene-specific storytelling choreography.
3. **Missing Motion Craft:** No live character-by-character typing, no self-drawing SVG flowcharts/arrows, no ticking number counters, no before/after wipe sliders, no lock→unlock reveals, no full-screen kinetic typography cuts.
4. **Approximate Sync:** Cue timings were estimated from word counts instead of real `edge-tts` `WordBoundary` timestamps.
5. **Missing Sound Design:** Narration only — no transition whooshes, pop/click accents, checkmark chimes, or subtle ducked background bed.
6. **Delivery Friction:** Actions artifacts require ZIP download + login; binary uploads to `uploads.github.com` must happen **inside the GitHub Actions runner** using its native `GITHUB_TOKEN`.

---

## 2. v4 Mandatory Upgrade Standard (Non-Negotiable Rules)

### A. Anti-Template Rule — Unique Scene Composition
Every scene must be composed **for its specific idea**, not poured into one reusable card shell:
- **Hook Scene (`0:00`):** Full-screen kinetic typography, bold numeric counters, rapid 2–3s visual beats, **no sidebars or generic card rows**.
- **Prompt / Code / Demo Scenes:** Real **character-by-character typing animation**, syntax/keyword highlights, and **Before → After split wipe** transitions.
- **Concept / Process Scenes:** Self-drawing **SVG arrows & expanding flowcharts**, animated icons, and visual cause-and-effect sequences.
- **Safety / Secret Scenes:** Dramatic zoom cuts, **lock → unlock anticipation** reveal, warning shield icons, and crisp callouts.
- **Dynamic Framing:** Vary shot scale and framing across consecutive scenes (wide, focused macro, split-screen, full-screen typography). Never pin the educator to the exact same left coordinate for an entire 13-minute film.

### B. Real Character & Visual Asset Upgrade
- **Retire** the repeated flat geometric SVG educator across unrelated videos.
- Choose per project:
  - **Custom high-craft generated artwork/illustrations**, OR
  - **Real presenter footage cutout** (when supplied by user), OR
  - **Clean character-free motion graphics** where typography, UI, and diagrams carry the story better.

### C. Exact Word-Level Audio Sync
- Capture real **`edge-tts` `WordBoundary` events** (or `whisper.cpp` timestamps) during TTS generation.
- Drive captions, kinetic keyword pops, typing cursors, and animation beats directly from measured timestamps — **never** from rough word-count ratios.

### D. Real Sound Design & Audio Mastering
- Include deterministic, royalty-free/synthesized SFX cues:
  - **Whoosh** on scene transitions
  - **Click / Pop** on key card/element reveals
  - **Digital Chime** on checkmarks / completed steps
- Optional subtle ambient music bed **ducked low under narration**.
- Final master normalized with FFmpeg: `-af "loudnorm=I=-14:TP=-1.5:LRA=11"`, AAC `192k`.

### E. Direct `.mp4` GitHub Release Delivery
- Add a native release upload step inside the GitHub Actions workflow (`permissions: contents: write`):
  ```bash
  gh release upload "<TAG>" "renders/<FINAL>.mp4" --clobber
  ```
  (Because GitHub's runner `GITHUB_TOKEN` has direct access to `uploads.github.com`, giving the user a clean one-click `.mp4` URL automatically on every run.)

---

## 3. Pilot-First Gate (Required Before Any Full Render)
1. **Never** generate a full 12–16 minute video blindly using a new engine.
2. First build a **2-minute pilot (e.g., Scenes 01–03)** demonstrating:
   - True visual variety across consecutive scenes (no repeated shell)
   - Live typing / drawing arrows / kinetic cuts
   - Real `WordBoundary` sync + SFX cues
3. Inspect snapshots **and** actual rendered video evidence.
4. Only after user approves *"yes, this is a real level-up"*, expand to the full documentary.

---

## 4. Previous Verified Delivery Evidence (Claude AI Masterclass v3)
- **PR #155:** Merged `2026-12-26T21:03:31Z` (https://github.com/sanskaroot/root-media-cloud/pull/155)
- **Run `52008547466`:** **SUCCESS** (https://github.com/sanskaroot/root-media-cloud/actions/runs/52008547466)
- **Artifact:** `claude-ai-masterclass-hindi-30fps` (ID `17936447133`, `145,688,345 bytes` ZIP)
- **Measured MP4 (`ffprobe`):** `779.18s` (~13.0 min), `74,551,838 bytes` (~71.1 MB), `1280×720`, `30/1 fps`, H.264 + AAC
- **Release Tag:** `claude-ai-masterclass-v1` (https://github.com/sanskaroot/root-media-cloud/releases/tag/claude-ai-masterclass-v1) — binary asset upload from remote plugin returned `HTTP 401` on `uploads.github.com`; moved to in-workflow `gh release upload` under v4 standard above.
