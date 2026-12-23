# Khargosh–Kachhua — Source Footage Edit Plan

**Source Release:** `Khargoshkachua`  
**Expected inventory:** 15 MP4 files.  
**Ordering:** Numeric 16-digit timestamp suffix embedded in each filename, ascending.  
**Preservation:** Originals are downloaded read-only into the ephemeral GitHub Actions runner; no source release asset is overwritten or deleted.

## Exact source order

1. `287538533_1796178543008316.mp4`
2. `61789553_1796178549842685.mp4`
3. `1071537995_1796178555052487.mp4`
4. `11180186_1796178560075205.mp4`
5. `301507484_1796178566001520.mp4`
6. `496345410_1796178571614606.mp4`
7. `239756728_1796178576388853.mp4`
8. `246052563_1796178581954224.mp4`
9. `531892582_1796178588200308.mp4`
10. `191648480_1796178594600152.mp4`
11. `376214077_1796178599738616.mp4`
12. `930867637_1796178605924686.mp4`
13. `595254953_1796178613199458.mp4`
14. `911467177_1796178619879402.mp4`
15. `840092431_1796178626899134.mp4`

## Per-clip treatment
- Probe duration, dimensions, frame rate, video/audio codecs and file size before rendering.
- Keep every clip represented in the final edit. Use up to 4.6 seconds per clip; use the full clip when shorter than 4.6 seconds. Reject any source shorter than 1.5 seconds or without a video stream.
- Center-crop to 9:16 only when needed; preserve the main action area with `object-fit: cover`.
- Apply a subtle 1.04→1.00 camera settle, 0.25–0.35 sec crossfade and one GSAP caption beat per clip.
- Mute source audio in the composition; add separate Hindi narration and low-level original forest ambience.
- Final duration is calculated from actual chosen clip lengths; must remain under 180 seconds for Shorts eligibility.

## Runtime-generated evidence
The builder writes a per-clip `scene_manifest.json` and a measured edit-plan addendum containing actual duration, dimensions, codec, fps, chosen in/out points and scene timing. Workflow QC must confirm all 15 clip IDs are represented and final duration matches the assembled scene timeline within 0.25 sec.

## Known limitation before cloud probe
The GitHub connector exposes Release metadata but not binary video decoding. Actual source dimensions/durations and visual frame inspection must be established by the hosted workflow; do not claim these were inspected before the run.
