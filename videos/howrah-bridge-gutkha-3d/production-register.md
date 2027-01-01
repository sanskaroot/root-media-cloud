# Production Register — Howrah Bridge 3D Documentary Short

**Status:** SCRIPT GREEN / VOICE GREEN / BLENDER PROOF OUTPUTS REPORTED PASS / OVERALL WORKFLOW PARTIAL  
**Repository:** sanskaroot/root-media-cloud  
**Branch:** main  
**Reference:** https://youtube.com/shorts/K5PDMwlRCdc  
**Reference video:** “How we Damaged Howrah Bridge? (3D)” — Professor Of How, 91 seconds  
**Target:** Original Hindi documentary Short, 9:16, 30 fps, 10-second 3D visual chunks; final runtime follows verified voice duration.

## Mandatory reads
- `Agent.md`
- `REGISTER.md` — Howrah Bridge + Gutka authoritative project register
- `register/HOWRAH_BRIDGE_GUTKA_BLENDER_PRODUCTION_PLAN.md`
- `register/MAYA2_NATIVE_V4_TTS_MASTER_REGISTER.md`
- `videos/howrah-bridge-gutkha-3d/blender/proof_render.py`
- `videos/howrah-bridge-gutkha-3d/blender/assemble_proof.py`
- `.github/workflows/howrah-bridge-gutka-blender-proof.yml`
- Existing Blender benchmark only as a pinned-runner precedent, not as the primary production renderer.

## Reference extraction
- Transcript retrieval succeeded for YouTube ID `K5PDMwlRCdc`; title and channel verified.
- Original narration is not to be reproduced verbatim. This project uses a fresh script with independently checked historical and health facts.
- Original video’s commercial nicotine-gum pitch is excluded. No brand promotion or unsupported treatment promise.

## Verified facts / careful wording
- News reports citing Kolkata Port Trust officials reported corrosion of protective steel hoods at hanger bases; 6 mm covers were reported to have reduced to about 3 mm after installation/replacement in 2007. This is a historical reported measurement, not a current condition survey.
- 78 hangers (39 each side) are reported for the bridge.
- Later fibreglass protection/covering was reported.
- Do not claim the whole bridge was about to collapse or that all structural hanger steel lost 50% thickness.
- Areca nut and smokeless tobacco are carcinogenic hazards; oral submucous fibrosis is a recognised potentially malignant oral condition. Do not imply inevitable disease.
- Indian National Tobacco Quitline: 1800-112-356. Nicotine-replacement therapy must be presented as a clinician-guided option, not a universal prescription.

## Locked voice contract
- Maya2 Native v4.0, existing identity `suraj_maya2`, Hindi.
- Parameters: exaggeration 0.45, cfg_weight 0.55, temperature 0.65, seed 42.
- Existing `clone_client.py`; existing Modal endpoint and GitHub secret only.
- Master with `master_broadcast_voice(..., speed=1.0)`.
- 48 kHz mono MP3; full decode; SHA-256; canonical GitHub Release.
- No retraining, no provider switch, no new credentials. Voice is generated once; every video retry reuses the exact hash-verified Release asset.

## 10-second visual plan (initial)
1. 00–10: Cinematic aerial establishing shot of Howrah Bridge over Hooghly at dawn; hook.
2. 10–20: Bridge structure reveal; 78 hangers, 39 each side.
3. 20–30: 3D macro of hanger base and protective steel hood.
4. 30–40: Corrosion visualisation; historical reporting attribution.
5. 40–50: 6 mm → ~3 mm protective-cover comparison; clearly label as historical report.
6. 50–60: Fibreglass protective cover installation / maintenance.
7. 60–70: Fact-check visual: protective hood corrosion is not proof the whole bridge was about to collapse.
8. 70–80: Gutkha components and oral-health risk explainer; no product glamorisation.
9. 80–90: Oral submucous fibrosis explainer; non-graphic medical visual.
10. 90–100: Quitline / clinician-guided cessation support.
11. 100–110: Bridge at sunrise; civic responsibility and CTA.
Actual scene timing must be aligned to measured voice timestamps. 10 seconds is a visual-chunk target, not permission to stretch speech or add empty audio.

## Visual quality contract
- Real 3D geometry and camera movement for the bridge, hangers, protective hoods, corrosion and fibre-glass replacement. Use Blender/Three.js where appropriate.
- Blender is the primary renderer and scene animator. FFmpeg is downstream-only for encoding, muxing and audio synchronization; it does not replace 3D animation.
- No still-image zoom/pan substituted for 3D footage. If free rendering cannot meet photorealistic natural-motion expectations, state that limitation and ask before any metered H100/video generation.
- No Wan2.2 H100 or paid video generation without explicit spend approval.
- Hindi captions: word-level timestamps, 3–7 key words highlighted; keep Devanagari words intact.
- Final target 1080×1920 at 30 fps, 9:16. Proof-only target 540×960 at 24 fps.

## Research sources
- https://indianexpress.com/article/news-archive/web/gutkha-is-corroding-howrah-bridge-study/
- https://www.telegraphindia.com/west-bengal/spit-eats-into-base-of-bridge-landmark-lifeline-across-hooghly-chewed-up-by-gutkha/cid/1271407
- https://www.business-standard.com/india-news/after-two-decades-howrah-bridge-in-kolkata-heads-for-a-health-check-up-123052400964_1.html
- https://www.ncbi.nlm.nih.gov/books/NBK611822/
- https://www.ntcp.mohfw.gov.in/
- https://extranet.who.int/fctcapps/fctcapps/fctc/kh/slt/faq

## Workflow separation / no-waste rule
1. Script lock and project register.
2. Voice-only workflow creates TTS once and publishes canonical voice Release + SHA manifest.
3. Render-only workflow downloads and verifies the voice cache; no Maya2 calls, no Modal voice secret, no fallback.
4. Build/render animated Blender 3D shot sequences in validated batches; use Pango/HarfBuzz for Hindi text and FFmpeg downstream for assembly, encoding and exact cached-voice mux.
5. Render retries never regenerate TTS. Retry only the failed stage.
6. Full decode, ffprobe, motion/frozen-frame checks, audio decode/loudness and scene-by-scene human QC.
7. Publish MP4 + QC evidence; update both registers with actual run IDs, commits, SHA-256, duration and results.

## Current status
- **REGISTERED:** production scope and safety gates recorded in `REGISTER.md` before implementation.
- **COMPLETED:** original script, storyboard/shot plan, canonical voice stage, Blender environment preflight and four-shot proof render/QC stages (reported PASS).
- **PENDING:** clean workflow-summary rerun, final artifact readback/human proof approval, full 29-shot animated Blender production, final QC and Release.


## Voice stage completed — 2026-12-31

- **Voice workflow:** `.github/workflows/howrah-bridge-maya2-voice.yml`; commit `903b890019959c45b677c03959d599990414b4a4`.
- **Builder:** `build_voice.py`; commit `ee47a489a316d4512e66dc31f20f2144218e88cc`.
- **Successful run:** `52968232604`; job `163997534219`; all steps succeeded.
- **Root cause and correction:** `MODAL_VOICE_URL` secret endpoint returned HTTP 500 for both long and short requests. The already-proven endpoint from successful run `52906412423` was pinned in the workflow; existing API key secret retained, no new credentials. Failed runs `52967760839`, `52967780720`, `52968074734` created no audio and no Release.
- **Voice:** Maya2 Native v4.0; `suraj_maya2`; Hindi; parameters 0.45 / 0.55 / 0.65 / seed 42; speed 1.0.
- **Canonical Release:** https://github.com/sanskaroot/root-media-cloud/releases/tag/howrah-bridge-3d-voice-v1
- **Release readback:** 15 assets: `scene_01.wav` … `scene_11.wav`, `voice-script.txt`, `voice_manifest.json`, `voice_mastered.mp3`, `voice_qc.json`, `voice-sha256.txt`.
- **Measured narration:** 107.416 seconds; 11 scene segments; MP3 48 kHz mono; 2,579,372 bytes; full decode PASS.
- **MP3 SHA-256:** `be1f692e4508a3d6d30951f864368d5b72bbdbf1918f5f575be77d5dd2b3eb93`.
- **Hash verification:** all files in canonical manifest passed SHA-256 check before Release publication.
- **Next stage:** render-only Blender workflow reuses the canonical voice Release; no Maya2 calls, no Modal voice secret, no fallback. Render retries never regenerate TTS.\n- **Current status:** SCRIPT GREEN; VOICE GREEN; Blender environment preflight GREEN; actual 3D proof render PENDING.


## Clarification — Blender remains primary renderer (2026-12-31)

The Wan 2.2 / 22-clip / Modal / Explainer Engine v7.4 text supplied by the user was reference material only. It is not the production instruction for this project.

- Primary renderer: **Blender**, locked Balanced + Hybrid.
- Build genuinely animated 3D scenes and render moving footage; no slideshow or photo zoom.
- Use the existing 11-scene script and existing Maya2 voice assets. No TTS regeneration.
- Wan 2.2, Modal metered spend, 22-clip user handoff and v7.4 as primary renderer are not in scope.
- Existing Blender preflight passed. Four-shot proof outputs were rendered and QC-reported PASS; next gate is clean workflow-summary rerun and human visual approval before full 29-shot production.
- Status: plan corrected; Blender preflight passed; proof outputs reported PASS; overall proof workflow remains PARTIAL pending clean rerun.


## Blender environment preflight — 2027-01-01

- Workflow: `.github/workflows/howrah-bridge-gutka-blender-preflight.yml`.
- Runs #1 `52997772919` and #2 `53064635212`: both completed successfully.
- Blender 5.2.5 background startup, native WebP, FFmpeg GIF encoder and WebP encoder/muxer: PASS.
- Latest evidence artifact: `https://github.com/sanskaroot/root-media-cloud/actions/runs/53064635212/artifacts/18371535432`.
- This was an environment check, not a scene render.
- Next: four low-resolution genuine Blender 3D proof MP4s, followed by visual review and approval before the full 29-shot production.
- Existing Maya2 voice assets remain immutable and reused; no TTS regeneration.


## Blender proof implementation — 2027-01-01

- Scene script commit: `73f8231af26703ca428ce1b57822b0e08955be0a`.
- Manual proof workflow commit: `95ba5f2be02ab626ebc63853036a6ab5f1ddff65`.
- Four actual Blender scene definitions: bridge/truss; hanger/hood engineering; non-graphic medical tissue; animated Hindi typography.
- Proof format: 540×960, 24 fps, ~3 seconds each. H.264 MP4.
- Automated QC: ffprobe, full decode, and frame-hash motion check.
- **Runtime:** run `53076196544` completed render/assembly/QC stages according to supplied evidence; four proof MP4s reported PASS. Overall run summary step failed and requires clean rerun.
- **Next gate:** verify corrected workflow summary and complete run conclusion, then human-review all four proof outputs.
- Voice Release and all voice assets remain unchanged.


## Blender proof execution and benchmark — 2027-01-01

This addendum supersedes the earlier statement that the proof workflow had not yet been dispatched.

- Failed initial proof run: `53066158854`. Root cause: `BLENDER_EEVEE_NEXT` is not available in pinned Blender 5.2.5; failure occurred before rendering.
- Corrected implementation short commit: `81a1a27` (full SHA pending readback).
- Renderer: Blender 5.2.5, Cycles CPU, 8 samples, 4 threads.
- Blender produced 9 camera-angle PNG masters: 3 bridge, 3 engineering, 2 medical and 1 typography/backdrop.
- Hindi overlays use `rsvg-convert` (Pango + HarfBuzz) to preserve Devanagari matras. FFmpeg assembles the four proof clips using `zoompan` + `xfade`.
- Run `53076196544` reported 9 PNG renders in **15.435 s** (average **1.715 s/PNG**): bridge 2.12/3.06/2.83 s; engineering 0.93/1.42/0.97 s; medical 0.94/1.70 s; typography/backdrop 1.27 s.
- FFmpeg assembly reported **4.941 s**.
- All four MP4s reported QC PASS: 540×960, H.264, yuv420p, 24 fps, 3.0 s, 72/72 unique frames, full decode PASS.
- Hindi strings checked: “गुटखा छोड़िए” and “सार्वजनिक जगह पर मत थूकिए”.
- Workflow-summary step reportedly failed on a quote-escape issue after render/QC/artifact upload. Therefore overall Actions run is not declared GREEN; fix and rerun that final step.
- Important quality distinction: these are Blender-rendered 3D multi-angle PNG masters assembled with FFmpeg motion/transitions. This proof does not yet establish continuous per-frame Blender animation. The final 29-shot production must satisfy the genuine 3D camera/object/environment animation requirement; no slideshow/photo-zoom substitute.
- Final-resolution timing figures are estimates only. Benchmark one representative 1080×1920 production shot before estimating the complete render.
- Existing Maya2 voice remains reused and immutable; no TTS regeneration. Final mastered MP3 target remains 107.448 s.

**Next gates:** repair summary quoting; rerun and verify Actions conclusion/artifact/QC readback; human-review four clips; then proceed to 29-shot Blender batches after approval.

**IMPLEMENTED / INTEGRATED:** Cycles CPU multi-angle proof path, Pango/HarfBuzz Hindi overlays, FFmpeg proof assembly.

**TEST EVIDENCE:** run 53076196544, reported 9 PNGs / 15.435 s, assembly / 4.941 s, four MP4 QC PASS.

**SECURITY & EXECUTION-BOUNDARY:** no paid service, new credential, TTS regeneration, public upload or full production render.

**SHA:** short commit 81a1a27; full SHA pending readback.

**BLOCKER:** final workflow-summary quoting issue; full run conclusion and artifact ID require verification.

**STATUS:** PARTIAL — render and QC stages reported PASS; overall workflow and final production remain pending.
