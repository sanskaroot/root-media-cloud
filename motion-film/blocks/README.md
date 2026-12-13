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


## Serial per-block production gate — 2026-12-13

The production workflow now follows a single-block cycle, not a 27-block batch:

1. Dispatch with mode `block` and exactly one `block_number` (1–27).
2. Generate only that block's HTML composition, validate its SVG/font/geometry contract, and render only that block as a silent MP4. Other block compositions and MP4s are not generated in that run.
3. Run per-block FFprobe checks (1920x1080, 30fps, planned duration, no embedded audio), extract start/middle/end review frames, screen for non-blank content and visible change, create a review strip, and record QC JSON plus SHA-256.
4. Upload a uniquely named per-block artifact with 90-day retention. A failed technical/automated screen fails that block's run; fix and rerun that block before moving on.
5. The automated visual screen is only a filter, **not creative approval**. Review the uploaded block frames/clip before dispatching the next block. Keep the 27 approved artifacts individually available for the later master assembly.
6. The former batch-render/full mode is removed from the workflow. Do not assemble the master until all 27 block artifacts have passed individual review. Final assembly will be a separate gated FFmpeg stage with duration-derived xfade offsets and one continuous narration mux.

For each run, the selected block's 3D candidates (03, 04, 17, 26) receive a free headless Blender benchmark first; only a passing benchmark permits Blender for that selected shot. Other shots use HyperFrames + GSAP. Blender failure falls back to HyperFrames and is explicitly recorded.

Current limitation: the GitHub artifact is the saved per-run block package; the current connector does not automatically merge prior-run artifacts into a persistent 27-row approval manifest. That cross-run collection/assembly gate must be implemented before final FFmpeg assembly. Human review status must never be inferred from an automated QC JSON.


## Durable approval and master assembly

- `production/shaura/manifest.json` is the 27-row source of truth. A successful render workflow records its run ID, artifact name, SHA-256 and measured duration as `RENDERED`; this does **not** approve the creative.
- After inspecting that exact artifact, dispatch **Shaurya Bhawan — Explicit block approval** with the block number, render run ID, exact MP4 SHA-256, and confirmation `APPROVE`. The workflow downloads the artifact from that run, recomputes the MP4 hash, and only then records `APPROVED` with the GitHub actor.
- The next block cannot render until every earlier block is APPROVED; skipping ahead is rejected by both the workflow and manifest writer. Re-rendering a block clears that block and every downstream approval/artifact record because continuity may change. A stale artifact/SHA cannot approve a replacement render.
- **Shaurya Bhawan — Approved 27-block FFmpeg master** is a separate manual workflow. It refuses to start unless all 27 manifest rows are approved, downloads each exact cross-run artifact, verifies every SHA and QC duration, derives each xfade offset from measured clip durations, muxes the immutable narration once, and runs final master QC.
- No assembly should be dispatched while any block is pending, rendered-but-unapproved, or missing an artifact. Automated screening is not human creative review.
