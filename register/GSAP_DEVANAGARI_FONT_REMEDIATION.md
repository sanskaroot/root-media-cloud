# Batch 3 Remediation — Devanagari Font Support

**Status:** Registered before implementation.  
**Base:** Motion-QC remediation branch after hosted render evidence.

## Observed defect
Hosted run `48817894871` passed render, ffprobe, calibrated visible-motion QC, black-frame scan and artifact upload. Artifact ID `16538533646` contains MP4 and sample frames. Visual inspection of frames 1, 3, 5, 7 and 9 shows Devanagari text as missing-glyph boxes. The synthetic SVG composition currently requests Arial, which is not a suitable Devanagari font on the Ubuntu runner.

## Planned fix
- Install the free Ubuntu package `fonts-noto-core` and `fontconfig` in the existing hosted runner.
- Assert that fontconfig resolves `Noto Sans Devanagari` before render.
- Set explicit SVG/CSS fallback order: Noto Sans Devanagari, Noto Sans, then generic sans-serif.
- Keep Hindi text as complete SVG text nodes; do not split or transform graphemes.
- Rerender the same synthetic 10-second scene; preserve motion, media and black-frame QC; upload frames and MP4.

## Acceptance
1. Font package installs without paid services or external API credentials.
2. Fontconfig confirms Noto Sans Devanagari is available.
3. Hosted render and all QC checks pass.
4. Inspect extracted frames for correctly shaped Hindi glyphs and Latin caption.
5. Record new MP4 SHA-256 and artifact ID. Do not mark GREEN if glyphs remain broken.

## Boundaries
Synthetic demo only. No accepted production video changes, no private lesson content/audio, TTS, paid APIs, secrets, publishing, ROOT Media Engine/Worker or BullRoot changes.
