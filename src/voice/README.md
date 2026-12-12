# Voice engine adapters

- `audio-qc.js` parses PCM16 mono WAV and records duration, sample rate/count, SHA-256, peak/RMS, silence and clipping.
- `phoneme-to-word-align.js` maps Piper phoneme sample counts to original Hindi whitespace-delimited words; it fails closed if word separators/counts do not match.
- `engines/piper.js` uses Piper 1.9.0 Python API with in-memory ONNX alignment patching. The model file is never modified. If the selected voice lacks alignment output, timing remains pending.
- `engines/mithi-v1-flash.js` uses a pinned Apache-2.0 Mithi model bundle and one-thread CPU helper. No model download occurs inside the adapter; caller supplies a verified file manifest.
- `engines/espeak-ng.js` is a lightweight Hindi baseline. It does not provide word timings.
- The engine registry is explicit; no engine is silently selected. Engine license status and human voice-selection status are separate.
