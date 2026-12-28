# Master Explainer Engine Benchmark v6.2 — Y7-Style 16:9 Master Editing Standard (LOCKED EDITING BENCHMARK)

> **Status:** **ACTIVE MASTER EDITING BENCHMARK** (`2026-12-28`, User-locked after `Y7.mp4` reverse-engineering).
> **Applies To:** All 16:9 long-form explainers, tutorials, masterclasses, and documentary edits (`1280×720` / `1920×1080`, `30 fps`). Pair with **`v6.0` Hybrid Blender Cycles + Nano** plates and **User's Modal Cloned Voice (`explainer-engine-v6/voice-clone-modal/`)**.

---

## 1. Quantitative Reference Breakdown (`Y7.mp4`)

| Metric | Measured `Y7.mp4` Baseline | v6.2 Target Spec |
|---|---|---|
| **Aspect & FPS** | `16:9` (`29.97 fps`), `719.69s` (~12 min) | `1280×720` (draft/fast) or `1920×1080` (final), `30 fps` H.264 + AAC |
| **Scene Cut Cadence** | `107` scene cuts (`avg = 6.73s` macro; micro beat every `1–3s`) | Strictly `≤ 5.0s` per shot/beat (Rule #7) with macro scene flip every `5–8s` |
| **Motion Density (`1 fps`)** | `avg = 20.03`, `max = 197.62`, only `5` static secs in `719s` | `mean_abs_diff_avg ≥ 12.0`, `max_consecutive_static_seconds == 0` (Rule #9) |
| **Audio + Voice** | User-selected combo: Y7 visual editing + Modal cloned user voice | Cloned user voice (`ChatterboxMultilingualTTS` + Broadcast EQ) + `-14.0 LUFS` ducked BGM + SFX |

---

## 2. The 6 Mandatory Editing Signatures of `Y7.mp4` (Line-by-Line Recipe)

Every agent building a `v6.2` video MUST alternate through these exact 6 visual grammars so the screen NEVER feels static or repetitive:

### Signature 1 — Warm Amber/Orange Optical Film Burn & Light-Leak Transition (`00:06`, `01:45`)
- **Why it works:** Instead of dry jump cuts or sterile white flashes, major topic shifts bridge with a `0.40s–0.55s` warm golden-amber optical film burn (`#F59E0B` → `#FB923C` → `#FEF3C7` soft radial flare sweeping across the frame with `mix-blend-mode: screen`).
- **SFX pairing:** Deep cinematic `whoosh` + warm sub-thump layered at `-8 dB` beneath voiceover.

### Signature 2 — Deep Space Indigo/Violet Horizon Canvas + Frosted Prompt Pill (`00:17–00:26`, `Meet Neon`)
- **Background:** `#060918` → `#120D2D` radial vignette with a **luminous glowing curved blue horizon arc** (`1800px` wide radial arc with `box-shadow: 0 -18px 80px rgba(59,130,246,0.55)`) anchored at the bottom edge.
- **Foreground Card:** Pure crisp frosted white rounded pill (`background: #FFFFFF`, `border-radius: 20px`, soft blue halo) with character-by-character live typing + submit button + pulsing `"Thinking..."` chip.
- **Mascot / Folder Props:** Cute floating 2D/3D-shaded mascot badge (`orange pixel-bot` / `purple star`) or **3 glowing blue folders** (`Raw`, `References`, `Export`) bouncing on top of the prompt pill (`ease: "back.out(1.7)"`).

### Signature 3 — iMac Monitor Multi-Track NLE Timeline Builder (`00:20–00:26`, `11:30`)
- **Framing:** Centered white rounded desktop monitor bezel sitting over the glowing blue horizon canvas.
- **Inner Content:** Video preview plays in the upper monitor screen while **3 horizontal NLE timeline tracks** populate clip-by-clip at the bottom (`Cuts Track`, `Motion Graphics Track`, `Captions Track`) alongside floating status badges (`clock icon`, `chart badge`, `checkmarks`).

### Signature 4 — 72% / 24% Split-Screen (Dark Rounded UI Box + Rounded-Rect Presenter Card)
- **Visual Spec:**
  - Backdrop: Blurred dark purple/indigo bokeh studio (`#1E1038` + subtle radial ambient glow).
  - **Left (~72% width):** Crisp dark-bordered rounded window (`border-radius: 16px`, `1px solid rgba(255,255,255,0.16)`) showing real search, typing, website, terminal, or code UI with **cursor click + smooth zoom-in focus**.
  - **Right (~24% width):** **Rounded-rectangle Presenter / Recurring Educator Card** (`border-radius: 18px` — NOT a tiny circle PiP!) keeping eye-level presence large and readable beside the demo.

### Signature 5 — Cinematic B-Roll Montage + Faint Blueprint Crosshair Grid HUD (`00:03–00:16`)
- **Plates:** High-realism `16:9` Nano + Blender Cycles B-Roll (dark moody studio editor at curved monitor, macro keyboard typing, eye closeup, glowing 3D orange starburst icon hovering beside monitor).
- **Motion & HUD:** Continuous slow GSAP dolly zoom (`scale: 1.0 → 1.12`) + **faint 1px cyan-gray blueprint grid lines with small `+` crosshair intersections** (`opacity: 0.16`) + subtle horizontal scan highlight.

### Signature 6 — Full Presenter / Educator Stage + Floating Sticker Callouts (`00:00`, `01:00`, `02:45`) & Dual Phone Comparison (`08:15`, `09:30`)
- **Presenter Stage:** Warm indoor key + amber lamp bokeh backdrop (`#F59E0B` warm rim) with crisp pop-in floating callouts beside the speaker's hands (`YouTube icon + cursor`, `folder icons`, bold punch words like `"BEST"`, `"FREE"`).
- **Dual Phone Comparison:** Two vertical `9:16` rounded phone cards side-by-side over blurred purple grid backdrop with bouncing app badges above each phone.

---

## 3. Mandatory `v6.2` Production Workflow (Step-by-Step for Every Agent)

1. **Read Benchmark First (Rule #0):** Load `REGISTER.md`, this file (`MASTER_EXPLAINER_ENGINE_V6_2_Y7_EDITING_BENCHMARK.md`), and `MASTER_EXPLAINER_ENGINE_V6_Y6_HYBRID_BENCHMARK.md` before writing a single line of code.
2. **Generate Audio First (Voice-Driven Pacing):**
   - Synthesize full script using **Modal Serverless Cloned Voice** (`explainer-engine-v6/voice-clone-modal/clone_client.py` with Broadcast EQ + `-14 LUFS`, or approved fallback `hi-IN-MadhurNeural` deep pitch if Modal secret unavailable).
   - Extract word-level timestamps via `faster-whisper` (`small`/`medium`, Hindi/English) to lock exact shot transitions, live typing speeds, and word-synced pills.
3. **Prepare Hybrid Visual Assets:**
   - Generate photorealistic `16:9` B-Roll & presenter/educator plates via `generate_image` (`AspectRatio="16:9"`) + precision 3D props/icons via Blender 4.0 Cycles (`blender_plates.py`).
   - Compress all plates to lightweight `.jpg` (`1280×720` or `1920×1080`) so Git stays fast and well below storage limits (Rule #1).
4. **Build HyperFrames + GSAP Composition (`≤ 5.0s` per beat):**
   - Externalize procedural canvas/light-leak/timeline JS so HTML stays under lint size thresholds.
   - Ensure `immediateRender: false` on repeated GSAP `fromTo` shots (`i > 0`).
   - Run `npx --yes hyperframes@0.10.72 lint index.html` (must be **0 errors, 0 warnings**) + `hyperframes snapshot` across every layout type (`Presenter`, `Film Burn`, `Horizon Prompt Pill`, `iMac NLE Timeline`, `72/24 Split-Screen`, `B-Roll Crosshair Grid`) and visually inspect `contact-sheet.jpg` via `view_file`.
5. **Cloud Render + Rule #9 QC + Direct Release Upload:**
   - Commit ONLY source scripts, `package*.json`, `.gitignore`, `.jpg` plates, and `.github/workflows/*.yml`.
   - Open PR -> User merges -> Trigger workflow -> Verify Rule #9 `motion_qc.json` (`max_consecutive_static_seconds == 0`) & `ffprobe` -> Deliver direct `.mp4` Release URL.
