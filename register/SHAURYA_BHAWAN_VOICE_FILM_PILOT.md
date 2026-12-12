# Shaurya Bhawan narrated video pilot

## Register-first brief — 2026-12-12

### User intent
Produce a short narrated Hindi Shaurya Bhawan pilot using the user's recorded voice. Follow the proven Black Bear and Elephant Uncle Cloud Runner process: GitHub Actions downloads the original audio from its GitHub Release, verifies it, processes a separate copy, renders original scenes, performs QC, and publishes a temporary workflow artifact. Chat remains text-only.

### Source audio
- Release: `https://github.com/sanskaroot/root-media-cloud/releases/tag/Shaurya`
- Asset: `shaurya.audio.mp3`
- Download URL: `https://github.com/sanskaroot/root-media-cloud/releases/download/Shaurya/shaurya.audio.mp3`
- Size: 6,494,385 bytes
- SHA-256: `384ffb1ff5a24b1ae629c9abd18da1c7e188ecb8028b51fdfd806ac4dd4d5469`
- Original is immutable for this workflow. Never replace/delete it.

### Proven workflow precedent
- PR #7 merged at `9c342057a762283eb0aa2c32e5edd45dec9b4e68`.
- Source recording: `Voice.261204_210908.m4a`, 12m32s.
- Renderer: `scripts/render_black_bear_story.py` (8 original vector scenes; 1280x720, 24fps; FFmpeg/FFprobe; output and QC artifact).
- Reuse the cloud-download, checksum, probe, render, mux, QC and artifact pattern. Do not reuse bear/elephant narration, scene descriptions or fixed time anchors.

### Scope and execution
1. Cloud runner downloads the exact Release asset and checks byte size + SHA-256.
2. Probe source codec, duration, channels, sample rate, peak/loudness and silence boundaries.
3. Create a new processed audio copy only. Apply conservative silence trim, level normalization and gentle cleanup only when measurable and non-destructive; preserve all spoken content. No voice cloning/replacement or paid TTS.
4. Use a Shaurya-specific scene plan with original vector artwork and timing derived from the actual narration. No invented factual details; unsupported claims omitted.
5. Render 1280x720 H.264 with AAC narration, align video to narration, run FFprobe/black-frame/freeze/audio/sync checks.
6. Upload MP4, processed audio, scene assets, timeline and QC report as a short-retention GitHub Actions artifact.

### Acceptance / evidence
- Exact input asset size and SHA verified.
- Original release asset unchanged; processed copy has separate hash.
- Audio duration and before/after loudness/silence metrics recorded.
- MP4 codec, dimensions, frame rate, audio stream and duration verified.
- A/V sync, black/freeze frames and audio QC recorded.
- Artifact ID, size, digest and expiry recorded; download/inspection required before acceptance.

### Security and boundaries
- Feature branch only; no main writes or merge.
- Public repository: no secrets or private credentials.
- Free-first; no paid APIs/services, TTS, deployment, public publishing or release creation.
- Least-privilege workflow permissions; short artifact retention.
- Keep original voice asset intact.

### Status
REGISTERED. Implementation, Actions run and artifact inspection pending.


## Implementation snapshot — 2026-12-12

- Master register and this detailed register were committed before implementation.
- Added `.github/workflows/shaurya-bhawan-voice-pilot.yml`: Cloud Runner downloads the exact `Shaurya/shaurya.audio.mp3` Release asset, checks size (6,494,385 bytes) and SHA-256, probes the source, processes a separate WAV copy using conservative high-pass/low-pass and EBU loudness normalization, renders original scenes, muxes narration, runs FFprobe/black/freeze QC, and uploads an artifact with seven-day retention.
- Added `scripts/render_shaurya_bhawan_pilot.py`: eight original symbolic vector scenes, duration-derived timing, 1280x720/24fps H.264, AAC narration. No bear/elephant copy or fixed anchors; no unverified Shaurya Bhawan facts are asserted.
- Commits: master register `e273d4dd1df264514ee2b911546b2d77e1b000c1`; detailed register `50b0e20e5bc6a2ac273c542487c0f180710982e6`; workflow `5827e382a7acf28c921760dfaec2a1f96bf9a82b`; renderer `a14850310750be98ba7a2d0c65a2ad17b762b262`.
- Original Release asset is read-only to this workflow; processing writes a separate file. No silence is removed, no voice cloning/replacement, no TTS.
- Hosted run and media inspection are pending. No result is claimed for download, audio quality, render, QC or artifact until Actions executes.
- Security: least-privilege `contents: read`, no secrets, paid services, deployment, public publishing or main-branch mutation.
- Status: PARTIAL — implementation present on feature branch; execution and human review pending.
