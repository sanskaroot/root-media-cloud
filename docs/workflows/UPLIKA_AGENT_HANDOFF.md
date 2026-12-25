# Uplika Agent Handoff — Reusable RMC Workflow

## Purpose

Prepare a verified final video, preserve the intended source audio, and hand the exact file to the user's Uplika agent workspace. This workflow does **not** publish to YouTube.

## 1. Register and scope

1. Update `REGISTER.md` before implementation.
2. Confirm the intended clip order and exact output filename.
3. Do not overwrite unrelated project files or touch unrelated dirty working-tree changes.
4. Never place private Uplika upload URLs, tokens, OAuth secrets, or credentials in public repository files.

## 2. Assemble the video

1. Keep source clips in the production input folder.
2. If the production's ordering convention is a numeric suffix after the final underscore, sort by that suffix ascending; do not use filesystem enumeration order.
3. Preserve each clip's embedded audio by default.
4. Do not add voiceover, music, narration, or sound effects unless the user explicitly asks.
5. For compatible streams and a simple join, use FFmpeg concat demuxer with stream copy. If streams are incompatible, stop and report the incompatibility; do not silently substitute a different edit.

## 3. Verify before handoff

- Confirm expected source count and that every source has the required streams.
- Probe the final file with FFprobe; record video/audio codecs, dimensions, frame rate, duration, and byte size.
- Run a full decode check (for example, FFmpeg decode to null) and require a successful exit.
- Calculate SHA-256 and record it with the production evidence.
- Store final output under `E:\Shotcut-Studio\08_OUTPUT_FINAL`; keep inputs, project files, caches, and working assets on E:.

## 4. Upload to Uplika

1. Open the exact upload URL supplied by the user in the paired laptop browser.
2. Select **Choose files**.
3. In the Windows file picker navigate through **This PC → Local Disk (E:) → Shotcut-Studio → 08_OUTPUT_FINAL**.
4. Select the exact verified final MP4 and click **Open**.
5. Wait for the upload to finish.
6. Verify both:
   - the selected file card displays a green check; and
   - the page displays **All set** and says the agent can see the file.
7. Only then report the upload as successful. If either confirmation is missing, report it as pending/unconfirmed.

## 5. Keep YouTube separate

Uplika handoff is not a YouTube upload or publication. Do not open YouTube Studio, change visibility, schedule, or publish unless the user separately requests and authorizes that action.

## 6. Execution evidence — 2026-12-25

- Production: Khargosh-Kachhua.
- Final file: `Khargosh-Kachhua_Sanskaroot_Final.mp4`.
- Local path: `E:\Shotcut-Studio\08_OUTPUT_FINAL\Khargosh-Kachhua_Sanskaroot_Final.mp4`.
- 15 source clips ordered by ascending numeric suffix.
- Original embedded audio retained; no added voiceover or music.
- FFprobe: H.264 360×640, 24 fps; AAC audio; 150.4 seconds; 26,611,820 bytes.
- Full decode: `FULL_DECODE_PASS`.
- SHA-256: `19B41474781A2E67B9B1262A8586700E533DA9CDD52AB379AF807FCD51C90677`.
- Uplika confirmation: green check on the file card and **All set** displayed.
