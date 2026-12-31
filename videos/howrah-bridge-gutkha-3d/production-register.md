# Production Register — Howrah Bridge 3D Documentary Short

**Status:** REGISTERED / IMPLEMENTATION PENDING  
**Repository:** sanskaroot/root-media-cloud  
**Branch:** main  
**Reference:** https://youtube.com/shorts/K5PDMwlRCdc  
**Reference video:** “How we Damaged Howrah Bridge? (3D)” — Professor Of How, 91 seconds  
**Target:** Original Hindi documentary Short, 9:16, 30 fps, 10-second 3D visual chunks; final runtime follows verified voice duration.

## Mandatory reads
- `Agent.md`
- `REGISTER.md` — Howrah Bridge 3D documentary production entry
- `register/MAYA2_NATIVE_V4_TTS_MASTER_REGISTER.md`
- `explainer-engine-v7/chatgpt-god-v7-4/build_chatgpt_god.py`
- `explainer-engine-v7/chatgpt-god-v7-4/god_engine.js`
- `explainer-engine-v7/meta-muse-v7-4/build_meta_muse.py`
- `explainer-engine-v7/meta-muse-v7-4/muse_engine.js`
- Existing Blender benchmark and v7.4 render workflow.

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
- HyperFrames v7.4 owns the final timeline; GSAP handles captions and graphic overlays; FFmpeg handles final mux/encode.
- No still-image zoom/pan substituted for 3D footage. If free rendering cannot meet photorealistic natural-motion expectations, state that limitation and ask before any metered H100/video generation.
- No Wan2.2 H100 or paid video generation without explicit spend approval.
- Hindi captions: word-level timestamps, 3–7 key words highlighted; keep Devanagari words intact.
- Target 720×1280 at 30 fps per the locked Shorts benchmark; upscale only if source detail supports it.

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
4. Build/render 10-second visual chunks, assemble with v7.4, add captions and sound design, mux the exact cached voice.
5. Render retries never regenerate TTS. Retry only the failed stage.
6. Full decode, ffprobe, motion/frozen-frame checks, audio decode/loudness and scene-by-scene human QC.
7. Publish MP4 + QC evidence; update both registers with actual run IDs, commits, SHA-256, duration and results.

## Current status
- **REGISTERED:** production scope and safety gates recorded in `REGISTER.md` before implementation.
- **PENDING:** original script, storyboard, design, credits, TTS, 3D scene production, render, QC and Release.
- No TTS or video render has been run yet.
