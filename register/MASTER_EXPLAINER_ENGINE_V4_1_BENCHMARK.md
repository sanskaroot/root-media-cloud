# Master Explainer Engine Benchmark v4.1 — HyperFrames Blueprint (Final Upgraded Standard)

**Date:** 2026-12-26  
**Repository:** `sanskaroot/root-media-cloud`  
**Engine Chosen:** **HyperFrames (`HTML + CSS + JS + GSAP 3.14.2`)** — 100% Apache 2.0 open-source free at any team size (no Remotion 4+ seat/render fee).  
**Golden v4.1 Sample Project:** `explainer-engine-v4/sample-10s/`  
**Golden v4.1 Workflow:** `.github/workflows/explainer-engine-v4-sample-10s.yml`  
**Status:** **UPGRADED & LOCKED** (merges & upgrades v2 Final Baseline + v3 Visual DNA + v4 Anti-Template Leap + 16-minute Blueprint).

---

## 1. Core Mandate (Non-Negotiable for Every Future Video)
1. **No Repeated Shell:** Every 2–5 seconds must bring a real visual change, shot cut, or fresh composition — never pin the same flat SVG avatar + same card grid across an entire film.
2. **Script & Strong First 30-Second Hook:** Open with high-energy kinetic beats (digital timer, `ZERO → PRO`, punch zoom, problem → promise).
3. **Clean Hindi/Hinglish Voice:** Own recording (best), `AI4Bharat Indic Parler-TTS` (via GPU/Colab), or `edge-tts` (`hi-IN-SwaraNeural`) for fast CI builds. Capture real **`WordBoundary`** (or `Whisper`) timestamps for exact sync.
4. **Real Sound Design & Audio Mix:** Transition `whoosh`, button/card `pop/click`, checkmark `chime`, plus optional royalty-free music ducked under narration (`FFmpeg sidechaincompress`, `-14 LUFS`, `AAC 192k`). All third-party assets tracked in `assets/LICENSES.md`.
5. **Real Screen Recording + Honest Placeholders:** Use user-recorded OBS clips in `assets/screens/` wherever available; clearly label animated UI mockups/live-typing demos where real footage is pending. Never fake "real footage".
6. **Pure 2D + CSS Perspective (No Heavy GPU/Blender Required):** `#07122B` navy background, `#1B3A6B` perspective grid, `#2F80FF` glow, `#FFC83D` gold accents, `#FF5C5C` warnings, `#FFFFFF` crisp text, seeded deterministic Canvas particles, and light sweeps.
7. **Direct `.mp4` GitHub Release Delivery:** Always run `gh release upload` **inside GitHub Actions** (`permissions: contents: write`) so every render delivers a direct `.mp4` link automatically.

---

## 2. Standard 13-Component Architecture (Modular Blueprint)
For full 12–16 minute videos built in blocks (`Block01 0–3m`, `Block02 3–6m`, `Block03 6–12m`, `Block04 12–16m`):
- `Background` • `Particles` • `Presenter` • `PiP` • `KineticTitle` • `CardStack` • `BigNumber` • `ProgressBar` • `ScreenDemo` • `SplitScreen` • `Diagram` • `PricingTable` • `EndScreen`
- Driven by `script/scenes.json` (`id`, `type`, `text`, `duration`, `assets`) — durations measured from real voice files, **never** hardcoded.

---

## 3. Gated Production Pipeline (Stop & Show After Each Gate)
1. **Gate 1 — 10s Test Sample (DONE in `explainer-engine-v4/sample-10s/`):**
   - Beat 1 (`0.0–2.3s`): Ticking digital clock hook (`03:00:00 → 00:00:10`) + punch zoom
   - Beat 2 (`2.3–5.0s`): Kinetic **`ZERO → PRO`** + self-drawing gold SVG arrow
   - Beat 3 (`5.0–7.6s`): Live character-by-character Hindi typing + blinking caret + moving mouse cursor click
   - Beat 4 (`7.6–10.0s`): 3 staggered output cards (`Research`, `Design`, `Code`) with self-drawing checkmarks + **`ASK LESS. CREATE MORE.`**
   - Audio: `hi-IN-SwaraNeural` + `WordBoundary` JSON + synthesized `whoosh` (2.15s, 4.85s, 7.45s), `pop` (7.05s), `chime` (8.10s) mixed to `-14 LUFS`
2. **Gate 2 — Full Component Showcase Reel:** Build all 13 reusable HyperFrames components with one sample frame each.
3. **Gate 3 — First 30–60s Hook:** Pause for user approval before building the rest of the film.
4. **Gate 4 — Modular Blocks (`Block01..Block04`):** Lint (`0 errors, 0 warnings`), inspect PNG contact sheets, verify no >5s static frames and clean Hindi *matras*.
5. **Gate 5 — Final Mix & Release:** Concat + Whisper/WordBoundary sync + SFX + `sidechaincompress` music ducking + `ffprobe` QC + automatic `gh release upload`.

---

## 4. Golden Hard Rules — Storage & Media Lifecycle
1. **Git Repo = Code Only:** Never commit `.mp4`, `.mov`, raw audio, or `renders/` into Git (`100 MB` file cap / `2 GB` push cap). Always list them in `.gitignore`.
2. **GitHub Releases = Final `.mp4` Hosting:** Upload finals inside GitHub Actions using `gh release upload` (`permissions: contents: write`). No total storage/bandwidth limit; max `2 GB` per file; gives a direct `.mp4` URL.
3. **Actions Artifacts = Temporary (`retention-days: 3` or `7`):** Free accounts share a `500 MB` Actions + Packages pool — clean up old artifacts after release verification.
4. **Raw Footage & Backups → External Cloud:** Use Google Drive / Cloudflare R2 / YouTube Unlisted (avoid Git LFS for heavy video — only 1 GB free).
5. **Cleanup Discipline:** Never delete text, source code, or Git history; always audit exact IDs/bytes before deleting Releases or Artifacts.
6. **Azure AI Speech — STRICT Free-Tier & Expressive Emotions (`explainer-engine-v4/shared/azure_tts.py`):** Stay strictly inside Azure F0 Free Tier (`500,000 chars/month`) with a hard `450,000 chars/month` safety cap. Use **SSML emotions** (`hook/excited`, `teach/cheerful`, `calm`, `warning/serious`, `secret/whispering`, `finale`) + `<break>` pauses with best Indian voices (`hi-IN-SwaraNeural` default, `hi-IN-MadhurNeural`, `en-IN-NeerjaExpressiveNeural`). Auto-fallback to free `edge-tts` if key/region is absent or cap is reached.


