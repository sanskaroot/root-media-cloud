# Sanskaroot Kids — Reusable Educational Documentary Workflow (720p)

Date: 2026-12-25
Status: REGISTERED — workflow contract approved; implementation and runtime pilot pending

## User decision
The user approved this production method for Chapter 3 and all subsequent educational chapters/videos. Final delivery resolution is **1280×720 (720p)**, not 1920×1080. This is the default unless the user explicitly changes it.

## Production approach: two-layer hybrid documentary
1. **Accurate learning layer:** one continuous, consistent Hindi/English narration track generated in one pass where practical (Edge TTS, Piper, or supplied recording); exact HTML/CSS rendered boards/slides for every source line, table, data point and MCQ. Preserve all source content; no omissions, paraphrase substitutions, clipping or unreadable dense tables.
2. **Host and visual layer:** consistent Sanskar host identity for welcome, selected explanations and closing; a small number of purposeful AI/Flow or 2D/2.5D cinematic visual shots (normally key visual beats only), not a new Google Flow clip for every 10 seconds or every sentence. Use visuals where they clarify the lesson; keep text-heavy learning content on deterministic boards.

## Rendering and assembly
- Repository: `sanskaroot/root-media-cloud`; use Root Media Cloud / Sanskaroot Motion Engine and GitHub Actions where practical.
- Final video: 1280×720, 30 fps, H.264, yuv420p, AAC 192 kbps.
- Assemble narration, timed boards, selected host/visual shots, transitions and captions with FFmpeg; use audio timing as the master timeline.
- Use Noto Devanagari subtitles/captions and suitable Hindi/English fonts.
- Use restrained zoom/pan and xfade transitions; avoid visual effects that reduce text readability.
- Prefer free/local/open-source paths; no paid API/service or new credentials without explicit user approval.
- Do not publish/upload publicly unless separately and explicitly authorized.

## Content integrity and quality gates
1. Register the chapter and source materials before implementation; preserve source content.
2. Build a line-by-line content inventory and map every line, table, numeric value and MCQ/answer to a timed board/scene.
3. Check narration completeness and pronunciation; keep one voice identity and consistent delivery across the chapter.
4. Fit text to safe margins; validate every board at 1280×720, including dense tables and MCQs, with no clipping, overlap or unreadable type.
5. Check audio/video synchronization and subtitle timing.
6. Run FFprobe metadata checks and full FFmpeg decode; verify 1280×720, 30 fps, H.264/yuv420p, AAC 192 kbps, duration and audio presence.
7. Inspect representative frames throughout the video and confirm full content coverage before delivery.
8. Keep intermediate files and final outputs organized in the registered project paths; report actual evidence and blockers. Never claim a render or QC step that was not run.

## Reusable chapter pipeline
Source/PDF → content extraction and line-by-line inventory → storyboard and narration script → single continuous voice track → deterministic HTML/CSS boards for all exact content → limited Sanskar host/key visual shots → timed FFmpeg assembly → captions → 720p render → content/audio/visual/technical QC → final MP4.

## Scope and exclusions
- Applies to Chapter 3 and all subsequent Sanskaroot Kids educational chapters/videos unless the user explicitly overrides it.
- This register records the approved workflow; it does not claim that a renderer, workflow, or Chapter 3 pilot has already been implemented or tested.
- No 1080p default, no unnecessary per-10-second Flow generation, no content truncation, no paid service, no new credentials, and no public upload without separate approval.

## Implementation status
- REGISTERED: this workflow contract and 720p output target.
- IMPLEMENTATION: pending inspection/reuse of existing RMC engines and workflow files.
- TEST EVIDENCE: pending a real Chapter 3 pilot render and QC.
- Next: inspect existing narration/visual/render systems and register dependencies; reuse existing components before adding new code.
