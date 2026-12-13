# Shaurya Bhawan — modular block production

The production is planned as 27 independent visual units: 26 nominal 10-second blocks and a final 8.458667-second block, derived from the verified 268.458667-second source narration.

- Machine-readable director shot plan: [shot-list.json](shot-list.json)
- Speech subtitles: disabled by default. The narration is a single continuous master track.
- Each block is an independently rendered silent video asset. The final FFmpeg stage normalizes and transitions video blocks, then muxes the narration once.
- Engine choices are per-shot. HyperFrames + GSAP is the default for 2D/2.5D maps, diagrams, kinetic typography and parallax. Blender is reserved for shots where true 3D geometry, camera orbit/fly-through, lighting and depth materially improve the story. Hybrid composition is permitted.
- Blender candidates in the shot list are not yet evidence of Blender use. A representative headless render benchmark must pass before assigning a batch of shots to Blender.
- The transition handles are planned as 0.6-second visual overlaps. To preserve the exact narration runtime, block renders will include the required transition handles and FFmpeg offsets will be computed from ffprobe durations. Narration itself is never cut or crossfaded at block boundaries.

## Current status

Shot plan authored and committed. The first modular production attempt (run 49073524949) verified audio preparation but stopped at HyperFrames project discovery because the project root lacked index.html. The entrypoint/bootstrap and documented CLI invocation have now been corrected on a remediation branch; a one-block smoke render is required before any full 27-block run.


## Modular implementation added — 2026-12-13

- `render_blocks.py` reads the committed 27-shot plan and generates 27 separate HyperFrames + GSAP compositions with individual durations, designed Hindi editorial headlines and animated SVG depth layers. It does not call Whisper, load transcripts, or create speech-synchronised subtitles.
- A representative 2-second, 1080p/30fps headless Blender Eevee benchmark is a gate. Only if that benchmark passes does the workflow assign four selected true-3D conceptual campus shots (blocks 3, 4, 17 and 26) to Blender. If it fails, the workflow falls back to HyperFrames for all blocks and records that no Blender use is claimed.
- `assemble_blocks.py` probes every silent block, verifies dimensions/fps/no embedded audio, normalizes streams, computes each xfade offset from measured cumulative durations, and muxes the processed narration once at the end.
- Timing contract: each of the first 26 block files includes a 0.6s outgoing handle; the final block has no extra handle. The 26 xfade overlaps therefore cancel the 26 added handles, preserving the full narration runtime without cutting or crossfading speech.
- Every block produces a probe/QC record and SHA-256. Final evidence includes contact sheet, start/mid/end review frames per block, black/freeze logs, loudness/true-peak measurement, final probe and final SHA-256. Freeze detections are review candidates, not automatic failure.
- New workflow: `.github/workflows/shaurya-bhawan-modular-film.yml`; it is separate from the legacy Whisper/caption workflow and has a one-time path-scoped launch bridge plus manual dispatch.
- **Implementation status:** initial modular run `49073524949` failed at HyperFrames project discovery; the missing project entrypoint and CLI invocation are corrected on the remediation branch. Smoke render and subsequent production runtime checks remain pending. Human visual/audio acceptance remains pending.


## HyperFrames project bootstrap remediation — 2026-12-13
- Renderer build now creates `motion-film/index.html` from the authored first block as the project entrypoint, while preserving all 27 standalone block compositions.
- Workflow now generates and validates the 27 compositions before running HyperFrames project discovery.
- Added project info/composition listing, HTML lint, and a one-block render smoke test; full production stages remain gated behind successful smoke QC.
- Corrected per-block invocation to the documented `hyperframes render -c <composition> --output <file>` form; removed the unsupported/unverified `--composition`/worker flags.
- Runtime acceptance remains pending until CI executes the smoke render and the resulting MP4 is probed.


## Cloud font capture — smoke-gate remediation (2026-12-13)
- Every independent block declares an explicit `@font-face` for `Noto Sans Devanagari` using the captured WOFF2 file at `../../capture/assets/fonts/noto-sans-devanagari.woff2`.
- The root HyperFrames entrypoint rewrites that URL to `capture/assets/fonts/noto-sans-devanagari.woff2` relative to `motion-film/index.html`.
- The workflow installs the free Ubuntu `woff2` utility, converts the discovered Noto TTF to WOFF2, verifies the file exists and records both font hashes before HyperFrames lint/smoke.
- The prior run proved 27 composition generation and project discovery, but lint failed because an OS-installed font is not automatically available to cloud rendering. This fix packages the font rather than relying on runner-local font fallback.
- Runtime acceptance remains pending until HyperFrames lint and block-01 smoke render actually pass.


## Sequential 27-block production loop — 2026-12-13

The production workflow runs one ordered loop from Block 01 through Block 27 in a single GitHub Actions run. No repeated manual dispatch or user "Next" prompt is required between blocks.

1. Dispatch with mode `production` (or merge the registered production dispatch file on `main`).
2. Run the Blender benchmark once. Only candidate shots 03, 04, 17 and 26 use Blender if the benchmark passes; otherwise they fall back to HyperFrames + GSAP.
3. For each block in strict order: build only that composition, validate the plan/SVG, render one silent MP4, probe 1920x1080/30fps/duration/no-audio, extract start/middle/end frames, screen for non-blank content and visible motion, create a review strip, and write QC JSON plus SHA-256.
4. Upload each block as its own named 90-day artifact (`shaurya-bhawan-block-N-review`). MP4, QC, review strip, build/render logs and composition remain separate files in that artifact.
5. Record each successful render in the Git-tracked manifest and push that evidence before beginning the next block. The next block is allowed only when every prior block is `RENDERED` with automated QC PASS or `APPROVED`.
6. Any build/render/QC/manifest/artifact failure stops the workflow immediately. Already uploaded artifacts and committed manifest evidence remain saved. A fresh production rerun starts again at Block 01, re-renders in order, and replaces downstream manifest evidence as each new QC result is recorded.
7. Automated QC is a technical gate, not creative approval. After the full loop, review the 27 individual artifacts and record explicit approvals. The final master remains locked until 27/27 are `APPROVED`.

For each block, the 26 earlier files include their 0.6-second outgoing handles; the final block is 8.458667 seconds. The xfade overlaps cancel the handles so the assembled video duration equals the immutable 268.458667-second narration. The narration is muxed once and is never cut or crossfaded at block boundaries.

## Durable approval and master assembly

- `production/shaura/manifest.json` is the 27-row source of truth. A successful render workflow records its run ID, artifact name, SHA-256 and measured duration as `RENDERED`; this does **not** approve the creative.
- After inspecting that exact artifact, dispatch **Shaurya Bhawan — Explicit block approval** with the block number, render run ID, exact MP4 SHA-256, and confirmation `APPROVE`. The workflow downloads the artifact from that run, recomputes the MP4 hash, and only then records `APPROVED` with the GitHub actor.
- The next block may render after every earlier block is RENDERED with automated QC PASS or APPROVED; skipping ahead is rejected by both the workflow and manifest writer. Creative approvals remain mandatory before assembly. Re-rendering a block clears that block and every downstream approval/artifact record because continuity may change. A stale artifact/SHA cannot approve a replacement render.
- **Shaurya Bhawan — Approved 27-block FFmpeg master** is a separate manual workflow. It refuses to start unless all 27 manifest rows are approved, downloads each exact cross-run artifact, verifies every SHA and QC duration, derives each xfade offset from measured clip durations, muxes the immutable narration once, and runs final master QC.
- No assembly should be dispatched while any block is pending, rendered-but-unapproved, or missing an artifact. Automated screening is not human creative review.


## Shaurya Bhawan creative treatment — kinetic typography and cinematic grade

- Visual grade: slightly darker, controlled cinematic exposure with deep forest-green shadows, muted gold/yellow highlights and restrained saffron accents. Avoid clipped whites, neon saturation and flashing/high-frequency effects.
- Typography: retain the narration/storyboard's key editorial phrases as bold, readable title cards (not word-for-word speech subtitles). Render word groups as separate animated spans with staggered, smooth fade/slide/reveal and a restrained accent-rule draw-on.
- Composition: typography is layered over the moving scene with safe margins, contrast backing and a consistent hierarchy; it must not obscure the subject or important architectural details. Scene movement and text entrance should feel like one coordinated shot.
- This is a visual system, not approval of every rendered block. A fresh one-block render and visual inspection are required before rolling the treatment into the full 27-block rerender. Previously rendered artifacts retain their original SHA and are not silently reclassified as revised.
