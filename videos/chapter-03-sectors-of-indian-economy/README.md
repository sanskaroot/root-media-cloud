# Topic 3: Sectors of the Indian Economy — Documentary Series

A 15-clip, 16:9 (`1280x720`) educational cinematic explainer documentary series built with **Three.js**, **GSAP 3.14.2**, and **HyperFrames**.

## Structure
- `storyboard.md` — Complete 15-clip (150s) beat-by-beat storyboard with camera continuity.
- `shared/studio.css` & `shared/studio-engine.js` — Shared 3D studio stage, consistent Indian female educator in formal blazer, ~38% translucent glass panels, and deterministic GSAP/Three.js timeline sync.
- `clip-01.html` to `clip-15.html` — 10-second modular clips covering 100% of Chapter 3:
  - **Clip 01:** Intro & 5 Economic Sectors Overview
  - **Clip 02:** Primary Sector (Role & Importance)
  - **Clip 03:** Secondary Sector (Role & Importance)
  - **Clip 04:** Tertiary Sector (Role & Importance)
  - **Clip 05:** Quaternary & Quinary Sectors
  - **Clips 06–08:** All 16 Revolutions in Primary Sector (detailed + summary table)
  - **Clip 09:** GDP Contribution of Sectors (1950–51 to 2021–22)
  - **Clip 10:** Employment Growth Rate in Secondary Sector
  - **Clips 11–12:** All 10 Sunrise Sectors of Indian Economy
  - **Clip 13:** Organised vs Unorganised Sectors Comparison
  - **Clips 14–15:** All 6 Practice Questions, Hints & Solutions + Series Outro

## Local Commands
```bash
npm install
npx hyperframes lint clip-01.html
npx hyperframes snapshot clip-01.html --at 2,5,8
npx hyperframes render clip-01.html --output renders/clip-01.mp4 --fps 24 --quality draft --workers 1
```
