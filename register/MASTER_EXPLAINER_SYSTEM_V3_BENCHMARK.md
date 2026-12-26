# Master Explainer System v3 Benchmark — Enhanced + Hybrid (Reference: `P_58qzW25Ww`)

**Date:** 2026-12-26  
**Repository:** `sanskaroot/root-media-cloud`  
**Reference Video:** https://youtu.be/P_58qzW25Ww (*Claude AI Full Course in Hindi — Zero to Pro in 16 Minutes!*)  
**Mode Selected:** **Enhanced + Hybrid** (Sanskaroot's own clean identity + this high-retention Explainer Presentation System)  
**Default Voice Locked for Unit 4+:** **Hinglish (`hi-IN-SwaraNeural`)** via `edge-tts`  
**Target Output Spec:** `1280×720` (16:9 landscape), **`30 FPS`**, H.264/yuv420p, AAC `192k`, `-14 LUFS` normalized  
**Builds On:** `register/MASTER_EDUCATIONAL_VIDEO_BENCHMARK.md` (Chapter 3 v2 Final Baseline)

> **Core Philosophy:**  
> Do not copy only a blue background. Adopt the **entire 4-Layer Explainer Presentation System**—visual proof for every claim, a visual change every **2–5 seconds**, and zero decorative clutter (every graphic explains an idea).

---

## 1. The 4-Layer Visual DNA (Combined on One Timeline)

1. **A. Presenter / Educator Layer**
   - Consistent educator character (or real footage cutout when provided).
   - Dynamic framing: **Full-Stage**, **Left/Right Split**, and **Circular PiP (Picture-in-Picture)** in the bottom corner during dense UI, chart, or table walkthroughs.
2. **B. Screen / Interactive Mockup Layer**
   - Crisp software/app/workspace frames, simulated mouse cursor movement, menu/option opening, typing animations, and side-by-side **Split-Screen Output** (*Prompt / Input on Left → Result / Example on Right*).
3. **C. Motion Graphics Layer**
   - Bold kinetic typography, large 3D-style numeric counters, golden/yellow highlight boxes, numbered step/formula cards (`1`, `2`, `3`, `4`), animated arrows, progress bars, lock/anticipation reveals, warning shields, and checkmarks.
4. **D. Environment Layer**
   - Clean studio depth backdrop (light/fresh daylight nature theme from v2 or focused studio grid depending on topic mood), soft radial glow, subtle floating particles/leaves, light sweeps, and drop shadows.

---

## 2. Signature Pacing & Scene Breakdown Architecture

**Rule:** Never hold a single static frame. Change the visual layout or focus **every 2–5 seconds** across these 6 modular blocks:

| Block | Narrative Role | Required Visual Treatments |
|---|---|---|
| **Block 01 — Hook & Roadmap** | Promise, urgency, what you will master | Digital timer/hook, stop/attention gesture, `ZERO → PRO` kinetic title, rapid punch-in zoom, numbered course structure cards, locked **Secret Line** teaser box (anticipation). |
| **Block 02 — Core Concept & Formula** | Explain basics, comparisons & named formula | Comparison logo/pillar cards, relatable everyday Indian analogies (e.g., *Scooter/Car/SUV*, *Tiffin Service*), numbered **4-Part Formula**, Circular PiP educator + highlighted options/buttons. |
| **Block 03 — Deep Demos & Split-Screen Proof** | Show real proof & use cases | Split-screen (*Input / Problem → Output / Solution*), accelerated typing/build reveal, smartphone/doc/table mockups, `REAL EXAMPLE` & `EXAM IMP` badges, smooth zoom-in onto active data. |
| **Block 04 — Systems, Connections & Rules** | Mental models, workflows & retention | Folder/workflow diagrams, checkmark step sequences, *"New Employee Brief"* / *"Same Recipe = Same Result"* style analogies, clean toggle/rule animations. |
| **Block 05 — Traps, Limits & Secret Line** | Avoid common mistakes + 1 unforgettable trick | Usage/score progress bars, **3 Catches / Warning Traps** (shield/lock/magnifying glass icons), **Whisper / Locked Card Reveal** for **The Secret Line** + bold numeric badge. |
| **Block 06 — Fast Recap & Outro** | Lock entire lesson into memory | Animated progress bar (`20% → 100%` confidence / `50% → 100%` knowledge), rapid thumbnail/module recap montage, checklist complete counter, warm personal CTA. |

---

## 3. Required Visual Effects & Transitions Checklist
- **Zoom & Camera:** Smooth GSAP punch-in / digital zoom (`1.0 → 1.12`) onto active words, buttons, chart bars, or table rows; subtle background blur/dim when spotlighting one card.
- **Highlights:** Bright **Yellow/Gold highlight boxes**, animated underlines, cursor spotlight rings, and pill badges (`EXAM IMP`, `TRAP ALERT`, `SHORTCUT`, `REAL EXAMPLE`, `PRO TIP`).
- **Motion Physics:** `scale in/out`, `position slide`, `opacity fade`, `mask reveal`, `stagger` (`0.08–0.18s`), number counters, progress bars, and `lock → unlock` anticipation.
- **Transitions:** Clean logo/shape wipes, zoom-throughs, and crisp panel swaps (never monotonous fade-only slides).

---

## 4. Audio & Voice Mastering Standard
| Layer | Specification |
|---|---|
| **Narration** | Close-mic, warm conversational **Hinglish (`hi-IN-SwaraNeural`)** generated via `edge-tts` (rate `-2%` to `-4%` for clarity) |
| **Background Music** | Optional modern subtle tech/ambient bed (`115–122 BPM` feel), **ducked low under speech** |
| **SFX Cues** | **Whoosh** on major transitions • **Click / Pop** on cards & UI highlights • **Digital Chime** on checkmarks & confirmations |
| **Loudness Target** | FFmpeg `-af "loudnorm=I=-14:TP=-1.5:LRA=11"` (`AAC 192k`) |

---

## 5. Production Stack & Modular Block Workflow
- **Core Stack:** `HTML + CSS + GSAP 3.14.2` + `Three.js 0.160.0` (deterministic particles/orbits/leaves) + `HyperFrames 0.10.72` + `FFmpeg` (+ optional `Blender` only for hero 3D shots where truly needed).
- **Render Target:** `1280×720`, **`30 FPS`**, one worker, deterministic `paused: true` GSAP timelines registered on `window.__timelines.root`.
- **Execution Rule (Avoid Monolith Builds):** Build in modular blocks (`Block 01 Hook` → `Block 02 Core` → `Block 03 Demos` → `Block 04 Traps + Secret + Recap`), lint each block (`0 errors, 0 warnings`), inspect PNG snapshots before pushing, then concatenate & loudness-normalize in GitHub Actions.
- **HyperFrames CLI Rule:** Always copy the target HTML to `index.html` inside its project folder before running `npx hyperframes render .`.

---

## 6. Three Golden Pillars (Every Future Video Must Pass)
1. **Visual Proof for Every Claim:** The educator never just talks—the screen always proves or diagrams it immediately.
2. **Dynamic Rhythm (2–5s Visual Shifts):** Alternate cleanly between Educator Full-Stage, PiP + Mockup/Table, and Full-Screen Motion Graphics.
3. **Zero Decorative Clutter:** Every arrow, glow, card, badge, and counter must actively teach or emphasize a concept.
