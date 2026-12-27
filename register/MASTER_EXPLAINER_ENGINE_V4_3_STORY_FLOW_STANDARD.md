# MASTER EXPLAINER ENGINE — v4.3 Story-Flow & Live-Typing Benchmark Standard

> **STATUS:** **CURRENT ACTIVE BENCHMARK** (approved by user on 2026-12-27; supersedes `v4.2`).
> **RULE #0:** Every human and AI agent **MUST** read this document and `REGISTER.md` completely before building any new video in `sanskaroot/root-media-cloud`.

---

## 1. Verified Reference Production (`claude-v4-3-hook-60s`)

- **Source builder:** `explainer-engine-v4/claude-v4-3-hook-60s/build_hook_v4_3.py`
- **TTS engine:** `explainer-engine-v4/shared/azure_tts.py` (`storyteller` preset)
- **Workflow:** `.github/workflows/claude-v4-3-hook-60s.yml`
- **PR:** `#164` (`https://github.com/sanskaroot/root-media-cloud/pull/164`)
- **Verified Actions Run:** `#52130084738` (**SUCCESS** in `2m 56s`)
- **Release Tag:** `claude-v4-3-hook-60s`
- **Direct `.mp4`:** `https://github.com/sanskaroot/root-media-cloud/releases/download/claude-v4-3-hook-60s/claude-v4-3-hook-60s.mp4`
- **Specs:** `78.87s` | `1280×720` | `30 fps` | H.264 + AAC | `32,920,556 bytes` (`31.4 MiB`)

### Measured Rule #9 Anti-Static-Frame QC (`v4.2` vs `v4.3`)

| Metric | `v4.2` (`#52128417552`) | **`v4.3` (`#52130084738`)** | Change |
|---|---:|---:|---:|
| Frames sampled (`1 fps`) | 69 | **79** | — |
| Mean abs diff (avg) | 4.053 | **4.557** | **+12.4%** |
| Mean abs diff (min) | 1.002 | **1.285** | **+28.2%** |
| Mean abs diff (max) | 18.037 | **20.887** | **+15.8%** |
| Low-motion threshold | 0.8 | **0.8** | — |
| Max consecutive static seconds | 0 | **0** | PASS |

---

## 2. Core Upgrades Locked in `v4.3`

### A. Unbroken Documentary Storyteller Voice (`azure_tts.py`)
- Synthesize **each cohesive narrative arc / hook in ONE continuous Azure F0 SSML request** using `emotion="storyteller"` (avoid splitting into separate per-sentence HTTP calls with artificial `0.22s` silence gaps).
- **Voice:** `hi-IN-SwaraNeural` (region `centralindia`), strict F0 free-tier guard **`450,000 chars/month`** with auto-fallback to `edge-tts`.
- **Current `v4.3` measured speed (pending user-selected speedup calibration):**
  - SSML preset: `style="general"`, `rate="-2%"`, `pitch="-1%"`
  - Inline `<break>` marks: `...` → `220ms`, `—` → `160ms`, `।` → `180ms`, `!` / `?` → `260ms`
  - Hook script: **159 words / 798 characters**
  - Measured voice duration: **`78.02s`** (total video with `0.18s` lead + padding: `78.87s`)
  - Effective pace: **`122.3 WPM`** (`10.23 chars/sec`)
- **Speed calibration table (for next iteration once user confirms):**
  - `rate="0%"` → ~`76.5s` (`124.8 WPM`)
  - `rate="+5%"` → ~`72.8s` (`131.0 WPM`)
  - `rate="+8%"` → ~`70.8s` (`134.8 WPM`)
  - `rate="+10%"` → ~`69.5s` (`137.2 WPM`)
  - `rate="+12%"` → ~`68.3s` (`139.7 WPM`)
  - `rate="+15%"` → ~`66.5s` (`143.5 WPM`)
  - `rate="+18%"` → ~`64.8s` (`147.2 WPM`)

### B. Live Character-by-Character Typing & Kinetic Moving Text on EVERY Shot
- Register every shot's `kicker`, `sub`, `flash-sub`, and `prompt` inside `TYPING[]` and reveal deterministically in `syncAll(t)` with a blinking golden caret (`.caret`, `.caret-sm`).
- Animate hero headlines, cards, and strike pills with `back.out(1.6)` spring-pop stagger (`y: 28→0`, `scale: 0.9→1`, `opacity: 0→1`).

### C. Topic-Related Moving Ambient Background (`#ambientLayer`)
- Layer floating translucent parallax chips relevant to the video topic (`</>`, `{ }`, `AI`, `WEB`, `PLAN`, `CODE`, `DOC`, `⚡`, `📊`, `🌐`, `💡`, `⌘`) with sinusoidal `translateX/Y` + `rotate` drift inside `syncAll(t)`.
- Counter-rotating dashed & solid orbit rings (`#orbit1`, `#orbit2`) driven by the GSAP timeline.
- Horizontal gliding data-stream lines (`#st1`, `#st2`, `#st3`) driven deterministically in `syncAll(t)` using modular arithmetic (`% 1950`) so HyperFrames lint reports **0 errors, 0 warnings** regardless of measured voice duration.

### D. Inherited Golden Guarantees from `v4.1` / `v4.2`
1. **HyperFrames (`0.10.72`) + GSAP (`3.14.2`)**, pure 2D + CSS Perspective + Canvas particles (`1280×720`, `30 fps`, H.264 + AAC).
2. **Rapid-Cut Hard Cap:** Every shot **`≤ 5.0s`** (`v4.3` achieved `18` shots, avg `~4.38s` on the `78.87s` render).
3. **Continuous Camera Rig:** Every shot animates its own camera rig (`zoom-in`, `zoom-out`, `pan-left`, `pan-right`) + `light-sweep` + synthesized `whoosh`/`pop`/`chime` SFX normalized to `-14 LUFS`.
4. **Fail-Closed CI Motion QC (Rule #9):** 1-fps grayscale MAD check (`scale=48:27`) failing CI if any consecutive run of **`> 4.0s`** is below `0.8`.
5. **Direct Release MP4 Upload (Rule #2):** Always upload final `.mp4` via `gh release upload` inside GitHub Actions; never commit binaries to Git (Rule #1).

---

## 3. Exact Build & Verification Checklist for Future Videos

1. Read `REGISTER.md` + this file (`v4.3`).
2. Write cohesive, tightly flowing documentary script (no fragmented bullet reading).
3. Build shots at **`≤ 5.0s` per shot** with unique layouts, live character typing, spring pops, and topic-specific `#ambientLayer` chips.
4. Run `python3 -m py_compile <builder>.py && python3 <builder>.py`.
5. Run `npx --yes hyperframes@0.10.72 lint index.html` → must pass **0 errors, 0 warnings**.
6. Run `hyperframes snapshot . --at ...` and inspect `contact-sheet.jpg` visually for crisp Hindi *matras*, active mid-type carets, and ambient background movement.
7. Include Rule #9 fail-closed Anti-Static-Frame QC gate + direct GitHub Release upload in `.github/workflows/<name>.yml`.
8. Open PR, merge, trigger workflow, verify Release `.mp4` + `motion_qc.json`, and share direct link.
