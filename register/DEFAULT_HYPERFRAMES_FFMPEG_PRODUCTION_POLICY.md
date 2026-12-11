# Default Video Production Pipeline Policy — Register First

**Status:** REGISTERED — policy clarification; implementation remains separately gated  
**Date:** 2026-12-08  
**Repository:** `sanskaroot/root-media-cloud`  
**Feature branch:** `register/default-hyperframes-ffmpeg-policy`

## User decision

The user clarified that Blender is to be used only when a particular scene genuinely needs 3D. Blender is not a mandatory or default tool for every video.

## Production defaults

1. **HyperFrames is the default scene-authoring and motion-graphics lane.** Use it for ordinary video scenes, 2D/SVG character animation, kinetic Hindi typography, overlays, transitions, camera/parallax movement, and reusable scene components.
2. **FFmpeg is always part of the standard output pipeline.** Use it for final encoding/muxing, audio handling, ffprobe inspection, media QC, and output hashing.
3. **Blender is optional and scene-specific.** Introduce it only when the storyboard or visual brief contains a concrete 3D requirement that HyperFrames cannot reasonably satisfy at the required quality. Use it for those selected shots only; do not route the entire video through Blender by default.
4. **Mixed pipeline is allowed:** render only the selected 3D shots in Blender, then bring those outputs into the HyperFrames/FFmpeg workflow as appropriate. Keep HyperFrames and FFmpeg as the normal production backbone.

## Selection gate for Blender

Before adding Blender to a project, record:
- The exact scene/shot requiring 3D.
- Why HyperFrames/SVG/2D motion graphics are insufficient for that shot.
- Expected visual benefit and CPU render-time/resource impact.
- Whether the 3D shot can be rendered independently and then composited/encoded with the standard pipeline.

If no specific 3D need is identified, do not use Blender.

## Change-control and safety boundaries

- This policy does not modify or delete the accepted Blender benchmark, accepted HyperFrames v1 benchmark, existing finished videos, or existing workflows.
- Keep the HyperFrames v2 benchmark PR #11 as a separate review item; this registration does not merge it or dispatch its workflow.
- No private ROOT Media Engine or BullRoot changes; no local heavy rendering on the user's Celeron laptop.
- Manual workflow dispatch only; free-first; no paid APIs/services, new credentials, billing, or auto-publishing.
- Maintain the production target of 1280×720, 24 fps unless a specific project register says otherwise; use one worker/concurrency on CPU-constrained jobs.
- Register project-specific exceptions before implementation.

## Next implementation lane

Continue the existing HyperFrames motion-graphics benchmark v2 as the next quality-improvement lane, subject to its existing PR review/merge gate and a separate actual workflow run. Do not start another Blender benchmark unless a future scene-specific requirement justifies it.

## Acceptance and reporting

A policy registration is not an implementation or runtime pass. Any later benchmark must report:
- IMPLEMENTED / INTEGRATED / REUSED.
- Actual workflow run and commit SHA.
- Tool versions and render settings.
- ffprobe/QC evidence, motion evidence, output SHA-256, artifact size/expiry.
- Security/execution-boundary evidence and blockers.
- User visual review before calling the result accepted.
