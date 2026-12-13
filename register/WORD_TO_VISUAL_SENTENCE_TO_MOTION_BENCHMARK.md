# Word-to-Visual / Sentence-to-Motion (WVSM) Benchmark v1

**Date:** 2026-12-13  
**Status:** REGISTERED — creative methodology; implementation and pilot pending  
**Repository:** `sanskaroot/root-media-cloud`  
**Feature branch:** `feat/word-to-visual-sentence-to-motion-benchmark`  
**Authority:** User = Director; assistant = visual performer / scene-translation lead.

## 1. Core principle

**Every meaningful word or phrase must become a recognizable visual idea; every sentence must become an intentional moving event.**

Do not use a generic image merely because it matches the broad topic. Decode what the narration actually says, show that meaning, and animate the action implied by the sentence. Grammar-only filler need not receive a literal shot; meaningful nouns, verbs, places, objects, stakes, and emotional phrases do.

## 2. Director's reference example

| Narration phrase | Required visual meaning |
|---|---|
| “भारतीय सेना” | Recognizable Indian Army presence; cinematic 3D soldiers/formation when suitable |
| “हर मुश्किल वक्त” | Contextually justified danger or hardship: battlefield atmosphere, explosions, dust, smoke, threat |
| “देश की सीमाएँ” | Border terrain, fencing/barbed wire, border post and geographic depth |
| “रक्षा की” | Alert Indian soldier in a protective/security posture, visibly guarding the border |

The phrases combine into a coherent moving sequence. They are not four unrelated stock images.

## 3. The WVSM pipeline

### A. Semantic decomposition
For every narration block, identify:
- meaningful words and phrases;
- entities, people, objects, locations and time;
- operative verbs and actions;
- cause/effect and relationships;
- emotional tone and emphasis;
- facts that need visual or historical research.

### B. Word-to-Visual
Map each meaningful unit to a direct visual counterpart:
- person/entity → recognizable subject;
- place → grounded environment/geography;
- object → visible prop or landmark;
- action → performed action;
- abstract concept → a clear, restrained visual metaphor;
- number/measurement → scale comparison or graphic only where it improves understanding.

### C. Sentence-to-Motion
Find the operative verb and animate it:
- defend → take/hold a protective position;
- advance → subject or camera moves forward;
- reveal → camera uncovers the subject;
- protect → guard, shield or secure;
- expand → camera pulls back or elements unfold;
- connect → objects/locations visibly link.

Motion can come from the subject, camera, environment, light, particles, typography or a deliberate combination. A still frame with a token zoom is not automatically sufficient.

### D. Shot design
Each shot specifies:
1. subject and action;
2. environment and props;
3. 2D / 3D / hybrid treatment;
4. composition and depth layers;
5. subject motion;
6. camera framing and movement;
7. environmental motion;
8. lighting, palette and atmosphere;
9. transition and continuity;
10. optional sound cue;
11. asset reuse/creation;
12. factual confidence and open questions.

### E. Timing and edit
- Use actual recorded narration and waveform/word timing as the authority.
- A ten-second block is a planning container, not a one-shot rule.
- Split a sentence into multiple shots when its semantic beats require it.
- Preserve voice timing; do not stretch, truncate, replace or add narration without separate approval.

### F. Continuity
Keep character identity, uniform, equipment, location, architecture, screen direction, lighting logic, palette and time-of-day consistent across related shots. Reuse approved models/assets.

### G. Cinematic language
Choose camera moves with intent: establishing wide, tracking, dolly, orbit, aerial, crane, close-up, rack focus. Every move must help the viewer understand the line or feel its intended emotion.

### H. Typography and sound
- Text supports the visual; it never replaces the visual meaning.
- Animate typography only when legible and synchronized.
- Optional ambience/foley/impact cues must support narration without masking the user's voice.
- No unapproved voice or music replacement.

## 4. Quality gates

A sequence passes creative review only if:
- every meaningful phrase has a clear visual counterpart;
- sentence verbs and intent are visibly acted out;
- every shot has purposeful motion;
- visual comprehension does not depend on captions;
- historical/geographic details are grounded or explicitly flagged;
- no fabricated insignia, uniforms, architecture or equipment;
- continuity and screen direction are maintained;
- timing follows the recorded narration;
- spectacle does not override accuracy or proportionality;
- director corrections are implemented before rendering;
- technical QC and human visual review are both completed.

## 5. Director / performer operating contract

**Director (user):** supplies vision, references, corrections, priorities and final creative approval.

**Visual performer (assistant):** researches when needed, interprets each phrase, builds semantic maps, proposes shots and motion, protects continuity, flags uncertainty and executes only the approved direction.

Assistant must not silently replace the director's intent with generic creative choices. When guidance is pending, prepare the shot proposal and wait.

## 6. Current pilot: Shaurya Bhawan

- Use the existing narration master as timing authority.
- Treat the current 27 blocks as time containers, not as a fixed one-shot-per-block structure.
- First produce a complete word/phrase-to-visual and sentence-to-motion shot plan for director review.
- Do not render final scenes until the director has guided and approved the visual plan.
- Research factual details such as military uniforms, architecture, locations, dates and insignia before depicting them.

## 7. Production system boundaries

- Standard backbone remains HyperFrames + FFmpeg.
- Blender is optional and shot-specific where genuine 3D is needed.
- No new renderer/tool adoption without its own register and isolated test.
- No paid service, new credential, public publishing, destructive cleanup, or private ROOT Media Engine/BullRoot changes under this benchmark.
- Keep chat text-only; store production assets/results in GitHub or approved artifacts.

## 8. Evidence status

- **REGISTER:** `REGISTER.md` and this benchmark.
- **IMPLEMENTED:** methodology document only.
- **INTEGRATED:** pending; no renderer integration claimed.
- **REUSED:** existing HyperFrames + FFmpeg; optional Blender for approved 3D shots.
- **TEST EVIDENCE:** Shaurya Bhawan pilot pending.
- **SECURITY / EXECUTION:** no new credentials, paid services, external publishing, private repository access or destructive actions.
- **STATUS:** PARTIAL — registered; director-led pilot pending.
- **SHA:** see register commit / PR.


## GOLDEN PUNCHLINE — Cinematic Experience First

> **“हर महत्वपूर्ण शब्द का दृश्य अर्थ दिखाओ, हर वाक्य के भाव और क्रिया को गति दो, और अलग-अलग शॉट्स को इस तरह जोड़ो कि दर्शक को टुकड़ों का जोड़ नहीं, बल्कि एक जीवंत सिनेमैटिक फिल्म का अनुभव हो।”**

This is the governing creative principle for every production using WVSM. It is more important than mechanical word-by-word cutting.

### Practical meaning
- Never force one shot per word. Identify meaningful phrases and combine related ideas into a coherent sequence.
- Give every meaningful idea a visible counterpart and every sentence's operative action/emotion purposeful motion.
- Connect shots through narrative continuity, motivated camera language, rhythm, geography, character identity, lighting and transitions.
- Avoid slideshow-like visuals, disconnected clips and literal illustration without cinematic flow.
- The finished video must feel like one living film, not a set of separately generated shots.

### Golden creative acceptance test
**Does the complete sequence feel like a coherent cinematic film while faithfully expressing the narration's meaningful words, actions and emotions?**
If not, revise the visual storytelling before creative acceptance.
