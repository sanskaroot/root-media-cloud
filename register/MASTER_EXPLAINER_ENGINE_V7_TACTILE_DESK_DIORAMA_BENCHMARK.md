# Master Explainer Engine Benchmark v7.0 — Tactile 3D Desk Diorama 9:16 Reel Standard (REVERSE-ENGINEERED FROM `videoplayback.1.mp4`)

> **Status:** **ACTIVE ULTIMATE 9:16 REEL BENCHMARK** (`2026-12-28`, User-approved after `videoplayback.1.mp4` reverse-engineering).
> **Applies To:** Ultra-high-retention `9:16` Vertical Reels (`720×1280` or `1080×1920`, `30 fps`), turning abstract/tech/finance scripts into **physical tactile objects arranged on one continuous walnut-wood desk** with **fast motion-blur camera flythroughs + live micro-animations + Modal cloned user voice**.
> *(Companion Standards: `v6.2` (`Y7`) for 16:9 long-form editing; `v6.0` (`Y6`) for 9:16 photorealistic science/safety 2.5D layered reels.)*

---

## 1. Quantitative Reference Breakdown (`videoplayback.1.mp4`)

| Metric | Measured `videoplayback.1.mp4` Baseline | v7.0 Target Spec |
|---|---|---|
| **Aspect & FPS** | `9:16` Vertical (`480×854`, `30 fps`, `34.37s`) | `720×1280` (or `1080×1920`), `30 fps` H.264 + AAC |
| **Cut Cadence** | `13` cuts across `34.37s` (**`avg = 2.64s`**) | Strictly `1.8s–3.5s` per desk prop stop (never `> 5.0s`, Rule #7) |
| **Motion Intensity (`1 fps`)** | **`avg = 56.09`**, **`min = 26.22`**, `max = 91.05`, `0` static secs | `mean_abs_diff_avg ≥ 25.0`, `mean_abs_diff_min ≥ 5.0`, `max_consecutive_static_seconds == 0` (Rule #9) |
| **Voice & Mix** | Tight rapid-paced Hinglish storytelling | User's **Modal Cloned Voice** (`explainer-engine-v6/voice-clone-modal/`) + Broadcast EQ + ducked BGM + tactile mechanical SFX (`click`, `switch-snap`, `split-flap`, `whoosh`, `paper-flip`) mastered to **`-14.0 LUFS`** |

---

## 2. The 6 Visual & Technical Pillars of `v7.0` Tactile Desk Diorama

1. **One Continuous Walnut-Wood Desk World (No Black Void Cuts):**
   - Color system: Warm Walnut Wood Tabletop (`#6E4526` / `#4A2E1B`), Deep Olive-Teal Studio Backdrop (`#0C1816`), Warm Desk Lamp Key (`#FDE68A` / `#F59E0B`), Coral-Terracotta Brand Accent (`#E0533C`), Cream Paper (`#FAF6EE`).
   - Instead of disconnecting shots into unrelated void backgrounds, every scene exists as a physical station on the same walnut desk under unified warm lamp light + floating dust motes.

2. **Tactile Analog Metaphor Props (Turn Concepts into Physical Desk Objects):**
   - Never use flat slides or generic bullet boxes — turn every script line into a physical desk prop:
     - **Money/Numbers** → Vintage Casio Desk Calculator (`₹ 1,00,000`) spitting out a thermal paper receipt (`"PAISE KAISE?"`).
     - **AI Chat / Prompt** → Silver mini laptop on walnut wood + bouncing `"SIRF CHAT?"` red stamp.
     - **Products / Deliverables** → Fanned printed booklets/cards on brass stands.
     - **Automation / System** → 4 mini laptops wired with glowing data cables, or a **Brushed Aluminum Control Switch Box (`STATUS: OFF → ON`)** with segmented orange/cyan LED meter.
     - **Confusion / Search** → Open metal Filing Cabinet (`CHATS / HOW TO EARN?`) or 3D raised **`THE MONEY MAP` Paper Maze** with gold coins.
     - **Proof / Action Plan** → Spiral Field Guide Book flipping to a live Checklist (`01, 02, 03 ☑`) + **Mechanical Split-Flap Airport Board (`985 → 100+ PROMPTS`)** + `"READY TO PASTE"` cursor pill.

3. **Seamless 2.5D/3D Walnut Desk Camera Flythrough + Directional Motion Blur (CPU-Friendly Engine):**
   - **Why not full 900-frame Blender CPU Cycles?** GitHub Actions runners lack GPUs (900 Cycles frames would exceed runner limits).
   - **The `v7.0` Architecture:**
     1. Generate **unified walnut-desk prop plates** using **Nano (`generate_image`, `9:16` / `1:1`) + Blender 4.0 Cycles (`blender_plates.py`)** under identical warm-lamp lighting.
     2. Mount all 8–12 prop stations onto a **giant `4800×4800` seamless walnut-wood `CSS 3D Perspective` desk world (`perspective: 1100px`, `transform-style: preserve-3d`)** inside **HyperFrames `0.10.72`**.
     3. Drive the **GSAP `3.14.2` Camera Rig** (`x, y, scale, rotateZ`) continuously: gently drifting/orbiting during each `2.0–2.8s` beat (`min_diff` high!), then **whip-pan flying across the wood grain** (`0.22s–0.32s` `power3.inOut` + SVG `feGaussianBlur` directional motion streak) straight onto the next prop!

4. **Interactive Live Micro-Animations Layered Over Props:**
   - Every prop has live DOM/Canvas/SVG motion while the camera hovers over it:
     - Split-flap board digits flipping mechanically (`985 → 100+`).
     - Checklist strokes drawing green checkmarks (`stroke-dashoffset` sync).
     - Toggle switch snapping `OFF → ON` with LED bar segments lighting up one-by-one.
     - Receipt / paper cards sliding out of calculators/drawers + cursor hover clicks.

5. **Floating 3D Coral Mascot/Badge + Stamped Sticker Banners:**
   - Persistent rotating/bobbing coral accent badge/starburst (`#E0533C`) linking the world together + crisp tilted red/cream stamped banners (`"PAISE KAISE?"`, `"SIRF CHAT?"`, `"KAISE?"`, `"READY TO PASTE"`) popping with `back.out(1.8)`.

6. **Word-Synced Mini Pills with Active Coral Highlight (Lower Third):**
   - Display compact 2–4 word clusters (`[aur] [tumhe] [kaise]`) cleanly above the bottom margin (`bottom: 140px`).
   - Inactive words sit in crisp cream/charcoal rounded pills (`#FAF6EE` / `#18181B`); the **currently spoken word switches dynamically to Coral Orange (`#E0533C`, white bold text)** synchronized via `faster-whisper` / `WordBoundary` timestamps!

---

## 3. Mandatory `v7.0` Build & Verification Checklist

1. **Read Benchmark First (Rule #0):** Read `REGISTER.md` and this spec before building any `v7.0` reel.
2. **Audio + Timestamps First:** Generate narration via **Modal Cloned User Voice** (`explainer-engine-v6/voice-clone-modal/clone_client.py`) -> extract word timings via `faster-whisper` -> drive cut landings & coral caption pills from actual word timestamps.
3. **Unified Walnut Desk Plates:** Generate consistent warm-lamp walnut-wood prop plates (Blender Cycles for glass/metal/hardware/coins + Nano for printed guides/cabinets/laptops) -> inspect every plate via `view_file`.
4. **HyperFrames Lint & Snapshot Check:**
   - Keep `index.html` concise (`<200` lines, JS logic in external engine file) + `immediateRender: false` on chained GSAP tweens.
   - `npx --yes hyperframes@0.10.72 lint index.html` -> **0 errors, 0 warnings**.
   - `hyperframes snapshot` mid-cut AND mid-whip-pan -> inspect `contact-sheet.jpg` via `view_file` to verify prop alignment, live micro-overlays, and coral pill positioning.
5. **Cloud Render & Rule #9 QC:** Commit ONLY source + compressed `.jpg` plates + workflow YAML -> PR -> Merge -> GitHub Actions render -> verify `motion_qc.json` (`mean_abs_diff_avg ≥ 25.0`, `max_consecutive_static_seconds == 0`) -> publish direct `.mp4` Release URL.

---

## 4. Cumulative `v1 → v7` Quality Heritage (Never Lose Past Gains!)

Benchmark `v7.0` explicitly preserves and stacks **every single verified winning element** from `v1` through `v7`:

| Version | Preserved Winning Quality Carried Into `v7.0` |
|---|---|
| **`v1.0–v3.0`** | High-contrast legible typography, crisp nature/organic warmth, complete script coverage (no skipped lines), recurring Educator character presence |
| **`v4.1`** | **HyperFrames `0.10.72` + GSAP `3.14.2`**, deterministic seeded particles/dust motes, synthesized real SFX (`whoosh`, `pop`, `chime`, `zap`, `spark`), `sidechaincompress` BGM ducking, **`-14.0 LUFS`** mastering, GitHub Release `.mp4` publishing |
| **`v4.2`** | Strictly **`≤ 5.0s` per shot** (`1.8s–3.5s` ideal) + **Rule #9 fail-closed 1 fps anti-static QC gate** |
| **`v4.3`** | Unbroken flowing **storyteller audio cadence** + live character-by-character typing with blinking caret |
| **`v5.0`** | **Word-synced highlight pill captions**, dual Light/Dark palettes, interactive UI/browser mockups, Figma highlight boxes, 5-bar waveform |
| **`v6.0`** | **Hybrid Blender 4.0 Cycles** (real raytraced glass/copper/hardware) + **Nano photorealistic plates** (zero boxy low-poly plastics), soft window sunbeams, Canvas2D crackling arcs & flow chevrons |
| **`v6.2`** | **`Y7` 16:9 Master Editing Grammar** — warm amber optical **film burn light-leak transitions**, deep horizon canvas, **iMac NLE timeline builder**, **72%/24% split-screen**, and blueprint **crosshair grid HUD** |
| **`v7.0`** | **Tactile Walnut-Wood Desk Diorama** (`videoplayback.1.mp4`) — physical analog metaphor props, continuous 3D camera whip-pans with directional motion blur, live prop micro-animations (`OFF→ON`, split-flap, ticks), Coral (`#E0533C`) mini word pills, and **User's Modal Cloned Voice** |

