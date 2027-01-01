# Howrah Bridge + Gutka — Blender Production Plan

**Status:** PLAN LOCKED; Blender environment preflight PASS; four-shot proof render stages reported PASS with overall workflow-summary fix pending.  
**Locked settings:** Render strategy **BALANCED**; visual style **HYBRID**.  
**Target:** 9:16 vertical, 1080×1920, 30 fps; Blender 5.2.5 Cycles CPU for headless rendering; PNG masters; Pango/HarfBuzz-rendered Hindi overlays; FFmpeg downstream assembly/encoding only.

## 1. Verified source and reuse lock

Canonical Release: `howrah-bridge-3d-voice-v1`. Successful voice-only workflow run `52968232604`; downloaded and inspected Actions artifact `18331367399` (`howrah-bridge-voice-stage-evidence`). The artifact contains the manifest, 11 WAV segments, mastered MP3 and voice QC.

- Maya2 Native v4.0; voice ID `suraj_maya2`; Hindi.
- Manifest: 5,912 bytes; SHA-256 `1d0264b4bf4a608fc2113c34248a29a45a1039b381c6ddb76b88bf461399d019`.
- Master MP3: 2,579,372 bytes; SHA-256 `be1f692e4508a3d6d30951f864368d5b72bbdbf1918f5f575be77d5dd2b3eb93`.
- 11 segments; manifest-declared total 107.416 s; individual WAV durations sum to 107.520 s; mastered MP3 ffprobe duration 107.448 s; 48 kHz mono; full decode PASS. See timing reconciliation below.
- `voice-script.txt` Release asset: 2,935 bytes; SHA-256 `29e38a79cd639a8ef4eee8d1ee27389144e07a59f40d846f31b304066f910350`. The exact 11 narration strings are also present in the verified manifest.

**Strict reuse:** use the existing mastered MP3 and scene WAVs. No new TTS, no voice regeneration, no narration remix/retiming, and no TTS call on visual render retries.

## 2. Factual / editorial guardrails

- Damage described in this narration is to the **protective steel hoods/covers at hanger lower joints**, not the bridge's primary load-bearing steel.
- The approximately **6 mm to 3 mm** comparison applies only to protective covers. Never apply it to main bridge steel.
- Do not imply the bridge was about to collapse, structurally failed, or was on the verge of collapse. Scene 7 explicitly corrects that misinformation.
- Present the 2011 attribution as media-report context, not as a new independent inspection.
- Medical visuals are educational, non-graphic and respectful; no gore or sensationalised cancer imagery.
- Use illustrative CGI, not an identifiable person spitting.
- Preserve the spoken quitline exactly: **1800-112-356**.

## 3. Balanced / Hybrid visual specification

- Realistic but efficient 3D bridge/environment; technical engineering cutaways; restrained medical 3D infographic; clean Hindi-first kinetic typography and data overlays.
- Cycles CPU on headless GitHub Actions, moderate geometry, reusable materials, baked/static lighting where practical, tracked camera animation. No heavy fluid, destruction or particle simulation.
- Steel/river documentary palette; clean clinical neutrals for medical scenes; warning accents only where needed.
- Slow purposeful dolly/orbit/push-ins; phone-readable close-ups; no random fast camera movement.
- Large Hindi-first labels, short overlays, no paragraph-sized text boxes.
- Every shot has purposeful camera/object/graphic motion or receives motion in final assembly; no static slideshow.
- **Animated WebP** is preferred for compact colour motion loops where pipeline compatibility passes. **Static WebP** for compact stills. **GIF** only for short, simple illustrative loops/previews where 256-colour reduction remains acceptable. Keep PNG masters only when transparency, compositing or revision requires them. Do not create three duplicate formats for every shot. The finished film is MP4, not GIF.
- One low-resolution proof first; then render approved assets only. Reuse geometry, materials, lighting and scene collections.

## 4. Exact 11-scene narration map and 29-shot plan

Scene narration text and per-scene start/end values below are taken from the verified manifest. Intra-scene cut points are proposed editorial divisions, **not word-level transcript timestamps**. Timing reconciliation: the manifest declares 107.416 s overall, its cumulative scene boundaries end at 107.520 s, the 11 WAV files sum to 107.520 s, while ffprobe reports the approved mastered MP3 at 107.448 s. Use the mastered MP3 as the final audio source; trim the last visual shot to the MP3's actual 107.448 s end (72 ms earlier than the final WAV boundary). Do not regenerate or stretch the voice. Keep this discrepancy in QC.

### Scene 01 — 00:00.000–00:09.920 (9.92 s)
Narration: “कोलकाता का हावड़ा ब्रिज 1943 से हुगली नदी के ऊपर खड़ा है, लेकिन इसे नुकसान पहुंचाने वाली एक बड़ी वजह हमारी छोटी-सी लापरवाही बनी।”
- **S01-A 00:00.000–00:03.200:** Wide aerial-style CGI of Howrah Bridge over the Hooghly, Kolkata riverfront, warm daylight; slow forward glide; title “हावड़ा ब्रिज • 1943”.
- **S01-B 00:03.200–00:06.800:** Camera advances from bridge silhouette to steel truss and lower hanger zone; landmark-to-engineering reveal.
- **S01-C 00:06.800–00:09.920:** Macro of a protective hood with a small paan/gutka stain; show localised cover issue, not whole-bridge damage.

### Scene 02 — 00:09.920–00:17.440 (7.52 s)
Narration: “इस विशाल cantilever bridge के डेक को 78 steel hangers संभालते हैं—दोनों तरफ 39-39।”
- **S02-A 00:09.920–00:13.700:** Side-perspective technical view of cantilever bridge and deck; camera tracks along deck.
- **S02-B 00:13.700–00:17.440:** Simplified 3D hanger layout, two sides; count animates “39 + 39 = 78”.

### Scene 03 — 00:17.440–00:24.160 (6.72 s)
Narration: “इन hangers के निचले जोड़ पर protective steel hoods लगाए गए थे, ताकि पानी critical joints तक न पहुंचे।”
- **S03-A 00:17.440–00:20.800:** Camera tracks down one hanger to its lower connection; reveal the joint in technical close-up.
- **S03-B 00:20.800–00:24.160:** Protective steel hood fitted over joint; water-path animation shows runoff away from critical joint.

### Scene 04 — 00:24.160–00:35.520 (11.36 s)
Narration: “2011 की मीडिया रिपोर्टों में Kolkata Port Trust के अधिकारियों ने बताया कि पान और गुटखे से सना थूक इन protective covers को corrode कर रहा था।”
- **S04-A 00:24.160–00:27.700:** Documentary-style “मीडिया रिपोर्ट • 2011” date card beside bridge detail; not presented as a fresh inspection.
- **S04-B 00:27.700–00:31.600:** Non-graphic illustrative CGI of paan/gutka residue contacting the *outer protective hood*; no identifiable person.
- **S04-C 00:31.600–00:35.520:** Macro corrosion/discolouration confined to the cover; hanger and primary structure remain visibly distinct and intact.

### Scene 05 — 00:35.520–00:44.320 (8.80 s)
Narration: “उन्हीं रिपोर्टों के मुताबिक, 2007 में बदले गए 6 millimetre steel covers कुछ वर्षों में लगभग 3 millimetre तक घिस गए थे।”
- **S05-A 00:35.520–00:38.500:** Replacement-era technical reconstruction; fresh protective cover fitted; date “2007”.
- **S05-B 00:38.500–00:41.400:** Cross-section/caliper graphic “लगभग 6 mm”; explicit label “protective cover”.
- **S05-C 00:41.400–00:44.320:** Worn cover resolves to “लगभग 3 mm”; side-by-side 6 mm / 3 mm comparison; never depict main bridge steel thinning.

### Scene 06 — 00:44.320–00:54.320 (10.00 s)
Narration: “बाद में hanger bases पर washable fibreglass covers लगाने की व्यवस्था की गई—यानी समस्या का जवाब बेहतर protection और maintenance से दिया गया।”
- **S06-A 00:44.320–00:47.500:** Old hood removed from hanger base in a clean maintenance sequence.
- **S06-B 00:47.500–00:51.000:** Washable fibreglass cover fitted; distinguish protective material from structural steel.
- **S06-C 00:51.000–00:54.320:** Controlled wash/inspection loop; water runs off cover; finish on protected joint.

### Scene 07 — 00:54.320–01:02.960 (8.64 s)
Narration: “एक जरूरी बात समझिए: नुकसान protective hoods को हुआ था; इसे पूरे पुल के तुरंत ढहने का सबूत बताना गलत होगा।”
- **S07-A 00:54.320–00:58.200:** Isolated hood close-up; label “नुकसान: protective hood”.
- **S07-B 00:58.200–01:02.960:** Pull back to full bridge; highlight only local hood; text “पूरे पुल के ढहने का सबूत नहीं”. No collapse/disaster imagery.

### Scene 08 — 01:02.960–01:12.160 (9.20 s)
Narration: “लेकिन गुटखा सिर्फ सार्वजनिक जगहों को दागता नहीं—तंबाकू और सुपारी, दोनों इंसानी सेहत के लिए गंभीर और कैंसरकारी खतरे हैं।”
- **S08-A 01:02.960–01:07.000:** Public-space surface with old stains; clean-vs-stained contrast; no person spitting.
- **S08-B 01:07.000–01:12.160:** Tobacco and areca nut product-context split visual, transitioning to restrained risk graphic; “तंबाकू + सुपारी = गंभीर स्वास्थ्य जोखिम”.

### Scene 09 — 01:12.160–01:21.360 (9.20 s)
Narration: “सुपारी चबाने से oral submucous fibrosis हो सकता है, जिसमें मुंह के अंदर के ऊतक सख्त होते हैं और मुंह खोलना मुश्किल पड़ सकता है।”
- **S09-A 01:12.160–01:15.200:** Clean medical 3D oral-mucosa cutaway; label “oral submucous fibrosis”.
- **S09-B 01:15.200–01:18.300:** Tissue-layer educational graphic showing stiffness/fibrosis; no gore.
- **S09-C 01:18.300–01:21.360:** Respectful side-profile silhouette demonstrating restricted mouth opening; label “मुंह खोलने में कठिनाई”.

### Scene 10 — 01:21.360–01:38.160 (16.80 s)
Narration: “अगर गुटखा छोड़ना कठिन लग रहा है, भारत की National Tobacco Quitline 1800-112-356 पर संपर्क करें और डॉक्टर से counselling तथा सही cessation treatment के बारे में पूछें।”
- **S10-A 01:21.360–01:26.200:** Empathetic non-identifiable CGI silhouette pauses with gutka packet and chooses to seek help; no shame framing.
- **S10-B 01:26.200–01:31.200:** Phone/contact graphic; **1800-112-356** large and held long enough to read; digits must be exact.
- **S10-C 01:31.200–01:38.160:** Supportive clinician counselling; visual cues for counselling and cessation treatment; no guaranteed-success promise.

### Scene 11 — 01:38.160–01:47.520 (9.36 s)
Narration: “हावड़ा ब्रिज हमारी साझा विरासत है, और हमारा शरीर भी—गुटखा छोड़िए, सार्वजनिक जगह पर मत थूकिए, और इस संदेश को आगे पहुंचाइए।”
- **S11-A 01:38.160–01:41.400:** Hero return to Howrah Bridge in warm daylight; slow rise/pullback, shared-heritage feeling.
- **S11-B 01:41.400–01:44.300:** Clean public-space shot with responsible disposal/cleanliness cue; no spitting.
- **S11-C 01:44.300–01:47.448:** Final kinetic typography: “गुटखा छोड़िए • सार्वजनिक जगह पर मत थूकिए • संदेश आगे पहुंचाइए”; bridge remains subtle background anchor.

## 5. Blender build / execution prep

Create reusable collections: `BRIDGE_ENV`, `HANGER_SYSTEM`, `PROTECTIVE_HOODS`, `FIBREGLASS_COVERS`, `MEDICAL_INFOGRAPHIC`, `TYPOGRAPHY_OVERLAYS`. Build one Howrah-Bridge-inspired environment kit, deck/truss modules, hanger assembly, lower joint, corroded hood and fibreglass hood. It is a cinematic reconstruction, not a survey-grade digital twin. Build cameras for shot IDs S01-A through S11-C and reuse shared geometry/materials.

**Preflight before any full render:**
1. Verify Blender is installed on the selected cloud runner/host; record `blender --version`. Do not default to the user's older local laptop for rendering.
2. Verify FFmpeg and WebP/GIF encoders; check disk space and job time budget.
3. Fetch exact Release assets by tag and name; verify MP3 and 11 WAV SHA-256 values against manifest.
4. Run a short low-resolution proof for one bridge shot, one engineering cutaway, one medical shot and one typography shot; decode and inspect dimensions/alpha/colour.
5. Only after proof passes, render approved shot assets and assemble the 107.448-second MP4 using existing narration.
6. QC: file integrity, dimensions, frame rate, WebP/GIF decode, Hindi text legibility, technical labels, 6mm/3mm labels, quitline digits, continuity, scene relevance and narration sync.

**Stop conditions:** missing Blender/FFmpeg/encoder; hash mismatch; wrong voice; unsupported format; factual scene mismatch; insufficient resources. No paid fallback, new credentials, arbitrary substitute footage, TTS regeneration, source overwrite or silent downgrade.

## 6. Status and execution boundary

- **IMPLEMENTED:** four-shot Blender proof scene script and manual Actions workflow committed; runtime render pending.
- **INTEGRATED:** manual proof workflow uses pinned Blender 5.2.5, renders four 540×960/24fps proof MP4s, performs full decode and frame-hash motion QC, and uploads evidence.
- **REUSED:** existing Release and verified voice-stage artifact; exact narration and timings read from manifest.
- **TEST EVIDENCE:** artifact ZIP downloaded and inspected; manifest has 11 segments; manifest declares 107.416 s; WAV sum is 107.520 s; ffprobe MP3 is 107.448 s; voice QC full decode PASS.
- **SECURITY & EXECUTION-BOUNDARY:** no TTS call, credentials, paid service, workflow dispatch, deletion, local Blender render or media overwrite.
- **SOURCE SHA:** manifest `1d0264b4bf4a608fc2113c34248a29a45a1039b381c6ddb76b88bf461399d019`; MP3 `be1f692e4508a3d6d30951f864368d5b72bbdbf1918f5f575be77d5dd2b3eb93`.
- **TIMING QC NOTE:** manifest total (107.416 s), cumulative WAV segments (107.520 s) and mastered MP3 ffprobe duration (107.448 s) differ slightly. Use the mastered MP3's 107.448 s as final mux duration; trim the last visual shot by 72 ms versus the final WAV boundary; preserve the voice unchanged.
- **TEST EVIDENCE:** environment preflight runs #1 `52997772919` and #2 `53064635212` passed. Proof workflow/source commits: scene `73f8231af26703ca428ce1b57822b0e08955be0a`; workflow `95ba5f2be02ab626ebc63853036a6ab5f1ddff65`. Runtime proof output is pending manual dispatch; no MP4 proof is claimed yet.\n- **BLOCKER:** connected GitHub integration cannot dispatch a new workflow. User must start the proof workflow once from its Actions page. No GIF/WebP production assets are claimed to exist.
- **STATUS:** GREEN — plan locked and source verified; PARTIAL — execution preflight pending.


## 5A. Existing Blender runner precedent (read-only audit)

The repository already contains `.github/workflows/blender-3d-benchmark.yml` (blob SHA `4fd229980078932cbba455e2031721205e83bb73`). It uses an Ubuntu 24.04 GitHub-hosted runner, installs FFmpeg/Python, downloads pinned Blender 5.2.5, and allows up to 45 minutes. Its existing test output is a silent 10-second 1280×720, 24 fps MP4 benchmark (240 PNG frames).

**Reuse decision:** reuse its pinned Blender acquisition / background-render pattern as the starting point for a dedicated Howrah visual-only job. Do not reuse its landscape dimensions, 24 fps target, Lion/Rabbit scene, or assume its benchmark proves production readiness. The current workflow does not establish WebP/GIF encoder availability or 1080×1920 performance. Those must be checked in the Howrah preflight. The existing workflow has not been dispatched as part of this plan lock.


---

## 7. User clarification — Blender is the actual production path

The 22-clip Wan 2.2 / Explainer Engine v7.4 description supplied later was **reference material only**, not an instruction to change tools. It does not supersede the Blender production brief.

**Execution decision:**
- Blender remains the primary and actual renderer for this video.
- Build genuine animated 3D scenes: bridge environment, structural steel and hanger assemblies, protective hoods, corrosion detail, fibreglass cover, medical 3D explanation, animated camera and environmental movement.
- Render natural moving footage from Blender. Do not substitute still images, photo zooms, slideshow edits or overlay-only motion.
- Keep the locked **Balanced + Hybrid** visual direction and the exact 11-scene narration map above.
- Reuse the existing Maya2 voice Release and scene WAVs. Never regenerate TTS during visual retries.
- FFmpeg may be used downstream for encoding, muxing and audio synchronization; it must not be treated as a substitute for genuine 3D scene animation.
- Wan 2.2 generation, Modal H100 metered spend, user-generated 22-clip handoff and Explainer Engine v7.4 as primary renderer are **out of scope**. No Wan/Modal spend is required or authorized.
- The 29 shot IDs in Sections 4–5 remain the Blender shot plan. Build reusable 3D assets and animate them across these shots; render in small validated batches.

**Preflight evidence (2027-01-01):** two manual environment preflight runs succeeded: #1 `52997772919`, #2 `53064635212`. Blender 5.2.5 background startup, native WebP, FFmpeg GIF encoder and WebP encoder/muxer all passed. This is environment evidence only; no scene has yet been rendered.\n\n**Next execution gate:** run the newly registered four-shot Blender proof workflow, inspect all four actual MP4 outputs and motion/QC evidence, then seek human approval before full 29-shot rendering.


## 8. Blender environment preflight — verified 2027-01-01

- Workflow: `.github/workflows/howrah-bridge-gutka-blender-preflight.yml`.
- Successful run #1: `52997772919`; successful run #2: `53064635212`.
- Verified on runner: Blender 5.2.5 download/version; background startup; native WebP; FFmpeg GIF encoder; FFmpeg WebP encoder and muxer.
- Evidence artifact from latest run: `https://github.com/sanskaroot/root-media-cloud/actions/runs/53064635212/artifacts/18371535432`.
- Boundary: environment preflight only. It did not render any bridge, engineering, medical or typography scene.
- **Completed later:** four low-resolution Blender proof outputs and reported full-decode QC are recorded in Section 10; overall workflow still requires clean rerun after summary fix.


## 9. Four-shot proof implementation — 2027-01-01

- Scene script: `videos/howrah-bridge-gutkha-3d/blender/proof_render.py`; latest commit `73f8231af26703ca428ce1b57822b0e08955be0a`.
- Manual workflow: `.github/workflows/howrah-bridge-gutka-blender-proof.yml`; commit `95ba5f2be02ab626ebc63853036a6ab5f1ddff65`.
- Scenes: animated bridge/truss, engineering hanger/hood, non-graphic medical tissue, Hindi kinetic typography.
- Target: four 540×960, 24 fps, ~3-second H.264 MP4s.
- Workflow QC: ffprobe format/duration, full decode and unique frame-hash motion check; upload artifact.
- Environment preflight runs #1/#2 succeeded. Proof run 53076196544 subsequently rendered/assembled four outputs and reported QC PASS; see Section 10.
- **Current gate:** clean rerun after summary-step quoting correction, followed by artifact/QC readback and human visual review.
- **Status:** IMPLEMENTATION GREEN / PROOF OUTPUTS REPORTED PASS / OVERALL WORKFLOW PARTIAL pending clean rerun.


## 10. Blender multi-angle proof execution — 2027-01-01

This section supersedes the earlier “proof runtime pending” statement in Section 9. The failed first attempt remains recorded as history; the corrected proof run produced render/QC outputs according to the execution evidence supplied.

### Failure and correction
- Failed run `53066158854`: Blender 5.2.5 did not expose `BLENDER_EEVEE_NEXT`; the scene failed before MP4 render.
- Corrected pipeline commit: `81a1a27` (short SHA supplied; full SHA pending readback).
- `proof_render.py` now uses Blender 5.2.5 **Cycles CPU**, 8 samples and 4 threads.
- Blender creates 9 camera-angle PNG masters: bridge 3, engineering 3, medical 2, typography/backdrop 1.
- `assemble_proof.py` uses Pango/HarfBuzz via `rsvg-convert` for Hindi overlay PNGs, then FFmpeg `zoompan` + `xfade` to assemble four 3-second proof MP4s.
- The PNG masters are Blender-rendered 3D views. FFmpeg adds proof-stage movement/transitions; this does not by itself prove continuous per-frame Blender animation. Full production shots must still meet the registered genuine 3D animation requirement.

### Measured run — `53076196544`
- Blender render time for 9 PNG masters: **15.435 s** total; **1.715 s/PNG** average.
- Bridge: 2.12 / 3.06 / 2.83 s; Engineering: 0.93 / 1.42 / 0.97 s; Medical: 0.94 / 1.70 s; Typography/backdrop: 1.27 s.
- FFmpeg assembly time: **4.941 s**.
- Four proof MP4s reported QC PASS: 540×960, H.264, yuv420p, 24 fps, 3.0 s, 72/72 unique frames and full decode PASS.
- Pango/HarfBuzz Hindi overlay check: “गुटखा छोड़िए” and “सार्वजनिक जगह पर मत थूकिए” rendered with intact Devanagari matras.
- The final workflow-summary step reportedly failed due to a quote-escape bug after render, assembly, QC and artifact upload had completed. Overall Actions conclusion is therefore not GREEN until that summary fix is rerun and verified.

### Estimate discipline
- 1080×1920 high-sample timing and full-film wall-clock figures are estimates only, not measured evidence.
- Do not assume 15–40 seconds per final PNG, 10–25 minutes total, or 5–10 minutes parallel completion as guaranteed.
- Before full production, benchmark a representative actual 1080×1920 shot with final geometry, textures, samples and denoising.

### Next gates
1. Fix summary quoting and rerun the proof workflow.
2. Verify final run conclusion, artifact ID, manifest, all four MP4s and QC JSON from Actions.
3. Human-review the four outputs.
4. After approval, build/render the 29 registered shots in small Blender batches; retain the 107.448-second existing voice unchanged.

**IMPLEMENTED:** Cycles CPU multi-angle Blender proof renderer and FFmpeg proof assembler; short commit `81a1a27`.

**INTEGRATED:** Blender 5.2.5 / Cycles CPU, Pango-HarfBuzz Hindi overlay, FFmpeg assembly and per-stage timing/QC.

**REUSED:** existing preflight and Maya2 voice Release; no TTS regeneration.

**TEST EVIDENCE:** run `53076196544`; 9 PNGs in 15.435 s; assembly in 4.941 s; four MP4s reported PASS with full decode and 72/72 unique frames.

**SECURITY & EXECUTION-BOUNDARY:** no paid compute, Wan/Modal, credentials, TTS call, publishing or full production render.

**SHA:** `81a1a27` short SHA; full SHA/blob SHA pending readback.

**BLOCKERS:** final summary-step quote bug; overall run conclusion/artifact ID readback; human visual approval; representative final-resolution benchmark.

**STATUS:** proof render/QC PARTIAL-GREEN by reported step evidence; overall workflow PARTIAL; full production NOT STARTED.
