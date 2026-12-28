# MASTER EXPLAINER ENGINE — Version 5 (`v5.0`) Reverse-Engineered Production Benchmark

> **STATUS:** **CURRENT ACTIVE BENCHMARK (v5.0)** — Reverse-engineered frame-by-frame from 4 reference productions (`I1.mp4`, `I2.mp4`, `I3.mp4`, `Y1.mp4`) uploaded to Release `v5-style-references` on `2026-12-27`. Supersedes `v4.3`.
> **RULE #0:** Every human and AI agent **MUST** read `REGISTER.md` and this `v5.0` benchmark **completely** before writing any storyboard, HTML/GSAP code, TTS script, or render workflow.

---

## 1. Forensic Reverse-Engineering Summary (All 4 Reference Videos)

All four reference videos were downloaded from `sanskaroot/root-media-cloud` Release `v5-style-references`, unzipped (`I2.zip` → `I2.mp4` + `I3.mp4`), probed with `ffprobe` / `ffmpeg loudnorm`, sliced into `1s–1.5s` timeline contact sheets + scene-cut sheets + native `720×1280` high-res frames, and inspected visually frame-by-frame.

| Video | Creator / Style | Resolution & FPS | Duration | Audio LUFS & BGM Floor (`p10` RMS) | Scene Cuts (`>0.16`) & Cut Avg | 1-fps Motion Diff (`avg / min / max`) |
|---|---|---:|---:|---:|---:|---:|
| **`I1.mp4`** | `@buildwithkodo` (Light Editorial + Mascot + Colab Walkthrough) | `720×1280`, `30 fps`, H.264/AAC | `45.44s` | **`-14.08 LUFS`**, `p10 = -19.8 dBFS` (continuous BGM) | `7` cuts, avg `4.15s` | **`9.51`** / `0.75` / `56.14` |
| **`I2.mp4`** | `@srtech.ai` (Magenta/White Editorial + Live Scrolling UI + Dark Switch) | `720×1280`, `30 fps`, H.264/AAC | `71.74s` | **`-14.14 LUFS`**, `p10 = -20.5 dBFS` (continuous BGM) | `9` cuts, avg `7.41s` (high internal scroll/pop) | **`17.15`** / `3.08` / `112.04` |
| **`I3.mp4`** | `Boring Traders` (Archival Cream Ledger + Data Matrix + X-Ray Candle) | `720×1280`, `30 fps`, H.264/AAC | `87.88s` | **`-14.20 LUFS`**, `p10 = -25.0 dBFS` (continuous soft BGM) | `0` hard cuts (100% continuous morph!) | **`4.45`** / `0.14` / `19.24` |
| **`Y1.mp4`** | `@nexoratechai1` (`J_4teVm6rUs` — Dark Obsidian Cyber + Neon Green UI) | `720×1280`, `30 fps`, H.264/AAC | `73.90s` | **`-14.18 LUFS`**, `p10 = -22.9 dBFS` (continuous synth BGM) | `5` cuts, avg `11.02s` | **`7.33`** / `1.15` / `27.78` |

### Critical Technical Discoveries from the 4 References
1. **Engine Stack Confirmed:** Every reference exhibits **pure 2D HTML + CSS + SVG + GSAP motion graphics** (the exact `HyperFrames + GSAP + FFmpeg + Whisper/WordBoundary + Neural TTS` stack shown explicitly inside `Y1.mp4`!). No heavy 3D GPU or Blender is needed.
2. **Loudness & Audio Floor:** Every single video lands between **`-14.08` and `-14.20 LUFS`**, and **NONE have dead silence between sentences** — all 4 maintain a continuous ducked background music bed (`p10 ≈ -20 to -25 dBFS`) plus crisp UI `pop` / `click` / `whoosh` / `chime` SFX.
3. **Why `I1` & `I2` Feel So Alive (`motion_avg = 9.51 – 17.15`):** Motion isn't just camera zoom — it lives **inside the central stage card** (filling 96-unit VRAM grids, scrolling GitHub READMEs, cursor-clicked radio buttons, live typing prompts, animated audio waveforms with scissors, and swapping mascot poses).

---

## 2. Frame-by-Frame Visual & Structural Breakdown of Each Reference

### A. `I1.mp4` (`@buildwithkodo`) — Editorial Cream Grid + Character Mascot + Interactive App Chrome
- **Palette:** Background `#F6F4EC` with `#E7E3D5` `1px` graph-paper grid; Heading ink `#161B22`; Primary Teal `#0D9488`; Highlight Orange `#EA580C`; Dark Card `#0F172A`; Pure White Card `#FFFFFF`.
- **4-Zone Layout Grid:**
  1. **Header (`top 4–8%`):** Brand dot pill (`● @buildwithkodo`) + step counter (`01 / 06`) + **6-segment progress bar** directly below.
  2. **Hook Headline + Chapter Pill (`top 10–21%`):** 2-line punch headline (`"Google ka secret"` in `#161B22` + `"₹8 LAKH GPU"` in `#EA580C` / `#0D9488`) + small pill badge (`01 · CLOUD POWER`).
  3. **Central Interactive Stage Card (`23–68%`):**
     - `0:00–0:05`: Sliding GPU drawer diagram + `₹8,00,000` orange price pill → expands into laptop-to-cloud diagram (`NO EXTRA HARDWARE`).
     - `0:06–0:13`: **96 Memory Blocks Matrix** (animated `12×8` teal blocks filling up) → `3 × RTX 5090 = 96 GB` → dark server cluster + tilted red stamp `"AADHA BEKAAR — 1 FREE TOOL MISSING"`.
     - `0:13–0:23`: Real Chrome mockup (`colab.research.google.com`) where cursor clicks `Runtime → Change runtime type → G4 GPU → Save`, live checklist (`✔ Open Colab ✔ New notebook ○ Pick G4 GPU`), and popup callout `"NO PAID PLAN? FREE GMAIL TRICK →"`.
     - `0:24–0:34`: Dark GitHub card + terminal typing `> Isse set up kar do` + `MCP · CONNECTED` badge + `Your Laptop: 0% Hang • Cool & Fast ✔`.
     - `0:39–0:45`: Interactive Instagram Save/Follow/Comment UI (`Save → Saved ✔`, `Follow → Following ✔`, typing `"GPU"` and clicking send arrow).
  4. **Footer (`70–95%`):**
     - **Animated Cartoon Mascot (bottom-left):** 5+ expressive poses swapped cleanly per beat (shocked hands-on-head, pointing up at card, pointing right, thumbs-up, fist-pump).
     - **Floating White Pill Caption (`72%`):** Short 2–4 word chunk inside rounded white pill with **warm gold highlight behind spoken keyword** (`[ek] secret GPU`, `Isme [96 GB]`, `[G4] GPU`).
     - **Waveform Micro-Footer (`82–90%`):** Brand label + **live 5-bar animated waveform** + chapter label + thin progress bar.

### B. `I2.mp4` (`@srtech.ai`) — High-Velocity Magenta/White Editorial + Live Scrolling Previews + Climax Dark Mode
- **Palette:** Soft radial glow `#FFFFFF` → `#FCE7F3` / `#F5D0FE`; Magenta primary `#E11D84` / `#EC4899`; Success Green `#16A34A`; Dark Slate `#111827`; **Climax Dark Mode Switch** `#0B0820` (`1:00–1:11`).
- **Signature Visual Weapons:**
  - **Figma-Style Selection Box Keyword in Headline:** Key word in headline (`[install!]`, `[Editing]`, `[Marketing]`, `[ek saath?]`) appears in italic serif inside a **magenta bounding box with 4 corner resize handles**!
  - **Giant Hook Number + Floating Skill Chips (`0:00–0:02`):** Huge `40` in `#EC4899` with thick white outline overlapping scrolling background skill cards (`FFmpeg`, `Remotion`, `Frontend Design`).
  - **Scrolling List → Zoomed Pop-Out Card → Hand-Drawn Highlight Box (`0:16–0:59`):**
    - Category header pill (`🎬 8 skills`) + numbered list (`2 FFmpeg Skill`), then pop-out card shows **actual GitHub README / live webpage / code snippet** with a **pink oval/box drawn around the key line**, plus real visual proof underneath:
      - Audio waveform timeline with **animated scissors cutting `"pause"` gaps** (`Video Editing`)
      - Live miniature storefront `"Fresh cake, same day! Order karo"` & ChatGPT dark vs checklist comparison (`Marketing`)
      - Boring wireframe morphing into `"New Year Offer 2027 • 20% OFF"` poster (`UI Design`)
      - Automated form filling `"Test user"` + clicking `"Book now"` + `✔ Button test ✔ Form test` (`Vibe Coding`)
      - Code snippet with red danger underline `"Password code mein!"` + `"Bug report #1: REAL BUG"` vs `"FALSE ALARM"` (`Security`).
  - **Dramatic Climax Dark Switch (`1:00–1:11`):** Entire background flips from light pink-white to deep dark indigo `#0B0820`, showing all 40 skill tiles in a 5×8 grid with red pill `"❌ Mat karo"` before ending with dark CTA comment box (`comment SKILLS`).
  - **Word-Synced Pink Pill Captions:** Spoken keyword pops inside solid `#EC4899` white-text pill (`40 [Antigravity]`, `FFmpeg skill [pauses]`, `Saari 40 ek [saath]`).

### C. `I3.mp4` (`Boring Traders`) — Archival Cream Ledger + Continuous Morph + X-Ray Data Storytelling
- **Palette:** Cream paper `#F7F4EA` with subtle ledger grid; Olive Gold `#9A7B1C` / `#B48A1E`; Charcoal Ink `#111827`; Green `#16A34A`; Crimson `#DC2626`.
- **Signature Visual Weapons:**
  - **Zero-Jump Continuous Workspace:** Top **4-step pill rail** (`(1 VIRTU) (2 MARKET MAKER) (3 ANDAR) (4 EXAMPLE)`) stays visible throughout; finished pills turn green `✔`, active pill glows gold.
  - **1,238-Day Grid Counter (`0:00–0:06`):** Animated `35×35` green unit grid counting up `463 → 1,153 → 1,238` + **1 isolated red square (`LOSS KE DIN: 1`)** — instantly communicates "1,238 wins vs 1 loss" visually!
  - **Interactive Order Book (`0:28–0:36`):** Live bid/ask ladder (`6,244 | 190`, `6,242 | USKA SELL`, `6,241 | USKA BUY`) with `"SPREAD = ₹1"` arrow callout.
  - **X-Ray Candlestick Reveal (`0:39–1:24`):** Normal candlestick smoothly zooms and splits open to reveal internal volume footprint numbers (`80 | 60`, `190 | 150`, `240 | 160`) with animated mouse cursor, dashed circle rings, and `"SELL"` / `"BUYER SAB LE RAHA HAI"` tags.
  - **Bottom Question Card + Italic Gold Captions:** Persistent bottom card (`2 Market maker — Wo kamaati kaise hai?` + `JAWAAB ?`) and clean bottom subtitle with **olive-gold italic keyword emphasis** (`1,238 din trade kiya,`, `Virtu [Financial].`).

### D. `Y1.mp4` (`@nexoratechai1` / `J_4teVm6rUs`) — Dark Obsidian Cyber Studio + Emerald Neon Matrix + App UI Walkthrough
- **Palette:** Deep Obsidian `#050907` with subtle radial emerald rays `#0D2818` and perspective grid floor; Neon Emerald `#22C55E`; Alert Red `#EF4444`.
- **Signature Visual Weapons:**
  - **Connected 4-Node Stepper (`top`):** `1 ─── 2 ─── 3 ─── 4` glowing emerald with ✔ checkmarks as steps complete.
  - **4-Part Visual Flow:**
    1. **Pain Hook (`0:00–0:05`):** Red invoice receipt (`"EDITOR KA BILL — ₹12,965"`) smashing into giant glowing `₹0 FREE PLAN` + floating dark cards.
    2. **Workspace & 4 Free Tools UI (`0:08–0:36`):** Dark macOS window (`Antigravity · Workspace`) dragging folder `Viral Reel Studio` → unfolding 3 sub-folders → 2×2 tool grid (`01 HyperFrames`, `02 FFmpeg`, `03 Whisper`, `04 Edge TTS`) → AI chat bar typing `"Set up my video engine with these four"` + live install bars + cursor clicking `"Approve"`.
    3. **Laser Scanner Style Clone (`0:42–0:54`):** Glowing horizontal green laser beam sweeping across a Reel thumbnail and extracting `✔ TRANSITIONS`, `✔ ANIMATIONS`, `✔ SOUND DESIGN` → writing `"Master style sheet: Aa Rajdhani • Aa Poppins"` + waveform!
    4. **Live Preview Toggle Studio (`0:55–1:04`):** Interactive app panel changing `FONT: Rajdhani / Serif` and toggling `Pop` / `Whoosh` switches while updating the phone preview live, followed by `"NA TIMELINE / NA MANUAL EDITING"` and `ENGINE` comment CTA.
  - **Word-Synced Emerald Pill Captions:** Spoken keywords wrapped in bright `#22C55E` pill with dark/white bold text (`[Viral Reel Studio] folder banaiye,`, `ek [master style sheet] likhta hai.`).

---

## 3. Version 5 (`v5.0`) Master Engine Architecture & Tool Stack

To match and surpass all four references at world-class level (for **both** `16:9` `1280×720` long explainers and `9:16` `720×1280` vertical Reels/Shorts), **`v5.0`** locks the following exact stack and rules:

### A. Core Tool Stack (100% Free & CI-Automated)
| Layer | Tool / Implementation | Exact Role in `v5.0` |
|---|---|---|
| **Motion Composition** | **HyperFrames `0.10.72` + GSAP `3.14.2`** | Pure 2D HTML/CSS/SVG/Canvas deterministic timeline (`30 fps`, `--quality high`) |
| **Voiceover (`+10%` Locked)** | **Azure AI Speech (`hi-IN-SwaraNeural`, `centralindia`)** via `azure_tts.py` | `storyteller` preset **locked at `rate="+10%"` (`~137.2 WPM`)**, `450,000 chars/mo` F0 cap, auto-fallback to `edge-tts` |
| **Word-Level Timestamps** | **Azure Speech SDK `WordBoundary` / `edge-tts` `WordBoundary` / `faster-whisper`** | Exact millisecond word offsets to drive **Word-Synced Highlight Pill Captions** (2–5 word chunks) |
| **Background Music + Ducking** | **Royalty-free / Procedural Ambient BGM + FFmpeg `sidechaincompress`** | Continuous subtle BGM bed (**`-22 to -24 dBFS` under speech** so zero dead-air gaps; final mix `-14.0 LUFS`) |
| **Micro-SFX** | **Synthesized `whoosh`, `pop`, `click`, `type`, `chime`, `laser` WAVs** | Every scene cut, cursor click, keystroke burst, badge pop, and laser scan gets crisp SFX |
| **Motion QC Gate** | **FFmpeg 1-fps Grayscale MAD Gate (Rule #9)** | Fail-closed CI check (`<= 4.0s` static limit; target `v5.0` `motion_avg >= 6.0` for editorial/cyber!) |
| **Delivery** | **GitHub Actions + Direct Release `.mp4` (`gh release upload`)** | Zero heavy binaries in Git (Rule #1 & #2); 3-day QC artifact retention (Rule #3) |

### B. Dual Approved Visual Themes (`v5.0`)
1. **`v5-Editorial-Light` (inspired by `I1`, `I2`, `I3` — Default for Business, Economics, Tutorials & Education):**
   - Canvas: Warm cream paper `#F6F4EC` (`1px` grid `#E7E3D5`) or Clean Studio White `#FFFFFF` with soft glow.
   - Accents: Primary `#0D9488` (Teal) or `#E11D84` (Magenta) + Highlight `#EA580C` / `#B48A1E` (Amber/Gold).
   - Features: Fixed 4-Zone layout (Top step bar + segmented progress → 2-line hook with Figma selection box → Interactive White Card stage → Bottom Mascot + Word-Synced Pill Caption + 5-bar waveform footer) + optional **Dark Climax Flip (`#0B0820`)** for key warnings/contrasts!
2. **`v5-Cyber-Dark` (inspired by `Y1` + `v4.3` — Default for AI, Coding, Terminal & Tech Deep-Dives):**
   - Canvas: Deep Obsidian `#050907` / Navy `#07122B` with perspective grid, subtle radial beams, floating parallax topic chips, and gliding data streams.
   - Accents: Neon Emerald `#22C55E` / Electric Blue `#2F80FF` / Gold `#FFC83D` / Alert Red `#EF4444`.
   - Features: Connected 4-node step tracker + macOS/VS Code/Terminal mockups + Laser Scanner style sweeps + interactive UI toggles + Word-Synced Glowing Pill Captions + waveform footer!

### C. Mandatory `v5.0` Shot & Scene Rules (Why v5 Looks Different From v4)
1. **Never Use Generic "Icon + Title" Filler Cards:** Every beat MUST show **concrete visual proof**:
   - **Unit/Dot Grid Counter** (e.g., 100-dot or 96-block animated matrix with outlier highlight)
   - **Real App / Browser / Code / Terminal Chrome** with **animated cursor click, hover highlight, live typing, or toggle switch**
   - **Figma Selection Highlight Box** (corner handles around key phrase inside headlines or screenshots)
   - **Audio Waveform / Timeline Cut** or **X-Ray Zoom Split-Screen** (Before vs After, Raw Prompt vs Live Output)
   - **Laser-Scan Reveal** popping `✔` badges over cards
2. **Word-Synced Bottom Pill Caption (Mandatory on Every Frame):**
   - Display 2–5 spoken words at a time in a crisp floating pill/caption bar (`72–82%` height in 9:16, `86–92%` in 16:9), highlighting the active spoken keyword inside a solid accent pill (`#EC4899`, `#22C55E`, `#FFC83D`, or `#0D9488`).
3. **Continuous Dual-Layer Motion:**
   - Camera rig moves continuously (`zoom-in`, `zoom-out`, `pan-left`, `pan-right`, max `<= 5.0s` per shot in rapid cuts OR continuous internal UI/grid/cursor morphing every `1.0–2.5s` so `1-fps` motion diff stays rich and lively).
   - Ambient background + 5-bar footer audio waveform animate continuously on every frame.
4. **Optional Expressive Mascot (`I1` Style):**
   - Clean 5-pose SVG/PNG educator character in bottom corner reacting to the beat (shocked, pointing up, explaining, thumbs-up, fist-pump) — especially effective in `v5-Editorial-Light` student/explainer videos!

---

## 4. Exact Execution Checklist for `v5.0` Productions

1. Read `REGISTER.md` + this `MASTER_EXPLAINER_ENGINE_V5_BENCHMARK.md` (Rule #0).
2. Pick format (`1280×720` YouTube or `720×1280` Reels/Shorts) and theme (`v5-Editorial-Light` or `v5-Cyber-Dark`).
3. Write tight, unbroken documentary/storyteller script; synthesize with **`rate="+10%"`** (`hi-IN-SwaraNeural`) and extract **word-level timestamps** (`WordBoundary` / `faster-whisper`).
4. Build HyperFrames composition using concrete interactive mockups, dot-matrices, Figma highlight boxes, cursor clicks, word-synced caption pills, and 5-bar waveform footer.
5. Mix audio: `+10%` Narration + Continuous ducked BGM (`sidechaincompress`, floor ~`-22 dBFS`) + cut/click/pop/chime SFX → **`-14.0 LUFS`**.
6. Verify locally: `py_compile`, dry-run build, `hyperframes lint` (**0 errors, 0 warnings**), `hyperframes snapshot` contact-sheet visual review.
7. Run CI with **Rule #9 fail-closed Anti-Static-Frame QC gate** and publish direct `.mp4` via `gh release upload`.

---

## 5. Locked Verified Production Proof (`claude-v5-pilot-60s`) — `2026-12-28`

This exact production is locked as the **official `v5.0` line-by-line reference implementation**:

- **Reference Code & Workflow:**
  - Builder: `explainer-engine-v5/claude-v5-pilot-60s/build_v5_pilot.py`
  - Shared TTS & Word Sync: `explainer-engine-v4/shared/azure_tts.py` (`storyteller` preset locked at `rate="+10%"` + `align_word_timings()`)
  - CI Workflow: `.github/workflows/claude-v5-pilot-60s.yml`
  - PR: `#168` (`https://github.com/sanskaroot/root-media-cloud/pull/168`) — **MERGED**
- **Verified CI Output (`Run #52209674899` — `1m 51s` SUCCESS):**
  - Release Tag: `claude-v5-pilot-60s`
  - Direct MP4: `https://github.com/sanskaroot/root-media-cloud/releases/download/claude-v5-pilot-60s/claude-v5-pilot-60s.mp4`
  - Format: `61.83s` | `1280×720` | `30 fps` | `H.264 + AAC` | `14,631,632 bytes` (`14.0 MiB`)
  - Shot Pacing: `20` unique shots (`avg = 3.00s`, `max = 3.00s`) across Dual Modes (`Editorial Light ↔ Cyber Dark Climax ↔ Editorial Light`)
  - **Rule #9 Anti-Static-Frame QC (`motion_qc.json`):** `frames = 62`, **`mean_abs_diff_avg = 11.901`** (+161% vs `v4.3`!), `min = 1.186`, `max = 208.506`, **`max_consecutive_static_seconds = 0`**

### Exact Line-by-Line Reproduction Recipe (For Any Human or AI Agent)
1. **Dependencies:** `Node 22.19.0` (`gsap: 3.14.2`), `Python 3.12`, `ffmpeg`, `edge-tts`, `hyperframes@0.10.72` (`npx --yes hyperframes@0.10.72`).
2. **TTS + Word Timestamps:**
   - Call `azure_tts.synthesize(text=..., emotion="storyteller", voice="hi-IN-SwaraNeural", lang="hi-IN")` (uses `AZURE_SPEECH_KEY` + `AZURE_SPEECH_REGION=centralindia`, `rate="+10%"`, strict `450,000 chars/month` F0 cap).
   - Measure `v_dur = ffprobe_dur(voice_mp3)` and align words via `azure_tts.align_word_timings(text, v_dur, rate="+10%")`, grouping into `3–5` word chunks (`group_captions()`, never leaving a 1-word trailing orphan).
3. **BGM + Sidechain Ducking + SFX Mix (`-14 LUFS`):**
   - Generate `118 BPM` ambient pad WAV (`make_bgm`) + synthesized `whoosh`, `pop`, `chime`, `click`, `laser` WAVs (`make_sfx`).
   - Filtergraph:
     - `[0:a]adelay=160|160,apad=whole_dur=TD,atrim=0:TD,asplit=2[vmain][vsc]`
     - `[1:a]volume=0.85,apad=whole_dur=TD,atrim=0:TD[bgm]`
     - `[bgm][vsc]sidechaincompress=threshold=0.025:ratio=6:attack=25:release=260[bgm_ducked]`
     - Mix `[vmain][bgm_ducked]` + delayed per-shot SFX via `amix`, then master with `loudnorm=I=-14:TP=-1.5:LRA=11`.
4. **HTML + GSAP Rules (Zero Lint Errors/Warnings):**
   - Put `index.html` at the project root (never pass a file path to `hyperframes render`, always `render .`).
   - Drive particle canvas, 5-bar waveform, 100-block matrix fill, typing carets, mascot breathing, step pills, dark/light `stage.classList.toggle("dark-mode", ...)`, and word-pill highlights deterministically inside `syncAll(t)`.
   - Use `immediateRender: false` on repeated `#sweep` / `.pop-el` / camera-rig tweens after shot `0`.
5. **Local Pre-PR Gate:** `python3 -m py_compile ...` → `npx hyperframes@0.10.72 lint index.html` (`0 errors, 0 warnings`) → `hyperframes snapshot` contact-sheet inspection.
6. **CI Render + Rule #9 Fail-Closed Gate + Release Upload:** Render at `--fps 30 --quality high --workers 1`, mux `.m4a` with `-c:v copy -c:a copy -shortest`, run 1-fps `48×27` grayscale MAD check (fail if `> 4` consecutive seconds `< 0.8`), then `gh release upload <TAG> <MP4> --clobber`.

