# Batch 9 HyperFrames Font and Clip Ownership Remediation

Date: 2026-12-11
Repository: sanskaroot/root-media-cloud
Branch: feat/production-library-render-e2e-batch9

## Evidence-led finding
After the manifest fixture digest correction, hosted run 48840439024 passed Story 13/13, Storyboard 15/15, Integration 20/20 and Render Adapter 14/14, generated the three-scene manifest and HyperFrames project, then failed HyperFrames lint.

Lint evidence:
- Blocking error: font_family_without_font_face for Noto Sans Devanagari. Installing the OS font alone does not make it available to HyperFrames cloud capture; the project must package and declare the font.
- Warnings: timed elements lack class="clip".
- Warnings: nested scene markup is flagged as a sub-composition candidate.

## Remediation plan
- Bundle a rights-cleared Noto Sans Devanagari font file inside the generated HyperFrames project's capture/assets/fonts directory.
- Use the runner's installed font source and convert to WOFF2 using the Ubuntu woff2 utility; do not fetch a third-party font from an unverified source.
- Add a matching @font-face declaration with the exact relative asset path and weight.
- Mark every timed scene element with class="clip".
- Re-run lint. Treat nested structure warnings as non-blocking only if lint passes and actual captured frames are visually inspected; if the runtime shows clipping/timing problems, refactor into supported sub-compositions.
- Continue to one-worker HyperFrames render, FFmpeg mux, ffprobe, A/V alignment, visible motion, black-frame scan, preview frames and SHA-256.

## Acceptance
No render acceptance until hosted MP4 exists, QC passes, and actual representative frames show correct Devanagari glyphs/matras and intended scene timing. Record exact Action run, artifact, MP4 SHA and frame review.

## Boundaries
Synthetic-only. GitHub-hosted Ubuntu 24.04, one worker. No paid APIs, credentials, private lesson assets, Suraj voice, TTS, publishing, deployment, RME/Windows Worker or BullRoot. No main merge.

## Additional fixture assertion correction — 2026-12-11
- Latest hosted run **48841240958** showed the updated 16-case adapter suite at 15/16. The Hindi preservation assertion looked only at scene 0, while the target matra/conjunct sentence is in scene 1 after the storyboard planner splits each narration paragraph into its own scene.
- Production source and manifest validation are not implicated. Correct the assertion to inspect scene 1 and retain exact Devanagari preservation checks; do not weaken the implementation.
- Then rerun all hosted gates. Status remains PARTIAL until actual MP4/QC/frame inspection passes.

## Root timeline registry correction — 2026-12-11
- Hosted run **48841487595** passed all contracts (Story 13/13, Storyboard 15/15, Integration 20/20, Render Adapter 16/16), packaged Noto Sans Devanagari WOFF2 and then failed lint with one error: `missing_timeline_registry` in `index.html`.
- External scene compositions already register their own GSAP timelines. The root composition must also initialize `window.__timelines` and register its root timeline.
- Keep the fix in the generated root HTML; rerun lint and continue render/FFmpeg/QC.
- Status remains PARTIAL until MP4, technical QC and representative-frame review pass.

## Scene-boundary visual remediation — 2026-12-11
- Hosted run **48841915026** completed SUCCESS: HyperFrames lint 0 errors/0 warnings; 15s render; FFmpeg mux; all 9 QC checks passed; artifact uploaded.
- MP4 SHA-256: `6fbce9586db5da7a91fa196ca9874efbad3d06e528c220ff44356c36090f2bd4`; artifact ID `16555060170`.
- Visual inspection of actual frames confirmed correct Hindi shaping and scene content at 1s, 6s, 11s and 14s. Frames sampled exactly at scene starts 5s and 10s are blank because the entering scene's GSAP fromTo sets autoAlpha=0 on its first frame.
- Remediation: start scene entrance at visible opacity (0.85) while retaining the small vertical movement and fade-in to 1.0; keep outgoing fade and clip ownership unchanged. Add a regression assertion for nonzero initial opacity and inspect exact boundary frames at 5s and 10s after rerender.
- Acceptance remains pending until new MP4/QC and exact boundary-frame inspection pass.
