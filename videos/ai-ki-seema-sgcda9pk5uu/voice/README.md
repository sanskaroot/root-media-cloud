# Voice Recording Intake — AI की सीमा

- Record only the approved original narration in `../script.md`; do not read the source transcript.
- No new paid TTS, Azure, voice-clone training, or new credentials are authorized.
- Preferred ingest: user's already-approved existing narration/voice route.
- Target format: WAV, PCM 16-bit, 48 kHz, mono; no music mixed into the voice file.
- Keep natural Hindi pacing; leave short pauses at scene boundaries.
- File target: `voice/narration-hi.wav`.
- After recording, verify full decode, duration, sample rate, channel count and SHA-256; then register the exact values in the per-video manifest and central library.
- Do not render final video until the narration file and all required visual assets are present and verified.
