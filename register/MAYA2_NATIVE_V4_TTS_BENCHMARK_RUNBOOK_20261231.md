# Maya2 Native v4.0 — Voice Generation Benchmark & Runbook
**Register ID:** MAYA2-NATIVE-V4-TTS-RUNBOOK-20261231  
**Status:** **GREEN — verified successful production TTS run**  
**Repository:** `sanskaroot/root-media-cloud`  
**Branch:** `main`  
**Date:** 2026-12-31  
**Locked voice:** `suraj_maya2`  
**Engine:** Maya2 Native v4.0 — Modal app `sanskaroot-maya2-cloner`

---

## 1. Purpose and non-negotiable rules

This document is the canonical repeatable procedure for generating Hindi/Hinglish narration using the existing locked Maya2 voice. Reuse the deployed model, registered reference voice, existing client, and mastering chain.

- Do not retrain, re-create, rename, or re-register the voice for routine TTS.
- Do not use Azure or the old Chatterbox app for new Maya2 narration.
- Do not upload the reference audio to GitHub or expose API keys.
- Do not change the shared `MODAL_VOICE_URL` secret: legacy workflows still use it for Chatterbox. For the Maya2-only workflow, configure the Maya2 endpoint locally in that workflow as proven below.
- Reuse the existing `MODAL_VOICE_API_KEY` GitHub Actions secret. No second URL secret is required for this implementation.
- Never infer success from a queued workflow. Confirm completed/success, inspect logs, QC values, and release assets.
- Keep the full raw reference WAV and transcript in the protected Modal Volume only.

## 2. Locked voice identity and service

- Model: `maya-research/maya2-native`, v4.0.
- Modal app: `sanskaroot-maya2-cloner`.
- Voice ID: `suraj_maya2`.
- Voice registration source on Modal Volume: `sanskaroot-voices:/maya2_ref/ref.wav` and `/maya2_ref/ref.txt`.
- Startup evidence: `[MAYA2-SERVER] Ready! Registered suraj_maya2 from /voices/maya2_ref/ref.wav`.
- Live POST endpoint:
  `https://srjsings--sanskaroot-maya2-cloner-maya2cloner-generate.us-east.modal.run`
- Auth: HTTP header `X-API-Key`, value sourced from GitHub secret `MODAL_VOICE_API_KEY`. Never print the value.
- Existing client: `explainer-engine-v6/voice-clone-modal/clone_client.py`.
- Mastering function: `master_broadcast_voice(raw_wav, out_path, speed=1.0)`.

**Reference transcript caution:** the text in `/maya2_ref/ref.txt` belongs to the original 7.41-second reference WAV. Do not claim that it is a transcript of the separately generated benchmark MP3 `suraj_maya2_v4_matched.mp3`. Keep those two assets and transcripts distinct.

## 3. Root cause of the failed attempt and exact fix

### Failure
The earlier Plant Thoughts workflow returned HTTP 500. GitHub Actions used `MODAL_VOICE_URL`, which pointed to the legacy `sanskaroot-voice-cloner` Chatterbox app, not Maya2. The legacy app attempted to resolve `suraj_maya2.wav` in its Modal Volume and raised:

```text
FileNotFoundError: Voice 'suraj_maya2.wav' not found in Modal Volume 'sanskaroot-voices'
```

At the same time, the Maya2 app showed no corresponding request. This proved the request was routed to the wrong service; the locked Maya2 voice itself was not missing.

### Corrective action
Only `.github/workflows/maya2-plant-thoughts-tts.yml` was changed:
- Set the workflow's `MODAL_VOICE_URL` environment value directly to the Maya2 Live POST endpoint above.
- Kept `MODAL_VOICE_API_KEY: ${{ secrets.MODAL_VOICE_API_KEY }}`.
- Left the shared `MODAL_VOICE_URL` GitHub secret and all legacy workflows untouched.
- No new secret, Azure, model retraining, Modal volume upload, or deployment was needed.

Corrective workflow commit: `1795df5fc29883c68f2ff587468f88ebfcf2ad0d`.

## 4. Proven end-to-end TTS procedure

1. **Prepare final script.** Write the final Hindi/Hinglish narration as UTF-8 text. Check names, pronunciation, punctuation, and factual caveats before synthesis. Keep natural sentence punctuation. The successful Plant Thoughts script contained 927 characters.
2. **Select the exact service.** Use the Maya2 endpoint in Section 2. Do not use the old Chatterbox endpoint. Keep voice ID exactly `suraj_maya2`, language `hi`.
3. **Authenticate securely.** Read `MODAL_VOICE_API_KEY` from GitHub Actions Secrets and send it as `X-API-Key`. Never echo the secret or put it in source control.
4. **Use the existing client.** Import `call_modal_clone` and `master_broadcast_voice` from `explainer-engine-v6/voice-clone-modal/clone_client.py`. Avoid hand-writing a second HTTP client unless diagnosing a specific issue.
5. **Synthesize.** Call `call_modal_clone(url=..., api_key=..., text=script, voice_name="suraj_maya2", language_id="hi", ...)`. The endpoint must return WAV bytes. Validate RIFF/WAV signature and a sensible non-trivial response size before writing the file.
6. **Master once.** Save raw WAV temporarily in the runner workspace and call `master_broadcast_voice(raw_wav, output_mp3, speed=1.0)`. Do not speed the finished audio after mastering. Preserve the locked broadcast EQ/mastering helper rather than duplicating or improvising filters.
7. **Probe output.** Use `ffprobe` to verify duration, MP3 codec, 48,000 Hz sample rate, and mono channel count. For a one-minute target, the successful workflow enforced a 50–80 second acceptance window.
8. **Decode QC.** Run FFmpeg decode to null and require exit code 0. Calculate SHA-256 and byte size from the final MP3.
9. **Write QC manifest.** Record engine, voice ID, language, duration, codec, sample rate, channels, byte size, SHA-256, decode result, and mastering function. Do not write credentials.
10. **Publish to GitHub Release.** Upload the MP3 and QC JSON to the release tag `plant-thoughts-maya2-tts`. Do not rely on temporary Actions artifacts for final delivery.
11. **Verify publication.** Confirm the Release upload step succeeded and both assets are present. Only then report GREEN and share the Release URL.

## 5. Request contract

The Maya2 endpoint's relevant request fields are:
- `text`: complete narration.
- `voice_name`: `suraj_maya2`.
- `language_id`: `hi` for Hindi/Hinglish; `en` for English.
- `normalize`: boolean.
- `pause_ms`: sentence pause setting.

The successful workflow used the shared `clone_client.py` call with `voice_name="suraj_maya2"`, `language_id="hi"`. Extra client parameters may be passed by the helper, but do not assume that Maya2 uses parameters that its server handler does not consume. Keep synthesis settings aligned with the actual server implementation.

## 6. Errors to avoid / troubleshooting

| Symptom | Likely cause | Correct response |
|---|---|---|
| HTTP 500 mentioning `suraj_maya2.wav` missing | Request reached legacy Chatterbox app | Check URL routing; point Maya2-only workflow to Maya2 endpoint |
| Maya2 app has no request logs while another Modal app logs the POST | Wrong endpoint | Compare endpoint host with Section 2 before changing voice assets |
| HTTP 401/403 | Missing/wrong API key or header | Confirm Actions secret name and `X-API-Key` header; never print key |
| HTTP 422 | Request schema or deployed route mismatch | Inspect response body and current server handler; do not blindly redeploy |
| GET `/health` returns 404 | Health route may not exist | Do not treat this alone as proof that POST is broken; test the documented POST route |
| Invalid/short response | Non-WAV response, error body, or failed synthesis | Check HTTP status/body safely, then validate RIFF signature before mastering |
| Output at 192 kHz or stereo | Output format not forced by mastering path | Require `-ar 48000 -ac 1` in the mastering helper/output |
| Whisper sees almost no words / audio goes silent after start | Incorrect FFmpeg end-fade placement | Never use bare `afade=t=out:d=...` without correct start offset; preserve the reverse/fade/reverse end-fade pattern in the locked helper |
| Duration unexpectedly short/long | Wrong script, speed adjustment, or chunking | Check script text and duration; use `speed=1.0` for mastering |
| Workflow says queued/in progress | Runner has not completed | Wait and inspect the actual job steps; never call this success |
| Release upload fails | Tag or permissions issue | Inspect Release step and verify asset listing; don't report publication until confirmed |

Never fix a routing error by uploading a fake `suraj_maya2.wav` to the old Chatterbox volume. Never change the voice ID to `default` to mask a wrong endpoint. Never overwrite the shared URL secret to fix only one workflow.

## 7. Verified production run — Plant Thoughts Hindi TTS

- Workflow: `Maya2 Native v4.0 — Plant Thoughts 1-Minute Hindi TTS`.
- Run ID: `52906412423`, run number 3.
- Run URL: https://github.com/sanskaroot/root-media-cloud/actions/runs/52906412423
- Commit checked out: `1795df5fc29883c68f2ff587468f88ebfcf2ad0d`.
- Status: `completed`; conclusion: `success`.
- Job: `generate`; synthesis/mastering and Release publication steps both completed successfully.
- Voice: `suraj_maya2`; language: Hindi.
- Raw Maya2 WAV: 69.20 seconds, 24 kHz mono.
- Final MP3 duration: **69.105 seconds**.
- Codec: MP3; sample rate: **48,000 Hz**; channels: **1 (mono)**.
- File size: **1,660,076 bytes**.
- Decode QC: **PASS**.
- SHA-256: `e13a4782f27e32e08871882ee9843bc1b59ffc121659fba6863f3e0697a27ef6`.
- Mastering: `clone_client.master_broadcast_voice(speed=1.0)`.
- Release: https://github.com/sanskaroot/root-media-cloud/releases/tag/plant-thoughts-maya2-tts
- Published assets: `plant-thoughts-maya2-hindi-tts.mp3` and `plant-thoughts-maya2-qc.json`.

## 8. Required evidence for future GREEN status

A future TTS run is GREEN only when all of these are true:
- Correct Maya2 endpoint and locked voice ID are evidenced.
- Modal request succeeds and a valid WAV is returned.
- Existing mastering helper completes at speed 1.0.
- Final output passes duration, MP3 codec, 48 kHz, mono, and FFmpeg decode QC.
- SHA-256 and file size are recorded.
- Both MP3 and QC JSON are visible in the intended GitHub Release.
- Workflow conclusion is `success`.

If any check is missing, report PARTIAL or BLOCKED with the exact missing evidence. Do not invent test results.

---

## 9. Related source files

- `explainer-engine-v6/voice-clone-modal/maya2_voice_server.py`
- `explainer-engine-v6/voice-clone-modal/clone_client.py`
- `.github/workflows/maya2-plant-thoughts-tts.yml`
- `register/MASTER_VOICE_CLONE_BENCHMARK_V1.md`

**Canonical rule:** Register first → Implement → Verify → Commit → Report.
