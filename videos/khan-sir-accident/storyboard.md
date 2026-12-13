# Khan Sir Accident — Reference-Matched 2.5D Motion Storyboard

**Status:** REFERENCE-INSPECTED / MOTION PREVIS v2  
**Source reference:** 63.033 s, 720x1280, 60 fps (H.264/AAC).  
**Production target:** 1080x1920, 30 fps, portrait.  
**Important timing note:** Reference was inspected through 32 samples at 2-second intervals and 8 FFmpeg scene-cut candidates. The ranges below are editorial shot windows inferred from those samples, not frame-accurate cut points. Final timings must be conformed to the supplied narration audio. The registered script remains unchanged.

## 1. Reference visual grammar — what is actually visible

1. Opening title composition: dark 3D highway, white SUV in three-quarter front view, circular presenter portrait at upper-right, red title strip near lower-left.
2. Presenter cutout on a black/dark studio background, lower-third subtitles; expressive hand gestures and microphone framing.
3. CGI road vehicles: white SUV and dark SUV, low front three-quarter tracking views.
4. India/Bihar locator map: orange textured map, state boundaries, selected Bihar/Patna highlight and route emphasis.
5. Wedding/date bridge: red wedding welcome signage, white SUV and interior/occupant shot.
6. Night toll plaza: high-angle aerial view, red arrow marker and location label.
7. Dense-fog highway: elevated rear/overhead shots, road lamps fading into fog, white SUV and a vehicle ahead.
8. Sand truck: orange loaded truck stopped on the left side of the highway, highlighted with red arrow.
9. Collision reconstruction: rear/three-quarter approach of white SUV toward truck; front-end damage shown.
10. Injury detail: close-up of occupant in vehicle with a red arrow pointing near the right-eye area; no need to reproduce graphic injury.
11. Rescue/hospital: black SUV/people, then stylized hospital room, monitor equipment and patient on bed.
12. Ending returns to presenter cutout for the “out of danger” and emergency number/social media point.

**Editorial pattern:** presenter explanation → CGI illustration → presenter bridge → map/route → CGI vehicle journey → presenter question → fog/truck/impact CGI → hospital CGI → presenter conclusion. The source is a mixed presenter + 3D explainer, not an uninterrupted 3D sequence.

## 2. Shot-by-shot motion plan

| Shot | Approx. window | Reference observation | New 2.5D reconstruction and camera | Motion / graphic / transition |
|---|---:|---|---|---|
| 01 Hook hero | 00:00–00:02 | White SUV on dark road, circular presenter portrait, red title strip | Build a layered midnight highway: road plane, fog cards, guardrail, white SUV hero model; presenter identity only if a licensed/approved portrait is supplied | Three.js 35mm-equivalent low front 3/4 push-in; headlights bloom; GSAP title snaps in on stagger; road streak parallax; bass hit; transition via headlight flare |
| 02 Impact sound | 00:02–00:04 | CGI SUV / road visual continues | Camera tracks beside SUV; distant sleeping-home silhouette appears far behind as a depth layer | Sound-wave rings travel across road plane; tiny window lights wake sequentially; title words pulse once; match-cut using expanding wave |
| 03 Presenter question | 00:04–00:08 | Presenter isolated on dark studio background with subtitles | Original presenter-style silhouette/cutout composition; if no approved presenter portrait/video, use abstract narrator typography and microphone silhouette, not an invented Khan Sir likeness | Camera stays mostly locked; subtle 2.5D push and hand-drawn waveform; GSAP word emphasis; subtitles lower safe-zone; light sweep transition |
| 04 Strong car / question | 00:08–00:12 | Presenter and CGI dark/white SUV alternation | White SUV rotates into a clean front three-quarter hero view against a black studio void, then road environment wraps around it | Three.js slow orbit + chassis outline; front silhouette compresses only as a symbolic graphic, not a fake forensic reconstruction; cut on metallic hit |
| 05 Bihar locator | 00:12–00:16 | Orange India map with Bihar/Patna highlight | Raised 2.5D India map; camera dives to Bihar, then Patna and Ara pins; route line draws between them | Three.js extruded map plane + SVG boundaries/labels; GSAP line draw and pin pop; amber route pulse; map zoom becomes road wipe |
| 06 Ara wedding | 00:16–00:19 | Dark Ara establishing visual / wedding sign | Night wedding venue exterior as layered silhouette, warm bulbs, tasteful red welcome banner; no invented actual venue details | Slow crane down; foreground light strings parallax; banner mask reveal; warm dissolve into vehicle roof |
| 07 Departure / vehicle interior | 00:19–00:23 | White SUV, wedding title, people inside vehicle | White SUV pulls away from wedding light; cut to original 2.5D interior with generic passenger silhouettes, no unverified identity claims | Three.js vehicle tracking; camera transitions exterior → interior via window reflection; road lights sweep across glass; directional whip-pan |
| 08 Night highway journey | 00:23–00:27 | White SUV moving along highway in three-quarter view | Road plane with lane markers, guardrail, distant lamps; white SUV in foreground and subtle route ribbon toward Patna | High-angle 3/4 tracking camera, vehicle remains grounded; lane markings create speed parallax; route ribbon pulses once; dissolve through road lamp |
| 09 02:00 / toll approach | 00:27–00:31 | Aerial toll plaza, red arrow points to location | Establish toll plaza from high angle with multiple lanes, booths and overhead sign geometry; avoid inventing exact layout; label location only after spelling verified | Camera descends and banks; 02:00 digital clock assembles from segmented digits; red locator arrow draws; toll barrier sweeps as transition |
| 10 Presenter explains visibility | 00:31–00:35 | Presenter cutout with subtitle asking how much could be seen | Dark presenter/narrator bridge, fog begins creeping into frame behind subject | Very slow push-in; fog layer crosses behind, not over readable subtitles; question words reveal one by one; fog fully fills frame as transition |
| 11 Fog visibility test | 00:35–00:39 | Rear high-angle white SUV on foggy highway; road lights recede | 2.5D highway with volumetric-style layered fog cards; lead vehicle fades in/out at distance; lane edges become barely visible | Elevated rear tracking shot; camera dolly follows white SUV; depth fog controlled by layer opacity and scale; headlights diffuse; sound narrows/muffles |
| 12 Truck reveal | 00:39–00:43 | Orange sand truck on left shoulder with red arrow | Reveal stationary loaded truck at left edge of highway; white SUV remains far back in depth; truck is clearly separated from moving lane | Camera pans left from SUV to truck; arrow grows from anchor point; sand load has subtle parallax; freeze truck movement while road continues; warning tick |
| 13 Visibility / approach | 00:43–00:47 | White SUV approaches truck through fog; top-down and rear angle changes | Alternate over-shoulder road view and high overhead geometry; truck remains stationary; SUV path is illustrative, not exact accident telemetry | Camera cuts on narration beats; Three.js bezier vehicle path with eased acceleration; fog occlusion hides distance; lane path draws as thin amber line |
| 14 Impact reconstruction | 00:47–00:51 | Rear collision view, white SUV front visibly damaged | Side/rear three-quarter shot of SUV contacting truck rear; non-graphic impact, no debris spray toward viewer; front deformation is stylized and brief | Camera whip-pan then controlled 2-frame white flash; GSAP camera shake (short, damped); vehicle stops; impact ring and metal thud; transition via smoke/fog |
| 15 Occupant / injury location | 00:51–00:54 | Close interior view, red arrow marks near right eye | Interior window close-up with generic passenger silhouette; neutral face outline overlay locates right-eye area; no wound texture or blood | Slow dolly toward window, rack-focus simulation; marker circle draws once; subtitle stays fixed; soft low-pass audio; glass reflection wipe |
| 16 Rescue / black SUV | 00:54–00:57 | Dark SUV and rescuers / transition to hospital | Black SUV pulls up behind; two generic helper silhouettes approach; avoid depicting identifiable real people | Low side tracking shot; door light flickers; silhouettes enter foreground; camera follows route line into hospital exterior |
| 17 Hospital | 00:57–01:00 | Patient on hospital bed, monitors and equipment | Stylized clean hospital room, bed, monitor screens, cool-blue practical lights; patient figure is generic, not a likeness | Camera crane from monitor to bed; monitor wave animates deterministically; bed light glows; no readable fabricated vitals; soft dissolve |
| 18 Out of danger | 01:00–01:02 | Presenter returns with reassuring conclusion | Return to dark presenter composition / clean typography; calm amber-white status ring | Gentle push-in; “खतरे से बाहर” resolves with soft glow, no green medical badge unless sourced; music resolves |
| 19 112 vs social media | 01:02–01:03 | Presenter close and red-arrow injury callback / closing line | Split 2.5D composition: emergency number 112 as a typographic object on left, generic social-notification stack on right; presenter/narrator at center depth | GSAP number count/scale and notification cascade; “रिपोर्टेडली” stays visible as attribution; final camera pulls back to dark end card |

## 3. Camera and 2.5D direction

- Use portrait camera framing throughout; keep action and typography within the central 82% safe area.
- Three.js scene layers: foreground particles/guardrail or window frame; midground vehicle/subject; background road/map/buildings/fog. Use shallow camera moves, not random orbiting.
- Vehicle scenes should alternate low front 3/4, high rear tracking, overhead road diagram, and side tracking to echo the reference's varied CGI angles.
- Presenter sections should intentionally contrast with the CGI road scenes: dark studio background, centered cutout, lower subtitles and subtle parallax only.
- Map and toll scenes should be spatial environments, not flat full-screen title slides.
- Use camera motion to connect shots: map zoom becomes highway; headlight flare becomes fog; window reflection becomes interior; fog becomes hospital light.
- Every shot gets a moving background, main subject action and typography/subtitle layer. Avoid static holds longer than needed for reading.
- New visual information every 2–4 seconds; keep important text stable while read.

## 4. Tool allocation

| Tool | Actual job |
|---|---|
| HyperFrames | Master composition, scene timing, track layout, subtitles, deterministic seek/render |
| GSAP | All entrance choreography, typography, route drawing, camera-wrapper motion, transitions and impact beats; paused timeline registered in window.__timelines |
| Three.js | Reusable road environment, vehicle models/silhouettes, map depth, toll geometry, interior/hospital set, camera moves and parallax |
| SVG / HTML | Hindi typography, map labels, arrows, diagrams, subtitles, UI overlays; preserve Devanagari shaping |
| FFmpeg | Source analysis, frame extraction, audio cleanup, loudness/ducking, final H.264 encode and QC |
| Blender | Optional only for a hero vehicle/complex deformation if Three.js primitives cannot meet quality; headless script saved in assets/blender/ |

No PowerPoint, slide deck, or static slide renderer is part of this pipeline.

## 5. Performance strategy — rich frames, efficient render

- Target 30 fps final; use 60 fps only if a tested shot materially benefits. Source being 60 fps does not require doubling our render cost.
- Reuse one optimized vehicle asset and one road scene rig across multiple camera setups.
- Prefer CSS/GSAP transform and opacity animation; avoid expensive per-frame geometry rebuilds.
- Three.js uses deterministic scene state derived from HyperFrames seek time; no autonomous render loop or Date.now/Math.random.
- Bake/static-cache non-moving geometry; keep fog as a few layered planes with controlled opacity.
- Use one render worker initially; benchmark before changing. Draft render at reduced quality/resolution, then final.
- More motion comes from purposeful camera/subject/foreground movement, not simply increasing FPS or generating unnecessary still frames.

## 6. Text, audio and factual integrity

- Script wording is locked. Do not paraphrase or silently correct it.
- 3–7 large Hindi key words per beat; complete speech remains in subtitles.
- Animate whole Hindi words/phrases only; never split matras or glyph clusters.
- Word-level synchronization requires user's narration audio. Until then, all times remain approximate.
- Claims about the truck, injury, hospital and police notification remain attributed to reports / source wording. Do not turn illustrative scenes into evidence.
- Location spellings “कुलड़िया” and “बेहता” remain verification flags; don't burn uncertain labels into final until checked.
- No unlicensed reference footage, presenter image, original soundtrack, or copied 3D models. Recreate the visual grammar with original assets.

## 7. Required build/QC gate

- [ ] Read complete agent.md and HyperFrames / GSAP / CLI skills (done for current planning pass).
- [ ] Run npx hyperframes doctor; confirm Node 22+, FFmpeg, Chrome, memory, Blender.
- [ ] Create actual HyperFrames HTML project; no slide-deck intermediary.
- [ ] Build reusable Three.js road/vehicle/map/hospital scene components.
- [ ] Register paused GSAP timelines in window.__timelines and align HyperFrames timing attributes.
- [ ] Run lint, validate, inspect, animation map; fix all material findings.
- [ ] Render low-quality draft, inspect opening/middle/ending and scene snapshots.
- [ ] Re-time against user's narration audio when supplied; FFmpeg loudness and mix QC.
- [ ] Render final and inspect final MP4 with ffprobe and visual snapshots.


## 8. USER-APPROVED TEXT POLICY — OVERRIDES OLDER SUBTITLE NOTES
- NO subtitles, captions, transcript overlays, SRT, Whisper, or word-by-word speech highlighting.
- The narration remains audio only. Script is the source for scene-specific editorial text.
- Each shot displays only a concise headline / key phrase / name / place / date / number. These are visual labels, not a transcription of the spoken line.
- Proposed shot text (final spelling and factual attribution must follow the script verification flags):
  1. **खान सर का एक्सीडेंट** / **आधी रात**
  2. **टक्कर की आवाज़** / **लोग जाग उठे**
  3. **हाईवे पर क्या हुआ?**
  4. **FORTUNER** / **भारी नुकसान**
  5. **बिहार → पटना → आरा**
  6. **9 दिसंबर** / **आरा**
  7. **सफेद FORTUNER** / **पटना रवाना**
  8. **रात 2:00 बजे**
  9. **टोल प्लाज़ा के पास** (do not print “कुलड़िया” until spelling is verified)
  10. **दृश्यता?**
  11. **घना कोहरा** / **कम दृश्यता**
  12. **हाईवे का बायाँ किनारा** / **रेत से भरा ट्रक** (attribute as reports/local accounts)
  13. **कोहरे में आती SUV**
  14. **टक्कर** / **फ्रंट डैमेज** / small “दृश्यात्मक पुनर्निर्माण”
  15. **दाईं आँख के पास चोट** (non-graphic, attributed to the script/source)
  16. **ब्लैक SCORPIO** / **मदद**
  17. **अस्पताल**
  18. **खतरे से बाहर**
  19. **112?** / **सोशल मीडिया?** / small attribution “रिपोर्टेड दावा”
- Keep each label on screen long enough to read; never reveal words in spoken-word order.
- The above is concise editorial copy only. It does not certify exact audio timing; shot boundaries remain provisional until the narration duration is recorded.
