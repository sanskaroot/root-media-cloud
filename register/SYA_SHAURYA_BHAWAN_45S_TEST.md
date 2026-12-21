# SYA First Vertical Slice — Shaurya Bhawan (45 seconds)

**Register-first brief — 2026-12-21**  
**Repository:** `sanskaroot/root-media-cloud`  
**Job ID:** `sya-shaurya-bhawan-45s-01`  
**Status:** TOPIC SELECTED / AUTO-BUILD AUTHORIZED / FINAL VIDEO APPROVAL REQUIRED

## 1. Topic and target
- Topic: **Shaurya Bhawan — Indian Army's new headquarters**
- Language: Hindi
- Target duration: 45 seconds (acceptable 30–60 seconds)
- Frame: 1280×720, 24fps, H.264/AAC, CPU-only, one worker.
- Publishing: YouTube **Private only** after final QC and human approval.
- Creative direction: concise Hindi mini-documentary, premium 2D motion graphics, factual and respectful.

## 2. Existing user-owned narration constraint
- Preferred source: GitHub Release `Shaurya`, asset `shaurya.audio.mp3`.
- Exact source size: 6,494,385 bytes.
- SHA-256: `384ffb1ff5a24b1ae629c9abd18da1c7e188ecb8028b51fdfd806ac4dd4d5469`.
- Full source duration previously verified: 268.458667 seconds.
- Preserve the original release asset byte-for-byte. Any trim, denoise, normalize or excerpt must be a separate derived file with its own SHA-256.
- The first 45-second selection must be based on actual Hindi transcript and complete sentence boundaries; never hard-cut at 45.000s if it cuts a word/sentence. If no coherent 30–60s excerpt exists, stop and request a new narration decision rather than silently replacing the voice.
- The old Bear–Elephant recording and its assets are out of scope and must not be touched.
- Piper/edge-tts adapter remains available for a future topic where no user narration is supplied; do not replace the selected Shaurya voice in this test.

## 3. Research facts (approved source set for draft)
Use only facts confirmed by the Indian Army's 1 Dec 2026 announcement as relayed in PTI reporting:
- Dedicated to the Indian Army by COAS General Dhiraj Seth on 1 December 2026.
- Eight-storey complex spread across 40 acres, near Manekshaw Centre in Delhi Cantonment.
- Interconnected East and West Wings around a central circular structure inspired by the Ashoka Chakra.
- Smart and GRIHA-compliant green building; energy efficiency, renewable energy, rainwater harvesting and modern waste/sewage management.
- Office space for approximately 5,500 personnel; multiple directorates brought under one roof.
- Avoid unsupported operational/security details, exact architectural reconstruction, invented building interiors, costs, or claims about military capability.

Sources:
- Indian Army announcement quoted by PTI/The Tribune: https://www.tribuneindia.com/news/shaurya-bhawan-indian-armys-new-40-acre-headquarters-dedicated-to-the-force/
- ThePrint PTI report: https://theprint.in/india/shaurya-bhawan-new-sprawling-complex-of-army-hq-dedicated-to-the-force/3115728/

## 4. Draft 45-second outline (not yet approved)
| Time | Story beat | Visual treatment |
|---|---|---|
| 0–5s | Hook: Indian Army headquarters enters a new chapter | Fast map-to-title reveal; moving gold line; kinetic Hindi title |
| 5–12s | Shaurya Bhawan dedicated on 1 Dec 2026 | Date lockup; original symbolic building silhouette; no real-building claim |
| 12–20s | 40 acres, eight storeys, Delhi Cantonment | Animated 40-acre footprint motif and eight-layer stack; camera push |
| 20–29s | East and West Wings around Ashoka-Chakra-inspired centre | Two 2D wings animate inward around a circular radial motif |
| 29–37s | Green, smart, future-ready design | Energy, rainwater and green-building icons animate with concise labels |
| 37–45s | Approx. 5,500 personnel; directorates under one roof | Network nodes converge into one hub; strong patriotic close |

## 5. Visual and audio implementation
- Use original SVG/vector assets and HyperFrames + GSAP for visible 2D movement; FFmpeg for finishing, audio mux and QC.
- AI-generated stills may be smoke-tested only in private-test mode. Pollinations wordmark and commercial model rights are unresolved, so those images are not approved for the uploaded master. The default master uses original vector visuals until image rights are resolved.
- No Blender, no heavy 3D, no paid image/TTS API.
- Use the selected original user narration, transcript-driven timing and sentence-safe excerpt. Piper/edge-tts are not substituted in this job.
- Human review gates: approve narration excerpt/transcript, script/story outline, and visual plan before final render/upload.

## 6. Execution gates
1. Download exact source asset and verify size/SHA.
2. Run the existing registered Hindi transcription/word-timing lane; choose a coherent 30–60 second sentence-safe excerpt.
3. Prepare the Hindi script/caption draft against the actual transcript; verify every factual claim against the source set.
4. Obtain human approval for script/outline and visual plan.
5. Render CPU-only 2D motion video; no still-image slideshow.
6. FFprobe QC: duration, 1280×720, 24fps, H.264/AAC, audio presence, A/V sync, black/freeze scan, loudness/peak, output SHA-256.
7. Obtain final video approval.
8. Reuse existing idempotent uploader with `privacyStatus=private`; verify returned YouTube video ID and processing status. Never public/unlisted.

## 7. Current blockers
- Need an actual Hindi transcript/word-timing run to select the right 30–60 second excerpt; do not guess the voice segment.
- Outline and visual plan are drafts, not user-approved.
- Live OmniRoute generation cannot use the local `127.0.0.1:20128` address from GitHub-hosted Actions; no unapproved tunnel is permitted.
- AI image rights/watermark are unresolved; use original vectors in the master.
- YouTube OAuth secret presence cannot be inspected through the connected GitHub API.
- The GitHub connector does not expose workflow_dispatch; the hosted job must be launched from GitHub Actions UI.

**Acceptance status:** NOT RUN. This file registers the first topic and gates; it does not claim a rendered or uploaded video.


## User authorization update — render autonomy and final-video gate — 2026-12-21

**Supersedes any earlier intermediate human-approval gates for this SYA job.**
- Automation is authorized to perform research, transcript analysis, script preparation, visual generation, asset assembly, rendering, internal iterations, technical QC, and re-rendering without asking the user for per-step permission.
- Do not pause for approval of the outline, script, stills, visual plan, or render start. Keep internal checkpoints and fail-closed safety checks, but they are not user approval gates.
- After the complete final video has been rendered and passed automated QC, present the finished video and QC report to the user for the **single creative/final-video approval**.
- Only after that approval may the system upload to YouTube. Upload visibility is hard-locked to **Private**; never Public or Unlisted. No scheduled/public publishing.
- If automated QC fails, continue bounded automatic repair/re-render cycles; stop and report only if a real blocker prevents safe completion (e.g. source audio cannot be fetched/verified, no sentence-safe excerpt, unavailable renderer/dependency, or required credential missing for upload). Never silently replace the user's narration.
- Preserve original Shaurya audio byte-for-byte and keep the Bear–Elephant source untouched. Render remains CPU-only 2D, 1280x720/24fps for this SYA v1 job; no Blender/heavy 3D, paid service, new credentials, tunnels, or private RME modifications.

**Approval model:** AUTO_BUILD_AND_RENDER=true; AUTO_INTERNAL_QC_AND_RETRY=true; USER_FINAL_VIDEO_APPROVAL_REQUIRED=true; YOUTUBE_UPLOAD_APPROVAL_REQUIRED=true; YOUTUBE_VISIBILITY=private.
