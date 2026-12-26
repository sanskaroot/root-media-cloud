# Master Educational Video Benchmark — Final Official Baseline (v2)

**Status:** **LOCKED FINAL BASELINE** (Approved by user on 2026-12-26)  
**Golden Reference Project:** `videos/chapter-03-sectors-v2/`  
**Golden Reference Workflow:** `.github/workflows/chapter-03-sectors-v2-tts.yml`  
**Golden Reference PR:** https://github.com/sanskaroot/root-media-cloud/pull/151 (merged `2026-12-26T01:58:17Z`)  
**Golden Verified Run:** https://github.com/sanskaroot/root-media-cloud/actions/runs/51880836367 (**SUCCESS**)  
**Verified Artifact:** `chapter-03-sectors-indian-economy-v2` (ID `17885984250`, **`127,407,507 bytes` / ~121.5 MiB**)

> **Rule for all future videos (Humans & AI Agents):**  
> Every future educational documentary in `sanskaroot/root-media-cloud` **MUST** use this document as its starting baseline. Improve video-by-video on top of this standard, and register every upgrade in `REGISTER.md`. Never regress below this baseline quality.

---

## 1. Non-Negotiable Quality Standards

| Dimension | Locked Baseline Specification |
|---|---|
| **Format** | `1280×720` (16:9 landscape), `24 fps`, H.264/yuv420p, AAC `192k` audio |
| **Color Palette & Freshness** | Bright, nature-inspired daylight theme (`#e0f4ff → #effaf3 → #fefae8`), soft diagonal sunlit rays, layered rolling emerald hills (`#b7e4c7`, `#74c69d`, `#40916c`), frosted light glass cards (`rgba(255,255,255,0.86)`) with deep forest ink (`#0f2922`) |
| **Typography & Readability** | High-contrast large readable fonts: XL Titles `48px`, LG Titles `40px`, Card Titles `20–23px`, Card Body `15.5–17.5px`, Live Caption Strip `19px` white on `rgba(15,41,34,0.9)` |
| **3D Nature Motion** | Deterministic Three.js (`0.160.0`) floating stylized leaves + sunlit golden pollen motes driven purely by `tl.time()` — **zero `Math.random()`**, **zero `Date.now()`**, **zero auto `requestAnimationFrame`** |
| **Educator Character** | Consistent expressive Indian female mentor SVG (`StudioV2.mountEducatorV2`) in tailored teal-emerald blazer, ivory blouse, gold leaf brooch, jhumkas, slender teaching pointer, blinking every ~3.8s, breathing, gentle head/arm gesture, and deterministic speaking mouth (`#edu-mouth`) synced to audio |
| **Voice / Narration** | Free **Edge TTS** Indian neural voice (`en-IN-NeerjaNeural`, rate `-4%`) generated directly in GitHub Actions; **100% full script narration** — nothing skipped or truncated |
| **Duration & Sync** | **Audio-driven dynamic duration** (`ffprobe` measured MP3 duration + `0.65s` pad); live bottom caption strip + `.active-cue` emerald card highlight ring synced to cue timestamps |
| **Audio Mastering** | Concatenated via FFmpeg and loudness-normalized with `-af "loudnorm=I=-14:TP=-1.5:LRA=11"` |
| **Engine Stack** | Node.js `22.19.0`, Python `3.12`, `gsap@3.14.2` (`paused: true` registered on `window.__timelines.root`), `three@0.160.0`, `hyperframes@0.10.72`, `edge-tts`, `ffmpeg` |

---

## 2. Exact Project File Layout (Copy This Structure)

```text
videos/<chapter-slug>/
├── .gitignore                 # Ignore node_modules/, renders/, audio/, build/, index.html
├── package.json               # Pinned gsap: 3.14.2, three: 0.160.0
├── README.md                  # Short summary of chapter & commands
├── scenes.json                # 100% full script + structured scene cards + narration cues
├── build_v2.py                # TTS generator + ffprobe duration measurer + HTML builder
└── shared/
    ├── studio-v2.css          # Light nature-inspired high-contrast theme + caption strip
    └── studio-engine-v2.js    # Rolling hills + educator SVG rig + deterministic Three.js leaves
```

And one GitHub Actions workflow:
```text
.github/workflows/<chapter-slug>-tts.yml
```

---

## 3. Line-by-Line Reproduction SOP (For Any Human or AI Agent)

### Step 1 — Create Project & Install Dependencies
1. Branch from latest `main`:
   ```bash
   git fetch origin main && git checkout -b feat/<chapter-slug> origin/main
   ```
2. Copy the golden template files from `videos/chapter-03-sectors-v2/`:
   - `package.json`
   - `.gitignore`
   - `shared/studio-v2.css`
   - `shared/studio-engine-v2.js`
   - `build_v2.py`
3. Install Node dependencies:
   ```bash
   npm install --prefix videos/<chapter-slug>
   ```

### Step 2 — Author `scenes.json` (Full Script, Zero Skips)
1. Break the user's entire chapter script into logical teaching scenes (typically 12–22 scenes; every single bullet, table row, formula, example, and practice MCQ must be included).
2. Choose the matching layout for each scene from `build_v2.py`:
   - `cards-5` — 5-column overview or summary cards
   - `grid-2` — 2×2 role/importance or detailed cards (supports optional `meta` line)
   - `grid-3` — 3×2 compact matrix (6 items)
   - `grid-5-list` — 5 stacked horizontal list cards (great for Sunrise/feature lists)
   - `compare-table` — 3-column comparison table (`rows: [[aspect, left, right], ...]`)
   - `gdp-chart` — Multi-year 3-bar chart + 3 bottom insights
   - `quiz-3` — 3 stacked MCQ cards with full answer keys & explanations
3. Write natural, warm, student-friendly Indian English sentences inside each scene's `"cues": [...]` array. Every sentence will be **both** spoken by the Indian TTS voice **and** displayed in the live bottom caption strip in sync.

### Step 3 — Build & Lint Locally (Dry-Run Mode)
1. Run the builder without TTS first to verify HTML generation and estimated total runtime:
   ```bash
   cd videos/<chapter-slug>
   python3 build_v2.py
   ```
2. Copy any scene to `index.html` and run `hyperframes lint`:
   ```bash
   cp build/scene-01.html index.html
   npx --yes hyperframes@0.10.72 lint index.html
   ```
   **Mandatory Gate:** **0 errors, 0 warnings** before moving on. (Never use overlapping GSAP `className` tweens — toggle `.active-cue` deterministically inside `syncCues(t)`.)

### Step 4 — Visual Snapshot QC (Mandatory Before Pushing)
1. Capture PNG snapshots of at least the intro scene, a dense data/chart/table scene, and a quiz/summary scene:
   ```bash
   npx --yes hyperframes@0.10.72 snapshot . --at 8 --out /tmp/snap-01
   ```
2. Open and visually inspect every PNG:
   - Is all text sharp, large, and effortless to read on the light background?
   - Does the educator character look clean with zero clipping over cards or captions?
   - Are the nature leaves, hills, and sunlit glow balanced and fresh?
   - Is the live caption strip crisp and uncluttered?
   Fix any visual flaw immediately and re-snapshot.

### Step 5 — Configure the GitHub Actions Workflow
Copy `.github/workflows/chapter-03-sectors-v2-tts.yml` to `.github/workflows/<chapter-slug>-tts.yml` and update:
- `name:` and `concurrency.group:`
- Directory path (`videos/<chapter-slug>`)
- Loop count `$(seq -w 1 <TOTAL_SCENES>)`
- Output MP4 name and artifact name

**CRITICAL Technical Rules (Lessons Learned from v1 → v2):**
1. **`hyperframes render` requires a project directory containing `index.html`:** Always run:
   ```bash
   cp "build/scene-${i}.html" index.html
   npx --yes hyperframes@0.10.72 render . --output "../../renders/v2-scenes/scene-${i}.mp4" --fps 24 --quality draft --workers 1
   ```
   Passing `build/scene-01.html` directly to `hyperframes render` **will fail**.
2. **Dynamic audio duration:** Run `python3 build_v2.py --generate-tts --voice en-IN-NeerjaNeural` in CI so every scene's `data-duration` equals its real `ffprobe`-measured MP3 duration + `0.65s`.
3. **Loudness normalization:** Always concatenate with `-af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k`.
4. **Ignore generated artifacts:** Keep `.gitignore` excluding `node_modules/`, `renders/`, `audio/`, `build/`, and temporary `index.html`.

### Step 6 — Open PR, Merge, Trigger Render & Verify Artifact
1. Commit source files only, push branch, and open a PR into `main`.
2. After PR merge, trigger the workflow:
   ```bash
   gh workflow run <chapter-slug>-tts.yml -R sanskaroot/root-media-cloud --ref main -f quality=draft -f voice=en-IN-NeerjaNeural
   ```
3. Confirm `conclusion: success` and inspect the uploaded artifact size via:
   ```bash
   gh api repos/sanskaroot/root-media-cloud/actions/runs/<RUN_ID>/artifacts --jq '.artifacts[] | {id, name, size_in_bytes}'
   ```
4. Log the PR, Run URL, Artifact ID/size, and any new improvements back into `REGISTER.md` so the benchmark keeps evolving!

---

## 4. Iterative Upgrade Roadmap (Video-by-Video)
Keep this baseline intact and layer future enhancements one by one:
- Exact **word-level timestamps** from `edge-tts` `WordBoundary` events (or `whisper.cpp`) for per-word karaoke caption highlighting.
- Subtle **nature ambient SFX bed** (very soft morning breeze/chime transitions ducked under narration).
- More **domain-specific 3D props** (e.g., 3D globe, animated SVG map, molecule/circuit models) paired with the floating leaves.
- Additional **Hindi (`hi-IN-SwaraNeural`) / Hinglish** voice track toggle alongside `en-IN-NeerjaNeural`.
