# Production Status — Khan Sir Accident Short

**Date:** 2026-12-14  
**Status:** PARTIAL — production brief registered; reference binary retrieval is being routed through GitHub Actions.

## REGISTER FIRST — confirmed
- Root production SOP: `agent.md` read; mandatory project workflow retained.
- Release: https://github.com/sanskaroot/root-media-cloud/releases/tag/Khansir
- Reference asset: `vidssave.com.Khan.Sir.Accident.3D.by.Professor.Of.How.720P.mp4`
- Asset id: `875956072`; size: `13,545,953 bytes`; reported SHA-256: `50903493460b95ca30ee2ca58c8ceed23df1e20800da5c7d69fb2e218f131b98`.
- Existing `script.md`, `storyboard.md`, `design.md`, and `credits.md` reused. Existing storyboard is PREVIS with approximate timing, not a verified shot breakdown.

## EXECUTION ATTEMPTS
- GitHub metadata connector: release metadata and asset metadata readable; binary response unsupported.
- Connected aicut media sandbox: refused execution because its available balance is too low. No credits were spent and no retry was made.
- Container network: DNS resolution for github.com unavailable.
- No VideoDB paid-credit retry; no Runway generation; no paid service invoked.

## NEXT IMPLEMENTATION PATH
- Use a repository-owned GitHub Actions workflow to download the public release asset, run ffprobe/ffmpeg scene and frame extraction, and publish a short-lived workflow artifact.
- Inspect extracted frames before replacing the PREVIS storyboard with observed shot-by-shot notes.
- Keep all visuals original; reference is for style/structure analysis only. Do not reuse original footage or music without rights.
- Final narration audio is still required for exact word-level timing and audio mix.

## QC / HONEST STATUS
- REGISTER: confirmed.
- SCRIPT / DESIGN / PREVIS: registered and reused.
- REFERENCE FRAME ANALYSIS: pending binary retrieval.
- RENDER / QC: not started.
- PUBLICATION: not authorized.


## UPDATE — GitHub Actions extraction path
- Workflow implemented: `.github/workflows/inspect-khansir-reference.yml`
- Workflow commit: `0d08c61772cf01735e6e7de2118a2d02e0751003`
- Run: https://github.com/sanskaroot/root-media-cloud/actions/runs/49151071214
- Latest observed run state: `queued`; no extraction artifact exists yet.
- Workflow will download the exact registered release asset, verify byte size, probe metadata, extract two-second frames and scene-cut candidates, and upload a 3-day inspection artifact.
- No render has started. The workflow run must succeed and the extracted frames must be inspected before a shot-by-shot storyboard can be certified.


## VERIFIED EXECUTION UPDATE
- GitHub Actions successfully downloaded the exact release asset (13,545,953 bytes).
- SHA-256 verified against the release metadata:
  `50903493460b95ca30ee2ca58c8ceed23df1e20800da5c7d69fb2e218f131b98`.
- First extraction run failed because the runner image did not include `ffprobe`; this failure was confirmed from job logs.
- Added installation of FFmpeg + ImageMagick in the workflow. Corrected workflow commit: `af5726ee63414e1352997a41e8f6b2483572e3b1`.
- Retry run: https://github.com/sanskaroot/root-media-cloud/actions/runs/49151109964
- Latest observed state at this update: `in_progress`, media-tool installation step active; frames/artifact not yet verified.


## USER-DIRECTED CREATIVE RULES — REGISTERED 2026-12-14
- User explicitly requires a premium, carefully researched storyboard because the written storyboard directly determines the final visuals.
- Do NOT create PowerPoint, slide decks, or static slide-show output. Deliver a continuous motion-graphics video.
- Reconstruct the reference's visual grammar and scene sequence as a new original 2D/2.5D motion piece; do not reuse copyrighted source frames, models, music, or footage without permission.
- Required production stack: HyperFrames as the master deterministic timeline; GSAP for choreographed motion; Three.js for 2.5D depth, camera and 3D vehicle/map elements where useful; FFmpeg for frame extraction, audio processing, encoding and QC. Blender only where HTML/SVG/Three.js cannot achieve the shot.
- Design for dense, intentional motion and high visual continuity, while keeping rendering efficient: reusable scene assets, deterministic animation, limited geometry/material complexity, transform-based animation, render workers=1 unless benchmarks justify otherwise.
- Match reference shot composition, framing, camera language, pacing, visual hierarchy, typography placement, transition logic and graphic motifs as closely as possible, but create original assets. Analyze actual frames before authoring; label approximate timestamps honestly.
- Every shot should be authored as a motion scene with layered depth (foreground / subject / background), parallax or camera motion where appropriate, and purposeful typography/subtitle animation. No PowerPoint-like static cards.
- Follow agent.md exactly: visual identity gate; layout before animation; paused GSAP timelines registered in window.__timelines; HyperFrames timing attributes; no Math.random, Date.now, infinite loops or repeat:-1; scene transitions and entrance animations; Hindi glyph-safe typography; run lint, validate, inspect, animation map, snapshots and draft/final review.
- Do not claim exact word-level sync until the user's narration audio is available and aligned. Do not silently rewrite the registered script; flag factual/ASR uncertainty.

## REFERENCE BINARY + FRAME ANALYSIS — VERIFIED
- GitHub Actions run succeeded: https://github.com/sanskaroot/root-media-cloud/actions/runs/49151109964
- Artifact: khan-sir-reference-inspection (ID 16691717589), 14,936,163 bytes, expires 2026-12-16.
- Original MP4 downloaded and checksum verified; ffprobe: 720x1280, H.264, 60 fps, 63.033333 seconds, AAC stereo 44.1 kHz.
- Extracted 32 timeline samples at 2-second intervals and 8 scene-cut candidates. Contact sheets visually inspected.
- Observed reference visual grammar: vertical 3D CGI white SUV and dark SUV on highway; cutout male presenter against black background with lower subtitles; India/Bihar map with state/route highlights; Ara wedding title card and vehicle interior; aerial/high-angle toll plaza and foggy multilane highway; top-down/three-quarter road vehicle shots; stationary orange sand truck on roadside; rear-impact reconstruction; interior occupant close-ups with red injury callout; stylized hospital-bed/monitor sequence; presenter-led closing with emergency-number vs social-media point.
- The reference alternates presenter explanation and 3D illustrative scenes; it is not a continuous all-3D animation. Recreate this rhythm using original 2.5D scenes and a designed presenter/typography layer, not a slideshow.
- Current sample inspection is every 2 seconds plus scene-cut candidates; not every source frame. Shot timings are observed/approximate, not frame-exact. Detailed storyboard must distinguish observation from creative reconstruction.

## CURRENT GATE
- REGISTER: updated.
- REFERENCE DOWNLOAD / CHECKSUM / PROBE / FRAME EXTRACTION: GREEN with evidence.
- FRAME REVIEW: contact sheets inspected; detailed shot-by-shot storyboard revision in progress.
- HYPERFRAMES PROJECT / THREE.JS / GSAP IMPLEMENTATION / RENDER / QC: not yet completed.
- User narration audio: pending; exact word-level sync and final mix remain blocked on audio.


## STORYBOARD V2 — IMPLEMENTED / REGISTERED
- Reference contact sheets inspected: timeline samples + scene-cut candidate sheet.
- Detailed reference-matched 19-shot 2.5D storyboard replaces generic 17-scene PREVIS.
- Storyboard commit: bd7ec61fe2217e0bed3bdbd4d4a30e4cdbb1b6f6
- File: videos/khan-sir-accident/storyboard.md
- Explicitly maps observed shot language, approximate windows, camera framing, parallax layers, motion/transition, typography, tool assignment, performance plan and QC gates.
- Identified visual grammar: alternating presenter cutout / CGI SUV / India map / wedding bridge / toll aerial / fog highway / sand truck / impact / injury marker / hospital / presenter close. Not a slideshow.
- HyperFrames, GSAP, and HyperFrames CLI skills read for the planning pass. CLI doctor has not yet been executed in a provisioned Node/FFmpeg environment.
- Next implementation: create the real HTML/Three.js/GSAP HyperFrames composition and validate via GitHub Actions; no PowerPoint intermediate.


## IMPLEMENTATION STARTED — NO SLIDE DECK
- Visual identity gate added as uppercase DESIGN.md (HyperFrames requires DESIGN.md before composition HTML): commit d7b75b3cb7374087a7423463733411445d62cf33.
- First actual HTML motion composition scaffold committed: videos/khan-sir-accident/index.html, commit 309cced0e69f772ec5dcb4a35e2a425d1a9b7079. It includes a Three.js road/SUV/truck/fog/map scene, 19 timed editorial beats, GSAP choreography, paused timeline registration at window.__timelines.main, and a HyperFrames root composition. This is an initial implementation scaffold, not a final render.
- HyperFrames QA workflow added: .github/workflows/khan-sir-motion-qa.yml, commit 93c056d746be68857d993c347f93615cc0902d5e. It runs Node 22, FFmpeg, HyperFrames doctor, lint, validate and inspect in GitHub Actions.
- Transition and motion-principle references read; plan uses a consistent fog/headlight/road-line transition vocabulary with selective impact disruption.
- Current implementation caveat: presenter, map labels, toll architecture, wedding environment, passenger/hospital set dressing and final shot-specific visuals are still to be refined; no voiceover/audio alignment; no rendered MP4 or visual QC yet.


## QA BOOTSTRAP FIX
- First QA run 49151825546 failed at setup-node because npm cache was configured without a package-lock file. This was a workflow bootstrap issue, not a HyperFrames code result.
- Removed the npm cache option. Corrected QA workflow commit: 455e0564b0a7a9720339f0ba98174c1a5d85a88f.
- Retry run: https://github.com/sanskaroot/root-media-cloud/actions/runs/49151864275
- Latest observed: setup-node passed; FFmpeg/browser dependency installation in progress; HyperFrames doctor/lint/validate/inspect not yet reported.


## QA RESULT — FONT CAPTURE GATE FOUND
- Retry run 49151864275 completed: FFmpeg/browser setup passed; HyperFrames doctor passed all required checks (two optional local TTS/BGM packages absent, not needed for this composition).
- HyperFrames lint failed on one actionable error: CSS uses Mukta and Rajdhani without captured @font-face declarations; cloud rendering would fall back to a generic font.
- Validate and visual inspect were skipped because lint failed. No render or visual QC has been run.
- Next action registered: add deterministic captured font declarations / renderer-resolvable font assets, rerun lint → validate → inspect, then proceed to shot-specific motion refinement. Keep the premium Hindi typography intact; do not silently replace it with generic fallback fonts.


## MOTION BUILD PASS — 2026-12-14
- Font capture fix committed in `index.html`: Google Fonts import for Mukta (Hindi) + Rajdhani (display); commit `4f6251859db57ebef784a85399f521c5899f8e3a`.
- HyperFrames clip metadata added to all 19 editorial beats: unique `data-start`, `data-duration`, and `data-track-index`; commit `398f3817675fc8fdb99824082a0aa0146eca0bee`.
- Map visibility changed from stateful GSAP callbacks to timeline-driven scale animation so seeking remains deterministic.
- HyperFrames skill references re-read. Confirmed composition clips require unique IDs plus start/duration/track metadata; master timeline remains paused and registered.
- Previous QA run 49151864275: Doctor GREEN; Lint BLOCKED by missing font declarations. Font fix and clip metadata are committed, but no successful post-fix run has yet been returned by the commit-run lookup. Validate/inspect remain pending; no MP4 render exists.
- Next: confirm a new QA run against commit 398f381; fix any remaining lint/validation/inspection findings before expanding the 19 scenes with shot-specific SVG/Three.js graphics and varied motion choreography.


## AUDIO INTEGRATION + QA GATE — 2026-12-14
- User will upload narration to a GitHub Release named `Khan Sir ACC`; audio not yet visible at inspection time.
- Current `Khansir` release (release ID 480714738) contains only the 13,545,953-byte reference MP4; no narration audio asset yet. Do not substitute the reference soundtrack.
- QA run 49152403774 on commit 233fcf1: Doctor PASS, Lint PASS, Validate PASS; Visual Inspect FAIL due to the full-frame #vignette layer being above and fully occluding scene text in shots 17 and 19 (same overlay may affect other shots). Root cause is layer order, not missing text.
- Registered fix: place vignette behind shot content (above Three.js/atmosphere but below .shot) and rerun Visual Inspect.
- After audio upload: locate exact audio asset in the named release, verify format/duration/SHA, transcribe once, create word-level timings, add narration track, subtitle animation and ducked music/SFX, then render and QC. No final render until audio is verified.


## VISUAL INSPECT REPAIR — 2026-12-14
- Fixed root cause from run 49152403774: full-frame vignette had z-index 4 above scene text; moved to z-index 2.5 so it shades the Three.js layer while remaining behind shot typography (z-index 3).
- Added extra camera choreography around fog/truck reveal and impact beat (35.2–43.35s) with timeline-based transforms; commit `5f7e25a4ea511bafbdffda202be40438ed070923`.
- Prior verified gates: HyperFrames Doctor PASS, Lint PASS, Validate PASS. Visual Inspect previously failed on occlusion; rerun triggered by this index.html push and pending.
- Audio release check: `Khansir` currently contains reference MP4 only; user says narration upload is in progress under `Khan Sir ACC`. Recheck release assets before audio integration.


## NARRATION ASSET DISCOVERED — 2026-12-14
- New audio asset is now present in GitHub Release display name `Khansir` (tag `Khansir`), not a release literally named `Khan Sir ACC`.
- Asset: `khansiracc.m4a`, 2,225,024 bytes; release ID 480714738; browser download URL `https://github.com/sanskaroot/root-media-cloud/releases/download/Khansir/khansiracc.m4a`.
- Reference MP4 remains in the same release. Download and verify the M4A (codec/duration/SHA) before attaching it to the composition; transcribe once and sync captions to this exact recording.
- Visual repair QA run 49153478612 is currently running; wait for Doctor/Lint/Validate/Inspect results.


## AUDIO ATTACHMENT PLAN
- HyperFrames contract confirms narration belongs in a separate `<audio>` clip with `data-start`, `data-track-index`, `src`, and `data-volume`; audio duration defaults to media duration.
- Integration target: add narration as a dedicated root track starting at 0, source path `assets/khansiracc.m4a`; CI will download the public Release asset into that path before QA/render so no large binary needs to be committed into Git.
- After CI ffprobe confirms duration, adjust root composition duration to the recording (or preserve full audio duration) and create timed Hindi captions from this recording only.


## MOTION QA GREEN — 2026-12-14
- Run `49153478612` completed SUCCESS on composition commit `5f7e25a4ea511bafbdffda202be40438ed070923`.
- Environment Doctor: PASS; HyperFrames Lint: PASS; Validate: PASS; Visual Inspect: PASS.
- The vignette z-index repair resolved all reported text-occlusion errors. This is a QA gate result only; no MP4 render or frame-by-frame visual review is implied.
- Narration track was subsequently added in commit `4264078248c25823360f3d95767806e7e62ea163`; cloud download/probe job is still running against the release asset. Confirm narration probe before transcribing or rendering.


## NARRATION PROBE VERIFIED — NEXT BATCH REGISTERED
- Cloud run `49153590033` completed SUCCESS. The release download step and FFprobe step both passed for `Khansir/khansiracc.m4a`; Doctor, Lint, Validate and Visual Inspect also passed in the same run.
- Audio source is now confirmed accessible to GitHub Actions. Binary download and ffprobe metadata were generated in the ephemeral runner, but the current workflow does not preserve the probe JSON or print it into a durable register. Exact duration/codec/SHA are therefore not yet recorded here.
- Next registered implementation: add a free, self-hosted GitHub Actions transcription pass using multilingual Whisper (Hindi hint, word timestamps), save transcript + word timings + SRT as versioned text assets, and record FFprobe JSON/SHA in the project register. No paid transcription service or external API credits.
- Once timings are available, add timed subtitle animation to the HyperFrames timeline and align composition duration to verified narration length. Render only after this sync and final QA.


## WHISPER TRANSCRIPTION PIPELINE — IMPLEMENTED, RUNNING
- Added `transcribe.py` (commit `7caf26c3891a0269e507bb7ebd55c3c14c9a2d49`): FFprobe metadata + SHA256, faster-whisper multilingual base model with Hindi hint, word timestamps, transcript JSON/TXT, grouped SRT and technical report.
- Updated QA workflow to Python 3.11, download release narration, run CPU int8 Whisper, commit transcript artifacts, then execute Doctor/Lint/Validate/Inspect. Workflow permissions set to contents: write for the bot-generated transcript commit; workflow trigger paths exclude transcript outputs to prevent recursion.
- Workflow YAML formatting was corrected after invalid escaped newline attempts. Current run `49153917219` is queued/running; do not claim transcript output until its transcription and commit steps complete.
- Two earlier workflow runs failed before job creation due malformed YAML; current workflow file has normalized real newlines and is the active validation attempt.


## USER CREATIVE DIRECTION — NO SUBTITLES (2026-12-14)
- User explicitly confirmed: do NOT create or burn subtitles/captions/transcript overlays.
- Use the existing approved working script at `videos/khan-sir-accident/script.md` as the narrative source.
- Add only scene-specific kinetic typography: short headlines, key words, names, locations, dates and numbers, placed to support each shot. No full spoken-line captions and no word-by-word highlighting.
- Keep the user's narration audio as the voice track; align scene timing to the narration duration, but do not run Whisper transcription.
- The recently added Whisper/SRT pipeline is superseded by this direction and must be removed/disabled before further production implementation. Script remains the source of truth; retain factual/spelling verification flags and do not silently rewrite it.


## NO-SUBTITLE PIPELINE CORRECTION — IMPLEMENTED
- Removed the Whisper/SRT transcription steps from `.github/workflows/khan-sir-motion-qa.yml`; workflow permissions returned to `contents: read`. Narration download + FFprobe and HyperFrames QA remain.
- Deleted `videos/khan-sir-accident/transcribe.py` because the user does not want subtitles/transcription.
- Commits: workflow `9591693c2d6ebd852dc323b0ced40284298c594e`; script deletion `a91d3382364c0486323329f027b76ab9bafd6aed`.
- Verification: workflow file inspected and contains no Whisper, transcript, or SRT steps; transcribe.py returns 404 (deleted). QA run `49154260855` is currently executing the remaining narration-probe + HyperFrames checks. No final MP4/render is claimed.
- Next implementation must be script-led scene typography only, not captions: concise scene headlines/key phrases/location/date/number overlays, with the narration track retained.


## FOLLOW-UP QA SNAPSHOT — 2026-12-14
- Rechecked run 49154260855 (commit 9591693c2d6ebd852dc323b0ced40284298c594e): setup, FFmpeg/browser dependencies, narration Release download + FFprobe, HyperFrames Doctor and HyperFrames Lint all completed SUCCESS.
- HyperFrames Validate was still IN_PROGRESS at the time of this snapshot; Visual Inspect was pending. Do not mark the run GREEN until both finish successfully.
- Confirmed source script and 19-shot storyboard remain in the repository. The storyboard still contains obsolete subtitle/caption instructions; next implementation pass must revise those sections to scene-specific key text only, with no subtitles, transcript overlays, or word-by-word highlighting.
- Narration remains an audio track; exact scene timing must be conformed to its verified duration. No render has been produced or QC-reviewed yet.


## NO-SUBTITLE QA VERIFIED — 2026-12-14
- Run 49154260855 completed SUCCESS. Steps passed: narration Release download + FFprobe, HyperFrames Doctor, Lint, Validate and Visual Inspect.
- This validates the current composition structure and CI inspection only; it is not an MP4 render and does not establish final visual quality or audio synchronization.
- Narration fetch/probe works in CI. The workflow output has not yet been persisted as a report, so exact duration/codec/SHA still need to be captured for the production record.
- Next implementation is to remove all caption/subtitle semantics from storyboard/design and replace scene text with concise editorial headlines only; then revise the HTML shot copy accordingly. No Whisper, SRT, transcript overlay or full spoken-line captions.


## SCENE TYPOGRAPHY PASS — IMPLEMENTED / AUDIO PROBE EVIDENCE
- Storyboard updated: concise scene-specific labels for all 19 shots; explicit no-subtitle/no-caption/no-transcription policy. Commit: 8511465a0dc6162622fe68649ea51aee96381fbb.
- Design policy updated to scene-headline-only typography. Commit: 3f9a863d407788eeac05a1701c69f854badb34fd.
- HTML copy updated: removed every .sub and caption element; 19 headline elements remain. Commit: c09e2b63e93c885cab0816d9021785de8bbf1e76. Read-back verification: 0 .sub elements, 0 caption references, 19 headlines.
- Narration evidence from successful QA run 49154260855: SHA-256 15e992496b00ae15d76e9d24d0dbf70f67aabe4095e57678f6857def4584deda; AAC, 48,000 Hz, stereo; duration 91.946667 seconds; size 2,225,024 bytes.
- IMPORTANT TIMING BLOCKER FOUND: current composition duration is 63.033 seconds, while narration is 91.946667 seconds. Do not render this mismatch. Next register the timing-conform plan, then update all 19 shot windows, timeline cues and composition duration to the verified narration length. Scene boundaries will remain approximate until audio is auditioned; do not claim word-level sync.
- Latest HTML change is committed, but its own post-change QA run has not yet been confirmed. No MP4 render or final visual QC exists.


## NARRATION TIMELINE CONFORM — IMPLEMENTED
- Composition duration changed from 63.033s to the verified narration duration 91.946667s.
- All 19 shot data-start/data-duration windows and corresponding GSAP absolute timeline cues were scaled consistently (factor 1.45870682); final shot ends at 91.947s. Commit: 8415ed78f5feedbf0fb54378da5a766dff6178e6.
- This is duration conformance only, not word-level or sentence-level audio sync. Exact internal cut points remain provisional until narration is auditioned against the script.
- Post-change CI run: 49154720798, currently IN_PROGRESS. Wait for Doctor/Lint/Validate/Visual Inspect before calling this pass verified.
- No render has been run. Do not report final video complete.


## DIRECTOR'S CREATIVE GATE — USER CONFIRMED (2026-12-14)
- User explicitly rejects PowerPoint/slideshow output. Target is a cinematic motion picture: Three.js spatial scenes + GSAP choreography + SVG/HTML editorial graphics + HyperFrames deterministic master timeline + FFmpeg sound design/encode; Blender only for a shot where it materially improves realism and is technically justified.
- Storyboard is the source of truth: every shot must specify narrative beat, visual composition, camera/lens/movement, 3D action, graphic layer, concise on-screen editorial text, sound/podcast treatment, transition, timing and tool assignment. Build the storyboard before scene implementation; video must follow it.
- Audio is podcast-like story narration: preserve the supplied voice, design ambience/SFX/music ducking and intentional pauses around it; NO subtitles, captions, transcript overlays or word-by-word highlighting. Use only concise scene-specific labels from the existing script.
- Reusable 3D scene rigs are preferred over still images: highway/vehicle, map/route, wedding departure, fog/truck/impact, rescue/hospital, final 112/social-notification visual. Distinct camera angles and subject motion per beat; layered foreground/midground/background; new visual information every 2–4 seconds.
- User expects visible motion and premium graphic craft, not a slide deck. Human visual QC of draft and final is mandatory; do not claim completion from lint/inspect alone.
- QA run 49154720798 has now completed SUCCESS on commit 8415ed78f5feedbf0fb54378da5a766dff6178e6: narration fetch/probe, Doctor, Lint, Validate and Visual Inspect all passed. This is structural CI evidence only, not a rendered film.
- Existing storyboard and DESIGN.md contain stale contradictory lines (subtitles/63-second timing); next commit must replace these with one authoritative 91.946667-second, no-subtitle, cinematic storyboard and corrected design constraints before further HTML implementation.


## STORYBOARD V3 LOCKED — IMPLEMENTATION GATE
- Authoritative 19-shot cinematic storyboard committed: `2a1ceda9891d81bda55417bd42738383da51dd18`.
- DESIGN.md updated and locked to premium 2.5D/3D + story-podcast direction: `8d531c6a27703c43bbfe25c672e0cf489cbbd445`.
- The storyboard now defines every shot's time window, narrative beat, environment, camera/3D action, exact short editorial text, sound treatment and transition. It explicitly forbids slideshow/static-card output and all subtitle/transcript workflows.
- QA run 49154720798 completed SUCCESS: narration fetch/probe, Doctor, Lint, Validate and Visual Inspect all passed. This is CI structure evidence, not visual film QC.
- Read-back audit found a critical composition metadata mismatch: root `data-duration` currently reads 134.124s while narration is 91.946667s. Correct root duration before rendering. Existing HTML still uses a shared road/car/truck/map scene and is not yet the storyboard-complete cinematic film. The next implementation must add distinct spatial sets and shot-specific camera/action choreography; do not call it finished or render final yet.


## STORYBOARD-LED SPATIAL SCENE PASS — IMPLEMENTED (DRAFT, NOT FINAL)
- Composition root duration corrected to 91.946667s (it had incorrectly drifted to 134.124s despite the shot windows being 91.946667s). Commit: `b8773327ac1c66dfe7b98b9c8d1b1abae563766a`.
- Added distinct Three.js spatial set groups for podcast studio/microphone, wedding lights/arch, generic toll plaza, hospital bed/monitor, distant homes and 112/social notification ending. Each group has timed GSAP scale choreography; reused road/SUV/truck rigs remain.
- Scene text has been adjusted toward storyboard editorial labels. No subtitle or `.sub` elements were reintroduced.
- IMPORTANT LIMITATION: this is an expanded spatial previs pass, not yet the finished high-fidelity film. Existing vehicle geometry is still primitive/blockout quality; the 19 shots do not yet each have fully unique set dressing, physically convincing vehicles, or finished audio mix. Do not call this final or premium-complete.
- Storyboard/design are now authoritative and committed (`2a1ceda...`, `8d531c6...`). Next verify current HTML through GitHub Actions, then iterate on distinct shot staging/camera choreography and render a draft for actual frame review.
