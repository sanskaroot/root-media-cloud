# Shaurya Bhawan Blender Block 01 — Run #3 failure and remediation

**Date:** 2026-12-13  
**Branch:** `feat/shaurya-blender-block01-20261213`  
**Run:** [GitHub Actions #49090664266](https://github.com/sanskaroot/root-media-cloud/actions/runs/49090664266)  
**Job:** `render-block-01` / `151006182710`  
**Status:** BLOCKED — render script configuration failed before frame rendering.

## Verified failure evidence
- Checkout: PASS.
- Blender 5.0.1 and FFmpeg installation: PASS.
- Scene script launched and passed the earlier Blender 5 layered Action/Slot animation traversal and Eevee engine preflight.
- Selected engine: `BLENDER_EEVEE`; sample setting: 48.
- Failure at `production/shaurya-blender/block01.py` line 80:
  `scene.render.image_settings.file_format='FFMPEG'`
- Blender 5.0.1 raised:
  `TypeError: enum "FFMPEG" not found in ('JPEG', 'OPEN_EXR', 'PNG', 'WEBP', 'BMP', ...)`
- The script confused the still-image `ImageFormatSettings.file_format` enum with the movie output configuration. FFmpeg is configured through `scene.render.image_settings` only for the frame/image encoding fields where appropriate; video output must use Blender's render output file-format enum/API exposed by the installed build. This exact API must be discovered from Blender 5.0.1 RNA at runtime before assigning it.
- Technical QC then failed because `block01.mp4` did not exist; upload step was skipped. No frames, MP4, QC report, review image, or SHA-256 were produced. This is not a render-quality result.

## Registered remediation — before implementation
1. Add a Blender 5.0.1 output-format preflight that prints the available enum identifiers for `scene.render.image_settings.file_format` and the relevant render/movie output API, plus FFmpeg container/codec enum identifiers.
2. Use only the supported movie-output enum discovered from RNA. Do not assign `FFMPEG` to the still-image `image_settings.file_format` property if it is not exposed there.
3. Configure MPEG-4 / H.264 only after checking the corresponding enum identifiers; fail closed with a readable diagnostic if the installed Blender build does not expose a supported movie output path.
4. Add a lightweight preflight mode that creates the scene and validates output settings without rendering the full 300 frames. Run this before the full render.
5. Run a tiny disposable test encode (few frames) through the same Blender output configuration and confirm a non-empty MP4 with FFprobe before the 10-second production render. The test must not be mistaken for Block 01 acceptance.
6. Keep the production contract unchanged: silent 1280×720, 30fps, frames 1–300, exactly 10 seconds, Eevee only, original narration excluded.
7. Harden QC to report a clear missing-output failure while preserving diagnostic logs; upload failure diagnostics even when render/QC fails where feasible.
8. After the full render, verify dimensions, exact 30/1 fps, 300 frames, 10-second duration, H.264, no audio stream, frame integrity, sample-frame motion/blank-frame checks, and SHA-256. Inspect the actual contact sheet before asking the director to review.
9. Blocks 02–27 remain prohibited until the director reviews and explicitly approves Block 01.

## Execution boundary
- No paid renderer/service, new credentials, secret access, deployment, public publishing, destructive cleanup, narration modification, or work on Blocks 02–27.
- Do not claim success based on script edits, Blender startup, or a passing smoke test alone.
- **Next action:** implement the RNA-discovered output configuration and preflight only after this failure record is committed.

## Result
- Run #3: FAIL at video-output configuration; no MP4 or artifact.
- Root cause: unsupported `FFMPEG` value assigned to the still-image file-format enum.
- Remediation implementation, test encode, full render, technical QC, visual inspection: PENDING.
