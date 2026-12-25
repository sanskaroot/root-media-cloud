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


---

## V2 — Exhaustive board-by-board production blueprint (controlling revision)

### Runtime and completeness contract
This is a long-form educational film, not a runtime-limited explainer. Runtime is determined by the complete narration and the time a learner needs to read each board. Do not impose a target duration. No source content may be omitted, paraphrased into a shorter substitute, hidden in a tiny footnote, or moved only to the video description. The source file remains immutable and is the exact wording reference. Narration may add connective language, but it must speak every source fact, label, value, option, answer and explanation. Where reading a table aloud would become unnatural, narrate each row in plain English while the complete exact row remains visible.

**Coverage identifiers:** source lines are numbered from source.md as checked on 2026-12-25. Every non-empty source line containing instructional content must receive a stable SRC-L### ID. Each ID must map to at least one BRD-### visual board and one VO-### narration segment in the coverage manifest. Table header, each table row and each cell/value are individually tracked. The source's attribution and chronology caveats are not silently resolved. The editorial ledger governs visible review markers.

**Board design rules**
- Canvas: 1280×720, 16:9, 30 fps. Keep all essential content inside a 5% safe area.
- Typography: strong editorial hierarchy; body copy sized for comfortable 720p viewing. Never solve overflow by shrinking text below the approved readability floor. Split into another board instead.
- Board dwell: hold until the narration for that board finishes plus a short reading pause. No hard-coded scene durations before voice generation.
- Each board has a clear title, one central visual metaphor, and a clean content zone. Decorative motion must never compete with dense educational text.
- Tables: repeat column headings on every continuation board; show exact source spelling, periods, names, numeric precision and order. Use row-by-row focus, subtle column reveals and restrained highlight sweeps. No cell may be cropped or hidden by a transition.
- Transitions: use motivated visual continuity (match cuts, camera travel, map fly-through, object morph, parallax wipe, light sweep, depth shift, data-line draw). Avoid random flashy presets. Every transition must preserve learner orientation and not interrupt spoken content.
- Host: the same friendly Sanskar host appears in opening, chapter bridges and recap; expressive but not childish or distracting. Use character animation/pose changes as punctuation, not as a talking-head overlay on every dense board.
- Three.js: lightweight, selective 2.5D/3D set pieces only (India map, farm-to-factory fly-through, knowledge network, sunrise horizon). Keep all text and tables in crisp HTML/CSS/GSAP layers.
- Audio: one continuous English narration voice, consistent pace/pronunciation, natural pauses. Use one selected voice for the whole chapter. Music and sound design remain low under speech; do not mask words. Exact scene timing follows rendered narration audio.
- Output: one continuous MP4 only, 1280×720, 30fps, H.264/yuv420p, AAC 192 kbps. No public upload or release without separate approval.

### Board-by-board sequence and source coverage

| Board IDs | Source coverage | Visual / motion direction | Narration requirement |
|---|---|---|---|
| BRD-001 | SRC-L001, SRC-L005–L007 | Cinematic India reveal; title locks to a moving map; five glowing activity paths emerge. | Speak chapter title and the complete introduction, including all five sector names and their contribution to development, employment and growth. |
| BRD-002 | SRC-L009–L017 | Primary sector: dawn field, river, forest and mine in a connected four-quadrant landscape; labels appear in sequence. | Speak both Role bullets and both Importance bullets exactly in meaning, including every example. |
| BRD-003 | SRC-L019–L027 | Raw material travels through a factory and becomes finished goods; construction crane builds a road/bridge behind the content. | Speak both Role bullets and both Importance bullets, including roads, buildings, bridges, value addition, industrialization and modernization. |
| BRD-004 | SRC-L029–L037 | Service network connects bank, shop, school, hospital, transport and finance; camera follows one connected route. | Speak both Role bullets and both Importance bullets in full. |
| BRD-005 | SRC-L039–L047 | Research lab, data streams and consultancy nodes; animated knowledge network forms a globe. | Speak both Role bullets and both Importance bullets in full, including innovation, knowledge economy and global competitiveness. |
| BRD-006 | SRC-L049–L057 | Leadership roundtable transitions to hospital, school, cultural and science settings; split comparison remains readable. | Speak both Role bullets and both Importance bullets in full. Explicitly distinguish high-level decision-making from knowledge services. |
| BRD-007 | SRC-L059–L066 | Primary-sector landscape returns; four resource streams converge into a production meter; Green Revolution card. | Speak the full revolution introduction and Green Revolution focus, aim and methods. |
| BRD-008 | SRC-L068–L076 | Dairy cooperative match-cut from milk can to fish pond; White and Blue cards each receive a dedicated readable panel. | Speak every White and Blue Revolution focus, aim and methods without combining away their differences. |
| BRD-009 | SRC-L078–L086 | Oilseed field morphs into horticulture orchard; Yellow and Golden cards, with all methods and products shown. | Speak every Yellow and Golden Revolution focus, aim and methods, including vegetables, flowers, hybrid seeds and post-harvest technology. |
| BRD-010 | SRC-L088–L096 | Red, Grey cards: livestock/tomato imagery transitions to fertilizer plant; use clear labels to prevent product confusion. | Speak all focus, aim and methods for both revolutions. |
| BRD-011 | SRC-L098–L106 | Pink and Brown cards: aquaculture/cold storage transitions to leather/cocoa quality-control scene. | Speak all focus, aim and methods exactly as source. |
| BRD-012 | SRC-L108–L116 | Silver and Black cards: poultry/eggs transitions to petroleum exploration and processing; safety-conscious generic imagery. | Speak all focus, aim and methods exactly as source. |
| BRD-013–BRD-017 | SRC-L118–L139 | Five sequential table boards. Repeat all four headers. Split the 16 data rows into small readable groups (no more than four rows per board); animate one row at a time. Final board includes source note on partially cut-off/blurred right-edge columns. | Narrate every revolution name, field/product, period and father attribution row-by-row. Speak N/A as “not available in the supplied table”. Preserve exact spelling and periods; add a visible “source attribution / date conventions vary” marker where ledger requires. |
| BRD-018–BRD-020 | SRC-L141–L158 | GDP contribution table split across three boards with repeated headers; after exact rows, animate three sector trend lines and return to exact table. | Speak every year and all three supplied values in each row; then narrate all three structural-transformation bullets. Label values “as supplied in the source” until denominator/series is verified. |
| BRD-021–BRD-022 | SRC-L160–L167 | Employment timeline expands across four eras; each era gets a distinct visual and readable full-text card. | Speak the introductory context and every period explanation in full: 1960s–70s, 1980s–90s, 2000s–2010s and 2020s. |
| BRD-023 | SRC-L169–L171 | Sunrise horizon; sunrise-sector definition appears in full while ten industry silhouettes emerge. | Speak the complete definition and the growth, investment and job-creation context. |
| BRD-024–BRD-033 | SRC-L173–L211 | One sector per board: IT/ITES; Renewable Energy; Biotechnology & Pharmaceuticals; E-Commerce & Online Retail; EVs; Telecom & 5G; Food Processing & Agri-Business; Tourism & Hospitality; Space & Aerospace; FinTech. Each board uses Focus and Potential as two fully readable text blocks with its own animated visual. | Speak each sector heading, every Focus sentence and every Potential sentence. Do not reduce to ten names or a fast montage. |
| BRD-034–BRD-038 | SRC-L213–L232 | Organized vs Unorganized comparison table split into five boards, maximum four aspect rows per board. Repeat three headers; preserve long cell text at readable size. | Speak every aspect name and both corresponding cells in all 16 rows, including all examples and statutory references. |
| BRD-039–BRD-041 | SRC-L234–L240 | MCQ 1: question stem on one board, options across next board(s), then answer/review board. Four options must be individually readable. | Speak the complete Mira scenario and all four options. Retain source answer key (a), but show an editorial review marker because the supplied explanation describes all three factors and logically aligns with (d). Do not silently replace the key. |
| BRD-042–BRD-043 | SRC-L242–L247 | MCQ 2: fill-in-the-blanks visual; options appear one at a time with the three blanks clearly identified. | Speak full stem and all four options. |
| BRD-044–BRD-045 | SRC-L248–L253 | MCQ 3: revolution/product matching board; all options shown without implying uniqueness. | Speak full stem and all four options. Display ambiguity note: multiple listed revolution/product pairs are valid associations; preserve the supplied key and flag the item for editorial correction. |
| BRD-046–BRD-047 | SRC-L254–L262 | MCQ 4: four numbered chronology tiles rearrange into the selected sequence; all four answer choices stay visible. | Speak complete prompt, all four roman-numeral items and all four answer choices. |
| BRD-048–BRD-049 | SRC-L264–L272 | MCQ 5: three blank cards; each option maps a/b/c to a full phrase. Use clean reveal, not puzzle clutter. | Speak complete three statements and every option exactly. |
| BRD-050–BRD-051 | SRC-L273–L277 | MCQ 6: sunrise-sector export/employment prompt; four sector cards. | Speak complete question and all four options exactly. |
| BRD-052 | SRC-L279–L281 | Answer key appears as six clear entries; animate check marks only after each entry is read. | Speak the complete supplied answer key exactly as printed. |
| BRD-053–BRD-054 | SRC-L283 | MCQ 1 solution: show each of the three reasons as a separate illuminated evidence panel. | Speak the full source explanation, including technology, workforce shift and labour laws. Keep conflict with printed answer key visible as an editorial review note. |
| BRD-055–BRD-056 | SRC-L285 | MCQ 2 solution: wheat/rice yield journey, seed/irrigation/inputs and food-security transformation. | Speak every sentence in the full explanation, including high-yielding varieties, double cropping, modern technology, fertilizers, pesticides and White Revolution comparison. |
| BRD-057–BRD-058 | SRC-L287 | MCQ 3 solution: milk cooperative network map and Operation Flood timeline. | Speak the complete source explanation, including 1970, Verghese Kurien, rural income and fair consumer prices. |
| BRD-059–BRD-060 | SRC-L289–L293 | MCQ 4 solution: four-step animated chronology, one step per visual beat; preserve date wording. | Speak the answer and all four complete steps. |
| BRD-061–BRD-062 | SRC-L295–L298 | MCQ 5 solution: three blank statements fill in; rapid-growth graph and IT example. | Speak every sentence in all three explanations, including promising future, rapid growth, revenue, jobs and other examples. |
| BRD-063–BRD-064 | SRC-L300 | MCQ 6 solution: IT/ITES export and employment network; young and educated workforce visual. | Speak the complete final explanation, including export earnings, employment and GDP contribution wording. |
| BRD-065 | All covered source IDs; no new facts | Host returns to the five-sector India map; five streams reconnect; recap labels appear in a deliberate sequence. | Recap only after every original source line has already been narrated. No new factual claim. End with a warm learner-facing sign-off. |

### Table production breakdown

**Revolutions table — 16 rows, four columns**
- Keep exact row order from source.md lines 122–137.
- Target 3–4 data rows per board, repeated header on every board.
- Minimum five boards including source-note board. Do not combine two revolution rows into one spoken summary.
- All periods and attributions must be spoken. If an attribution is contested or source-specific, retain it as “the supplied table lists…” and show a fact-check note, not as a universally settled title.

**GDP contribution table — 10 rows, four columns**
- Target 3–4 data rows per board, repeated header.
- Speak year + Agriculture & Allied + Industry + Services for every row.
- Preserve numeric precision exactly: e.g. 42 vs 42.0 must remain as supplied.
- Never title this “official GDP share” until the source series and denominator are identified. Use “Sector contribution figures (as supplied)” meanwhile.

**Organized/Unorganized table — 16 rows, three columns**
- Target 3–4 aspect rows per board, repeated header.
- Long cells such as Meaning, Governed by, Job security, Salary and Benefits may each receive a dedicated board if needed.
- Speak both sides of each row. No “etc.” substitution for the listed Acts, examples or benefits.

### MCQ and answer integrity
- Every question stem, option label, option text, answer-key item and full explanation is an independent coverage unit.
- Preserve the source answer key in its own board. Any conflict is an additional visible editorial note, never a silent correction.
- Q1: printed key says (a), while its explanation names all three factors; explicitly flag the mismatch.
- Q3: several option pairings are valid; preserve the source question and key but label the question ambiguous pending editorial correction.
- No answer reveal may cover the question/options before learners have had a readable pause.

### Render choreography and transitions
- Opening: slow aerial push across India map; map nodes illuminate and become the five sectors.
- Sector transitions: match-cut the physical output (crop → raw material → manufactured product → service network → data/decision network).
- Revolution transitions: product-morph transitions; colour-coded but restrained identity for each revolution.
- Tables: camera remains stable; rows reveal vertically; only the active row receives a glow. No camera roll or zoom while learners read.
- GDP: year labels travel on a timeline; data lines draw after the corresponding table rows have been spoken.
- Employment: timeline grows horizontally; each era receives its own pause.
- Sunrise: sunrise light sweep reveals each sector as a dedicated board, not a ten-card speed montage.
- MCQs: clean exam-board composition; options enter one by one, then freeze for reading time.
- Solutions: each explanation step animates in the same order as the narration.
- Final: all sector streams reconnect; host sign-off; clean fade to black.

### Timing policy
No estimated duration is a delivery commitment. After the final narration script is locked and TTS is generated, measure each VO segment's actual duration. Set each board's in/out points from its mapped VO segment, add a short reading buffer to dense boards, and cross-check that every spoken word has matching visible content. If the final runtime is 25 minutes, 40 minutes or longer, keep the full content; do not cut it to meet an arbitrary duration.

### Acceptance gate — storyboard cannot be called complete until
1. Source inventory includes every instructional source line and every table cell/MCQ element.
2. Every inventory ID maps to a board and a narration segment.
3. All three tables are split for legibility and their row/cell counts match source.
4. All six MCQs include stem, every option, answer-key item and complete explanation.
5. Q1/Q3 editorial conflicts remain visibly flagged without source mutation.
6. Every board specifies visual treatment and transition; dense boards specify a stable reading hold.
7. Storyboard coverage checker reports 100% mapped; no unmapped source IDs.
