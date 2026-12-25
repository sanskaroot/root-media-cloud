# Chapter 3 — Cinematic Storyboard & Screen Coverage Map

Project: Sanskaroot Kids
Chapter: Topic 3 — Sectors of the Indian Economy
Delivery: ONE complete 1280×720, 30 fps documentary; English narration; H.264/yuv420p + AAC 192 kbps.
Visual system: HyperFrames + GSAP, selective Three.js 2.5D/3D, HTML/CSS data boards, FFmpeg final assembly.

## Creative direction
A warm, premium educational-documentary look: deep midnight-blue/indigo foundations, saffron/gold highlights, teal for services/technology, fresh green for agriculture, crisp white/cream typography. A consistent friendly Sanskar host anchors the opening, transitions and recap. Motion should feel intentional and cinematic: layered parallax, subtle camera push-ins, kinetic headings, animated diagrams, data bars, timeline reveals, table-row focus and gentle light sweeps. No visual clutter behind dense text. Every board stays within 5% safe margins.

## Non-negotiable coverage rule
The source file is the content ledger. Each source heading, bullet, table row/cell, numeric value, MCQ option, answer-key item and explanation must map to one or more board IDs and narration segments. A board may split dense tables across multiple readable screens, but no data may be removed. Source wording remains recoverable in source.md. Any educational simplification is additive and must not change the original facts.

## Storyboard sequence

### S00 — Cinematic opening: India in motion
- Host welcomes learners; animated map silhouette of India connects farms, factories, transport, hospitals, labs and decision centres.
- On-screen title: “THE SECTORS OF THE INDIAN ECONOMY”.
- Narration introduces the idea that the economy is made of connected activities.
- Transition: camera travels from a field to a factory to a city skyline.

### S01 — Five-sector overview
- Five connected vertical pillars/cards: Primary, Secondary, Tertiary, Quaternary, Quinary.
- Explain each has a unique role in development, employment and growth.
- Use an animated value-chain ribbon to show interdependence.

### S02 — Primary sector
- Split boards: Role / Importance.
- Show agriculture, fishing, forestry, mining; natural-resource extraction and food production.
- Explain foundation of other products/industries and employment importance, especially in developing countries.
- Visual: crop growth, fishing boat, forest, mine; keep labels on-screen.

### S03 — Secondary sector
- Split boards: Role / Importance.
- Manufacturing and processing transform raw materials into finished goods.
- Infrastructure: roads, buildings, bridges.
- Value addition and industrial growth/modernization.
- Visual: raw material enters factory, assembly line, bridge/road construction.

### S04 — Tertiary sector
- Services: banking, retail, education, healthcare; support to primary/secondary via transport and finance.
- Importance: economic development, large share in developed economies, quality of life.
- Visual: service network connecting farmer, factory and family.

### S05 — Quaternary and Quinary
- Quaternary: information/knowledge services, research, consultancy, innovation, technology, knowledge economy and global competitiveness.
- Quinary: high-level decisions, executives, legislators, non-profit organizers; human health, education, culture, scientific research; strategic management and human development.
- Visual: research lab/data network, then civic/health/education leadership roundtable.
- Use a clear side-by-side comparison to distinguish knowledge work from high-level decision and human-service leadership.

### S06 — Primary-sector revolutions: visual atlas
- One visual card per revolution, with focus, aim and methods exactly as source:
  Green—agriculture/food grains/high-yield seeds and modern methods.
  White—dairy/milk/cooperatives and better breeding.
  Blue—fisheries/fish output/new species and aquaculture.
  Yellow—oilseeds/edible oils/improved seeds and techniques.
  Golden—horticulture/fruits/vegetables/flowers/hybrid seeds/post-harvest technology.
  Red—meat & tomatoes/meat output/breeding and veterinary services.
  Grey—fertilizers/output/expanded manufacturing plants.
  Pink—prawn and onions/production and export/modern fishing and cold storage.
  Brown—leather/cocoa/quality and production/modern tanning and quality control.
  Silver—eggs/poultry/breeding and feed quality.
  Black—petroleum products/production and processing/exploration and drilling.
- Keep each card legible; use multiple screens rather than shrinking text.

### S07 — Revolutions summary table
- Full four-column table (Revolution, Field/Product, Period, Father of Revolutions).
- Split into multiple sequential boards with repeated column headers; preserve every row exactly from source.
- Animate row-by-row with current row highlight; never crop rightmost columns.
- Include note about the source photo's partially cut-off/blurred right-edge columns.

### S08 — GDP contribution: structural transformation
- Show the complete 10-row table with years and all three series.
- Build an animated line/bar comparison for Agriculture & Allied, Industry, Services, with numeric labels and an adjacent exact-data table.
- Explain the long-term decline in agriculture share, the continued workforce importance of agriculture, and services growth/competitiveness.
- Emphasize values exactly as source; do not silently recalculate or replace.

### S09 — Secondary-sector employment growth
- Four timeline eras: 1960s–70s, 1980s–90s, 2000s–2010s, 2020s.
- Display each source explanation in full, including agrarian economy, liberalization, inconsistent growth, regulations/infrastructure/labour-law challenges and COVID-19 disruptions.
- Add a clear “possible contributing factors” visual for technology, workforce shift and regulation, tied to Q1.

### S10 — Sunrise sectors of India
- Define “Sunrise Sector” and explain potential for growth, investment and jobs.
- Ten cards, each with exact Focus and Potential: IT/ITES; Renewable Energy; Biotechnology & Pharmaceuticals; E-Commerce & Online Retail; EVs; Telecommunications & 5G; Food Processing & Agri-Business; Tourism & Hospitality; Space & Aerospace; FinTech.
- Show all focus/potential text, not just sector names. Use 2–3 cards per board.

### S11 — Organized vs Unorganized sectors
- Two-column comparison with all 15 aspect rows from source: Meaning, Regulation, Employment Terms, Size, Taxation, Record Keeping, Governed by, Government rules, Remuneration, Job security, Working hours, Salary of workers, Provident Fund contribution, Salary increment, Benefits/perquisites, Examples.
- Use two or three readable screens with repeated headers; preserve all cell text. Never force the full table into a tiny font.

### S12 — Knowledge check: six MCQs
- Six separate question boards, each displaying the full question and all options.
- Allow a short pause for learners before revealing the answer.
- Preserve original option wording and labels exactly.
- For Q1 and Q3, show a neutral “source answer needs editorial review” note until the conflicts are resolved; do not teach a disputed answer as certain.

### S13 — Hints, solutions and recap
- Show answer key and every full explanation, including all four chronological-order steps and all three sunrise-sector fill-ins.
- Use animated step cards and a final five-sector recap.
- Close with the message that all sectors are connected and contribute to India's development.

## Audio and timing
- English narration only, one consistent natural voice across the whole film.
- Prefer a free-first Edge TTS voice if available and reliable in CI; pin voice name/settings and cache the generated audio for deterministic assembly. Evaluate natural pacing/pronunciation before full render.
- Narration is the master timeline. Boards remain visible long enough for a child to read; dense tables may take longer and split into more screens.
- Use measured segment durations from generated audio; never estimate a fast fixed duration that cuts off narration.
- Music/sound design is subtle and secondary to speech; avoid paid audio libraries and do not let effects mask words.

## Technical implementation
- HyperFrames composition(s) use the pinned RMC CLI/runtime pattern already proven in repository workflows.
- GSAP drives text reveals, timeline transitions, number counters, bar growth, diagram tracing, parallax and camera easing.
- Three.js is used selectively for an India map/value-chain scene, factory/transport mini-worlds, and knowledge-network/sector transitions; provide a lightweight fallback if WebGL unavailable.
- Render boards at 1280×720; 30 fps final encode; use 24/30 fps only where the HyperFrames renderer requires it, then conform final output to 30 fps.
- FFmpeg: H.264, yuv420p, AAC 192 kbps, 48 kHz audio, faststart.
- Run content inventory audit, HyperFrames lint, visual safe-margin/overflow checks, audio duration/sync checks, FFprobe, full decode and representative-frame review.

## Release gate
No final video is called complete until the complete source coverage map is 100%, all 6 questions and solutions appear, the entire narration is present, the dense tables are readable, and all technical QC gates pass.
