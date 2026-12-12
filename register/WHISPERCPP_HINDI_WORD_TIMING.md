# Batch 2 — Hindi transcription and word-level timing

## Scope and current contract
This batch adds a small, deterministic adapter for token-timed output from whisper.cpp. It preserves Devanagari text exactly, normalizes word/token intervals to seconds, and writes SRT and WebVTT. It does not synthesize speech or create/commit voice assets.

## CPU CLI integration
The hosted preflight builds whisper.cpp from pinned upstream commit `1cffd26ecde93c58913779ba22f66c90afc60ebd` with CUDA disabled. It verifies `--language`, `--output-json-full`, `--output-words`, and `--no-gpu` are present in the CLI help. Use Hindi explicitly (`-l hi`), CPU only (`-ng`), one inference thread (`-t 1`), and request JSON/word output (`-ojf -owts`) when processing a rights-cleared 16-bit WAV.

Upstream CLI documentation: https://github.com/ggml-org/whisper.cpp/blob/1cffd26ecde93c58913779ba22f66c90afc60ebd/examples/cli/README.md
Upstream repository license: MIT. Model weights are separate artifacts; this batch does not download or redistribute weights. Model provenance/license must be checked separately before selecting a model.

## Adapter
`transcription/word_timing.py` accepts a whisper.cpp JSON `transcription` or `segments` array containing token text and timestamps. It emits schema version 1.0.0 with Hindi language marker and timed text units. SRT/VTT writers use UTF-8 and preserve Hindi glyphs and matras.

## Verification boundaries
- Unit tests validate Unicode preservation, timestamp serialization, numeric seconds, invalid intervals, empty results and long durations.
- CI compiles the pinned CPU CLI and checks supported flags.
- **Not yet verified:** Hindi speech recognition quality, actual model inference, word alignment accuracy, matra/pronunciation accuracy, and performance on Suraj Voice WAV. No licensed Hindi speech fixture is currently registered; silence/tone must never be presented as a Hindi ASR test.
- Production use remains gated on a user-provided/approved rights-cleared Hindi WAV and a separately verified multilingual model.

 
## Real Hindi ASR acceptance — REGISTERED / INPUT BLOCKED — 2026-12-12
- CPU build and deterministic parser/serializer tests are already hosted-PASS; do not duplicate model downloads or claim speech quality from synthetic tones/silence.
- A real inference acceptance requires a short rights-cleared Hindi speech WAV, a manually verified Devanagari reference transcript, and explicit approval to process that audio in a disposable GitHub-hosted runner.
- Before inference, pin a multilingual model artifact to an immutable revision and SHA-256; review the upstream model-card/license and record its size. Do not download the 488 MB small model or any other weights until the user approves the hosted download/runtime cost and audio fixture.
- On approval: CPU only, one worker/thread, Hindi forced language, word timestamps; compare WER/CER plus word-boundary timing tolerance against the human transcript, record wall time/peak RAM/model size/output hash, and delete/expire only the temporary test artifact under its retention policy.
- No private Suraj Voice file in CI unless specifically supplied and authorized; no TTS, publishing, or production captions.
- **BLOCKER:** no rights-cleared Hindi WAV/reference transcript is currently supplied or approved. Existing parser/build work remains PASS; real Hindi ASR acceptance cannot honestly be marked complete.
