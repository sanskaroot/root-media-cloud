# Master Explainer Engine Benchmark v7.3 — Ice-Blue Frost-Glass & Tactile Apple-UI Minimal Reel (`DhfwQrlzeDC`)

> **Status:** **ACTIVE `9:16` LIGHT FROST-GLASS MINIMAL BENCHMARK** (`2026-12-28`, User-locked after `DhfwQrlzeDC` reverse-engineering).
> **Applies To:** Ultra-clean, light-background `9:16` Tech/App/Educational Reels (`720×1280` or `1080×1920`, `30 fps`) designed for **maximum text legibility**, **Dieter-Rams tactile UI widgets**, and **100% pure HyperFrames + GSAP + CSS/SVG/Canvas2D code rendering** (zero Blender or external image generation dependency required).

---

## 1. Quantitative Reference Breakdown (`DhfwQrlzeDC.mp4`)

| Metric | Measured `DhfwQrlzeDC.mp4` Baseline | v7.3 Target Spec |
|---|---|---|
| **Aspect & FPS** | `9:16` (`1080×1920`, `30 fps`, `43.00s`, `4.29 MB`) | `720×1280` or `1080×1920`, `30 fps` H.264 + AAC |
| **Transition Cadence** | **`Scene cuts (>0.22) = 0`** (pure continuous spring fade/scale/flip morphs every `1.5s–3.5s`) | Beat change every `1.8s–3.5s` (never `> 5.0s` static, Rule #7) via spring card morphs & 3D flips |
| **Motion Intensity (`1 fps`)** | **`avg = 10.48`**, **`min = 1.05`**, `max = 47.99`, **`0` static secs** | `mean_abs_diff_avg ≥ 8.0`, `min ≥ 1.0`, `max_consecutive_static_seconds == 0` (Rule #9) |
| **Audio Profile** | `-13.4` to `-15.0 LUFS` (`LRA = 1.7 LU`), `0` silences (>0.5s), `median F0 = 150.9 Hz` | User's **Modal Cloned Voice** (`explainer-engine-v6/voice-clone-modal/`) + Broadcast EQ + light modern electronic BGM + crisp tactile `click/pop/beep/flip` SFX (`-14.0 LUFS`) |

---

## 2. The 6 Mandatory `v7.3` Frost-Glass Minimal Signatures

1. **Ice-Blue Frost-Glass Light Studio (`#EDF4FB` → `#DCEAFB`):**
   - Airy, high-contrast pastel ice-blue gradient backdrop overlaid with slow-drifting semi-transparent frosted white/blue 3D glass bubbles (`radial-gradient` + subtle blur), fulfilling maximum text readability (`v1–v3` light-theme clarity).
   - Handle/tag (`@sanskaroot`) sits cleanly top-left in muted slate (`rgba(15,23,42,0.55)`).

2. **Dieter-Rams / Braun Tactile White Hardware Widgets:**
   - Rounded matte-white physical UI devices (`border-radius: 26px`, soft multi-layer shadow `0 24px 60px rgba(15,23,42,0.10)`):
     - **Split-Flap Credit Counter** (`0480 → 0140 → 0000`) with animated `-160` red badge, cyan LCD audio waveform, and `100%` warning progress meter.
     - **MacBook Dark-Mode Studio Preview** framed with green `∞` infinity badge + `ON-DEVICE` / `PRIVATE` pill tags.

3. **Square White Morphing App Cards (`580×580px`, Soft Apple Drop Shadow):**
   - Center-stage square white card smoothly morphing through workflow stages:
     - **Stage A (Title & Platform Tags):** Live letter-by-letter typing (`Voicebo|`) + `MIT LICENSE` / `OPEN SOURCE` / `macOS` / `Windows` pills.
     - **Stage B (Circular Voice Recorder):** Red mic button pulsing with concentric radial equalizer bars + timer (`0:00 → 0:05 → 0:10 ✔`).
     - **Stage C (Prompt-to-Wave Workflow):** Top `(A)—(B)—(C)` stepper, Hindi prompt typing inside textarea, blue `Generate +` button click → smooth audio waveform playback.

4. **3D Perspective Card Flip → Isometric Colored Mood/Topic Grid (`perspective: 950px`):**
   - Square card executes a crisp `rotateY` 3D flip (`0.45s`, `power3.inOut`), unveiling a **tilted isometric 6×8 grid of glossy 3D colored spheres/tiles** — with the selected hero orb (`Narrator` gold sphere + waveform) zooming smoothly forward to center stage.

5. **Red Strikethrough Hook + Blur-to-Sharp Royal Blue Kinetic Subtitles:**
   - Opening hook (`0–2s`): Bold `#0F172A` headline with an animated red SVG strikethrough drawing across the rejected tool (`ElevenLabs`), paired with bright Royal Blue (`#2563EB`) punch line (`"ko bhool jao!"`).
   - Bottom subtitles (`bottom: 14%`): Zero dark box clutter — crisp dark slate (`#0F172A`) words fading in with subtle blur-to-sharp reveal (`blur(4px) → blur(0)`), and **key spoken words highlighted in Royal Blue (`#2563EB`)**, synced via `faster-whisper` timestamps.

6. **100% Pure Code Architecture (`Zero External Media Required`):**
   - Entire composition builds cleanly from **HTML + CSS 3D + SVG + Canvas2D + GSAP `3.14.2` + HyperFrames `0.10.72`** (`0` GPU needed, renders cleanly in `< 90s` on free GitHub Actions Ubuntu runners!).

---

## 3. Cumulative `v1 → v7.3` Heritage

Preserves `RULE #0`, light readable colors & full script coverage (`v1–v3`), HyperFrames + GSAP + real SFX + ducked `-14.0 LUFS` audio (`v4.1`), `≤ 5.0s` rapid visual beat & fail-closed Rule #9 QC (`v4.2`), live typing (`v4.3`), word-synced highlights (`v5.0`), and **User's Modal Cloned Voice** (`v6.0–v7.x`).
