# Master Explainer Engine Benchmark v6.0 — Y6-Style Hybrid Blender Cycles + Nano 2.5D Reel Standard

> **Scope:** 9:16 Vertical Photorealistic Documentary / Science / Safety Reels (`720×1280`, `30 fps`, ~30–90s), modeled after **`Y6.mp4`** (`@MeanwhileDivy` — *Electric Shock? Never Make This Mistake!*).
> *(For 16:9 / 9:16 UI-mockup, code-walkthrough, and kinetic typography explainers, keep using `register/MASTER_EXPLAINER_ENGINE_V5_BENCHMARK.md`.)*

---

## 1. Reverse-Engineered Visual & Audio DNA (`Y6.mp4` Benchmark)

| Dimension | `Y6.mp4` Reference Target | v6.0 Hybrid Implementation |
|---|---|---|
| **Resolution & FPS** | Vertical `9:16`, `30 fps` | `720×1280`, `30 fps`, `H.264` + `AAC` |
| **Scene Pacing** | `19` cuts / `82.9s` (`avg=4.27s`, rapid whip-pans) | `3.50s` avg cut (strictly `≤ 5.0s` per Rule #7) |
| **Layer 1: Plates** | Real photos / hyper-real 3D props (zero boxy low-poly) | **Hybrid:** Blender 4.0 Cycles for 3D glass/metal/copper + Nano (`generate_image`) for humans/organic/molded assemblies |
| **Layer 2: 2.5D Motion** | Continuous Ken Burns + directional whip-pans (`motion_avg ~50`) | GSAP `3.14.2` continuous pan/zoom/shake + 0.22s whip-pan slide + motion blur streak (`motion_avg=20.705`, `min=3.412`) |
| **Layer 3: Dynamic FX** | Glowing vector highlights, X-ray scan beam, flow arrows, electric sparks | Canvas2D branching lightning bolts, animated CT coil chevrons, glowing button halo, self-drawing SVG checkmarks |
| **Layer 4: Atmosphere** | Soft window sunbeams, subtle vignette, floating dust motes | Soft blurred gradient `.sun-beams`, dark vignette, 44 seeded floating Canvas2D dust motes |
| **Audio Mix** | Tight `-16.15 LUFS`, zero dead air, dark tension BGM + SFX | Azure `hi-IN-SwaraNeural` (`+10%` locked) + 122 BPM sub-drone BGM (`sidechaincompress`) + `zap`/`whoosh`/`pop`/`spark`/`chime` SFX mastered to `-14.0 LUFS` |

---

## 2. Golden Hybrid Rule: Blender Cycles vs Nano Selection

Learned directly from `Y5` (rejected boxy Three.js) vs `Y6` (accepted hybrid):

1. **Use Blender 4.0 Cycles (`blender_plates.py`) ONLY where raytraced physics & procedural geometry beat AI plates:**
   - **Refractive Glass & Caustics** (`plate_04_spheres.jpg`): Pure `Principled BSDF` (`Transmission Weight=0.97`, `IOR=1.54`, `Volume Absorption`) + soft edge-faded internal `LayerWeight` core sphere (never leave `visible_transmission=True` on raw point lights or they appear as white discs!).
   - **Dense Winding / Precision Metal Coils** (`plate_06_coil.jpg`): 84 radial torus windings oriented cleanly via `tangent.to_track_quat("Z", "Y")` + procedural metallic copper roughness/bump + curved Bezier PVC cables clearing the front arc (`y=-0.46`) into the center bore (`y=0.04`).
   - **Render Settings (CPU without OIDN on Ubuntu 24.04):** `CYCLES`, `samples=72`, `adaptive_threshold=0.015`, `sample_clamp_direct=8.0`, `sample_clamp_indirect=3.0`, `AgX - Medium High Contrast`, wrap `use_denoising` in `try/except`.
2. **Use Nano (`generate_image`, `AspectRatio="9:16"`) for Organic, Human, & Complex Molded Assemblies:**
   - Human hands gripping appliances (`plate_01_mixer.jpg`), weathered natural wood (`plate_02_stick.jpg`), translucent X-ray anatomy (`plate_03_xray.jpg`), complex embossed/screwed DIN enclosures (`plate_05_rccb.jpg`), oxidized multi-spring breaker mechanisms (`plate_07_trip.jpg`), and photorealistic Indian lifestyle portraits (`plate_08_share.jpg`).
   - Crop/compress generated plates cleanly to `720×1280` JPEG (`~55–370 KB` each) so Git stays ultra-lightweight.

---

## 3. Step-by-Step Reproducible Production Process

1. **Plate Generation (`explainer-engine-v6/<slug>/`):**
   - Generate human/organic/complex plates via `generate_image` (`9:16`), crop/resize to `720×1280` `.jpg` in `assets/plates/`.
   - Run `python3 blender_plates.py` to render Cycles 3D physics plates (`plate_04`, `plate_06`, etc.) to `720×1280` `.jpg`.
   - **Mandatory Visual Gate:** Inspect every single `.jpg` plate with `view_file` before writing overlays.
2. **Composition & FX Engine (`build_y6_reel.py` + `reel_engine.js`):**
   - Keep `index.html` concise (`<200` lines) by placing procedural Canvas2D + HUD timing in external `reel_engine.js`.
   - Use `immediateRender: false` on every GSAP `fromTo` after shot 0 (`i > 0`) so cuts never flash early.
   - Run offline dry-run & lint:
     ```bash
     npm install
     python3 -m py_compile build_y6_reel.py
     python3 build_y6_reel.py
     npx --yes hyperframes@0.10.72 lint index.html   # Must be 0 errors, 0 warnings
     ```
3. **Overlay Alignment Gate (`hyperframes snapshot`):**
   - Capture mid-cut timestamps (`npx --yes hyperframes@0.10.72 snapshot . --at ... --out .../scratch/snap`).
   - Open `contact-sheet.jpg` via `view_file` and verify pixel alignment:
     - Lightning/spark endpoints hit exact contact points.
     - Pill badges (`20 mA`, `100 mA ⚡`) sit cleanly on their spheres without clipping.
     - Halos (`rccbHalo`) circle the exact `T` dome center.
     - CT coil flow chevrons (`drawChevrons(x, ...)`) travel dead-center down each wire (`x=262` orange, `x=430` blue).
     - Checklist cards never overlap faces.
4. **Git & GitHub Actions Cloud Render (`.github/workflows/y6-electric-safety.yml`):**
   - Commit ONLY source scripts, `package*.json`, `.gitignore`, compressed `.jpg` plates, and workflow YAML (Rule #1 — never commit `renders/`, `assets/audio/`, `index.html`, `node_modules/`, or `.mp4`).
   - Open PR -> User merges -> Trigger `workflow_dispatch` on `main`.
   - CI runs `build_y6_reel.py --generate-tts` -> `hyperframes render .` -> `ffmpeg` audio mux -> **Rule #9 1 fps fail-closed motion QC** -> `gh release upload <tag> <file>.mp4 --clobber`.
   - Download QC artifact, verify `motion_qc.json` (`max_consecutive_static_seconds == 0`) & `ffprobe`, and deliver the direct `.mp4` Release URL.

---

## 4. Verified Production Proof (`y6-electric-safety`)

- **Pipeline Dir:** `explainer-engine-v6/y6-electric-safety/`
- **Workflow:** `.github/workflows/y6-electric-safety.yml`
- **PRs Merged:** `#171` (Initial Nano 2.5D pipeline) + `#172` (Hybrid Blender 4.0 Cycles + Nano upgrade)
- **Production Run:** `#52291234570` (**SUCCESS** in `2m 36s`)
- **Direct MP4 Release:** `https://github.com/sanskaroot/root-media-cloud/releases/download/y6-electric-safety/y6-electric-safety.mp4`
  - `720×1280` (`9:16`), `30 fps`, `H.264` + `AAC`, Duration **`32.53s`**, Size **`28,736,878 bytes`** (`27.4 MiB`)
- **Rule #9 QC Verified:** `frames=33`, **`mean_abs_diff_avg=20.705`**, `min=3.412`, `max=79.752`, **`max_consecutive_static_seconds=0`**.

---

## 5. Voice & Tone Matching Roadmap (`v6.1` Next-Video Upgrade Spec)

Audio analysis of `Y6.mp4` (`@MeanwhileDivy`) showed a **deep, expressive Indian Male narrator** (`median_f0 = 122.1 Hz`, `p25–p75 = 103.2–148.1 Hz`) with close-mic chest warmth and dynamic sentence inflection, whereas `y6-electric-safety` used `hi-IN-SwaraNeural` (female voice, `~210+ Hz`).

To match `Y6.mp4` voice & tone in upcoming videos:
1. **Free Instant Upgrade (Azure F0 Central India + Broadcast EQ — Zero Extra Cost):**
   - Switch narrator to **Male Neural Voice**: `hi-IN-MadhurNeural` (or test `hi-IN-ArjunNeural` / `hi-IN-AaravNeural` multilingual for Hinglish tech terms) with baseline **`pitch="-6%"` to `"-8%"`** (pulls F0 into the warm `115–130 Hz` male documentary band).
   - **Scene-by-Scene Dynamic SSML Prosody:**
     - Hook (`0–4s`): `rate="+14%"`, `pitch="-2%"` (sharp urgent question)
     - Danger/Shock (`4–12s`): `rate="+8%"`, `pitch="-8%"` + `<break time="140ms"/>` before shock numbers
     - Mechanism/Reveal (`12–25s`): `rate="+12%"`, `pitch="-5%"`
   - **FFmpeg Close-Mic Creator Mastering Chain:**
     `highpass=f=75, equalizer=f=145:t=q:w=1.2:g=3.5, equalizer=f=3200:t=q:w=1.8:g=2.5, acompressor=threshold=-18dB:ratio=3.5:attack=8:release=80` before `sidechaincompress` + `-14 LUFS` `loudnorm`.
2. **Exact Identity Match (100% Same Voice Print):**
   - Azure F0 Free Tier blocks Custom Neural Voice cloning. For an exact personal voice print, either record clean 30s human voiceover on phone/mic and feed it directly into the same FFmpeg EQ/ducking chain, or clone the user's own 15–30s voice sample via GPU `XTTS-v2` / `Chatterbox` / `ElevenLabs`. *(Never clone third-party creators' voices without permission.)*
