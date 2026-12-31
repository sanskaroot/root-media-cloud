# Maya2 Native v4.0 — Master Hindi TTS Register

Date: 2026-12-31
Repository: sanskaroot/root-media-cloud
Canonical workflow: .github/workflows/maya2-plant-thoughts-tts.yml
Voice client: explainer-engine-v6/voice-clone-modal/clone_client.py
Provider: existing deployed Modal serverless endpoint (not Azure).

## 1. Purpose and locked identity
Future agents must read this register, inspect the workflow and client, then reuse the verified voice identity and mastering chain. Do not retrain, change provider, or substitute another voice unless the owner explicitly requests it.
Locked profile: Maya2 Native v4.0; voice suraj_maya2; language hi.

## 2. Successful production evidence
- Workflow run 52906412423: https://github.com/sanskaroot/root-media-cloud/actions/runs/52906412423
- Job generate: completed / success.
- Release: plant-thoughts-maya2-tts
- MP3: plant-thoughts-maya2-hindi-tts.mp3
- QC JSON: plant-thoughts-maya2-qc.json
- MP3 size: 1,660,076 bytes; duration 69.105 seconds.
- Codec MP3; 48,000 Hz; mono; full decode QC PASS.
- SHA-256: e13a4782f27e32e08871882ee9843bc1b59ffc121659fba6863f3e0697a27ef6
- Mastering: master_broadcast_voice(..., speed=1.0).
- Release URL: https://github.com/sanskaroot/root-media-cloud/releases/tag/plant-thoughts-maya2-tts

## 3. Canonical TTS procedure
1. Start from the owner's final approved Hindi script. Save UTF-8; preserve Devanagari punctuation and paragraph breaks.
2. Read the current workflow and clone_client.py before making changes.
3. Use the existing deployed Modal endpoint configured by MODAL_VOICE_URL.
4. Read MODAL_VOICE_API_KEY only from GitHub Actions Secrets. Never echo, print, commit, or expose it.
5. Reuse call_modal_clone from explainer-engine-v6/voice-clone-modal/clone_client.py.
6. Use the proven parameters: voice_name=suraj_maya2; language_id=hi; exaggeration=0.45; cfg_weight=0.55; temperature=0.65; seed=42.
7. Validate response is WAV/RIFF and at least 10,000 bytes. Fail closed if invalid.
8. Save raw WAV only as an intermediate unless the owner separately requests it.
9. Master with master_broadcast_voice(raw_wav, mp3_path, speed=1.0). This reuses the existing broadcast EQ, noise reduction, gate, compression, loudness and fade chain.
10. FFprobe the MP3. For this demonstrated one-minute format, require 50–80 seconds, MP3 codec, 48 kHz and mono.
11. Full-decode test with FFmpeg to null output; non-zero exit is failure.
12. Compute SHA-256 and write QC JSON with engine, voice ID, language, duration, codec, sample rate, channels, size, digest, decode status and mastering method.
13. Publish MP3 and QC JSON to the exact intended GitHub Release. Do not treat an Actions artifact as the final production delivery.
14. Re-fetch Release metadata and verify assets; record run ID, Release URL, sizes, duration and SHA in registers.

## 4. Do not use generic CLI defaults
The helper CLI defaults differ from the proven production profile. Do not blindly invoke the CLI with defaults. The verified workflow explicitly sets suraj_maya2, Hindi, the parameter values above, and speed=1.0. Treat these as locked benchmark settings until owner approval.

## 5. Security and cost
- Existing Modal endpoint only; no Azure.
- Existing GitHub secret only; no new credentials.
- Never print API key or sensitive headers.
- GitHub Actions performs cloud generation; no local laptop rendering required.
- No paid provider or billing commitment without owner approval.
- No retraining or voice-profile drift without explicit approval.

## 6. Mistakes and corrections
1. Generic CLI defaults can select a generic voice and different speed. Correction: use the registered workflow parameters and speed=1.0.
2. Switching voice or retraining breaks continuity. Correction: lock suraj_maya2.
3. Speeding up or trimming narration to fit visuals harms fidelity. Correction: preserve speed=1.0 and extend visuals in the video stage.
4. Trusting endpoint response without validation is unsafe. Correction: validate RIFF, size, codec, sample rate, channels, duration and full decode.
5. Publishing only an Actions artifact is not the Release delivery path. Correction: publish MP3 and QC JSON to GitHub Release.
6. Printing secrets leaks credentials. Correction: use GitHub Actions Secrets only and log non-sensitive QC.
7. Silently changing provider/model to work around a failure breaks the benchmark. Correction: diagnose endpoint root cause; do not switch without owner approval.

## 7. Re-voice integration
For replacing existing video audio, follow register/ANTIGRAVITY_VIDEO_MAYA2_REVOICE_20261231.md. Download exact video Release asset and exact Maya2 MP3 Release asset. Map only source video and new narration. Never map old source audio. Do not trim or speed up narration. Loop/extend visuals to narration duration and run full output QC.

## 8. Required report
Report GREEN/PARTIAL/BLOCKED with script identity, workflow run URL/ID, voice profile and speed, output duration/codec/sample rate/channels/size, SHA-256, decode QC, Release tag/assets/URL, security/cost boundaries and blockers.

## 9. Invariant
Approved script → existing Modal Maya2 endpoint → locked suraj_maya2 profile → existing broadcast mastering at speed 1.0 → FFprobe + full decode QC → GitHub Release → read-back verification → register update.

## Cross-workflow benchmark and re-use confirmation — 2026-12-31
- **TTS implementation commit:** workflow `.github/workflows/maya2-plant-thoughts-tts.yml` was used for run `52906412423`; locked voice call is `call_modal_clone(... voice_name="suraj_maya2", language_id="hi", exaggeration=0.45, cfg_weight=0.55, temperature=0.65, seed=42)`.
- **Mastering contract:** `master_broadcast_voice(raw_wav, mp3_path, speed=1.0)`; preserve full narration, do not time-stretch or trim.
- **Output provenance:** Release `plant-thoughts-maya2-tts`, asset `plant-thoughts-maya2-hindi-tts.mp3`, 69.105 seconds, 48 kHz mono, 1,660,076 bytes, SHA-256 `e13a4782f27e32e08871882ee9843bc1b59ffc121659fba6863f3e0697a27ef6`, full decode PASS.
- **Downstream integration:** this exact MP3 was consumed by `.github/workflows/antigravity-maya2-revoice.yml` run `52924995759`; it was not regenerated or substituted during re-voice.
- **Downstream register:** `register/ANTIGRAVITY_VIDEO_MAYA2_REVOICE_20261231.md`.
- **Agent guardrail:** when repeating this task with a new script, change only script content and intentional metadata. Keep endpoint, voice identity, language, synthesis parameters, mastering chain and QC unless owner approves a benchmark change.
- **Status:** GREEN — prior successful TTS benchmark and exact downstream consumption independently recorded.
