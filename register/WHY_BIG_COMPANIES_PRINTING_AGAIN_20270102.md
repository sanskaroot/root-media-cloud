# Why Are Big Companies Printing Everything Again? — Production Register

**Video source:** https://youtube.com/shorts/kn2DN16uOys
**Video ID:** `kn2DN16uOys`
**Production batch:** `why-companies-printing-again`
**Date:** 2027-01-02
**Status:** M1 GREEN; M2 GREEN (Maya2 TTS MP3 and QC published); M3 SD Turbo batch implementation in progress.

## Locked production pipeline
1. Hindi narration using the already-deployed Modal Maya2 Native v4.0 endpoint and locked `suraj_maya2` voice.
2. SD Turbo image batches only (do not substitute another image model).
3. HyperFrames + GSAP + Three.js motion assembly; no slideshow/PPT renderer.
4. FFmpeg final render and full decode/QC.
5. Publish final deliverables to a GitHub Release.

## TTS execution contract
- Reuse `explainer-engine-v6/voice-clone-modal/clone_client.py`.
- Endpoint: `https://srjsings--sanskaroot-maya2-cloner-maya2cloner-generate.us-east.modal.run`.
- Authentication: existing GitHub secret `MODAL_VOICE_API_KEY` in `X-API-Key`; never print or commit the secret.
- Locked voice: `suraj_maya2`; language: `hi`.
- Master with `master_broadcast_voice(..., speed=1.0)`.
- Output: MP3, 48 kHz, mono, 192 kbps; verify duration, codec, channels, full FFmpeg decode and SHA-256.
- Release tag: `why-companies-printing-again-maya2-tts`.
- No Azure, no Chatterbox/LoRA fallback, no new credentials, no voice re-registration, no paid Modal Model API.

## Approved narration script — TTS batch 1

सोचिए...

जिस दुनिया ने हमें सिखाया कि भविष्य डिजिटल है...
आज वही दुनिया अपने सबसे जरूरी डेटा का प्रिंटआउट क्यों निकाल रही है?

दुनिया भर में साइबर हमलों और डिजिटल सिस्टम की परेशानियों ने एक बड़ा सवाल खड़ा कर दिया है।

अगर आपका बैंकिंग सिस्टम बंद हो जाए...
आपका क्लाउड अकाउंट खुलना बंद हो जाए...
और आपके जरूरी डिजिटल दस्तावेज़ अचानक आपके हाथ से निकल जाएँ...
तो आपके पास क्या बचेगा?

हाल ही में Xerox के शेयर में जबरदस्त उछाल देखने को मिला।

लेकिन असली कहानी सिर्फ एक कंपनी के शेयर की नहीं है।

असली कहानी है उस भरोसे की, जो हमने डिजिटल सिस्टम पर कर लिया है।

बांग्लादेश में कई बैंकों की ऑनलाइन सेवाएँ प्रभावित हुईं।
पुर्तगाल में बड़े बैंक की डिजिटल सेवाओं पर साइबर हमले का असर पड़ा।
फ्रांस में बड़े वित्तीय साइबर हमले की आशंका सामने आई।
और भारत में भी बैंकिंग साइबर फ्रॉड के मामले सामने आते रहे हैं।

अब एक मिनट रुककर अपने बारे में सोचिए।

आपका बैंक स्टेटमेंट...
आपकी प्रॉपर्टी के कागज़...
आपके इंश्योरेंस के दस्तावेज़...
आपके जरूरी पहचान और वित्तीय रिकॉर्ड...

क्या इन सबकी सुरक्षित कॉपी आपके पास है?

याद रखिए...

डिजिटल सुविधा जरूरी है।
लेकिन डिजिटल सिस्टम पर निर्भरता के साथ जोखिम भी आता है।

अपने महत्वपूर्ण दस्तावेज़ों की सुरक्षित प्रिंट कॉपी रखिए।
साथ ही उनका सुरक्षित डिजिटल बैकअप भी बनाकर रखिए।

क्योंकि असली समझदारी सिर्फ डेटा सेव करने में नहीं...
बल्कि मुश्किल वक्त में उस डेटा तक पहुँच बनाए रखने में है।

डिजिटल रहिए, लेकिन पूरी तरह डिजिटल सिस्टम के भरोसे मत रहिए।

## Milestone evidence ledger

| Milestone | Acceptance evidence | Status |
|---|---|---|
| M1 — Script | Script recorded above | READY |
| M2 — Maya2 TTS | Run 53183713141 success; MP3/QC published to Release; SHA-256 recorded in report | GREEN |
| M3 — SD Turbo | Expanded 36 script-mapped visual beats; CPU batch run and PNG Release evidence pending | IN PROGRESS |
| M4 — Motion | HyperFrames/GSAP/Three.js build and render evidence | PENDING |
| M5 — Final | FFprobe + full FFmpeg decode + SHA-256 + Release asset | PENDING |

## Prior verified reusable evidence
The canonical Maya2 runbook is `register/MAYA2_NATIVE_V4_TTS_BENCHMARK_RUNBOOK_20261231.md`.
Previously verified run: https://github.com/sanskaroot/root-media-cloud/actions/runs/52906412423
Previously verified output: 69.105s, MP3, 48 kHz mono, FFmpeg decode PASS.
This is historical evidence for the engine only, not evidence that this video's TTS has completed.

**Canonical sequence:** Register first → Implement → Verify → Commit → Report.


## M3 visual coverage correction — 36 visual beats
The first 8-image batch was only a hero-frame pilot and is not accepted as full-script visual coverage. The SD Turbo batch was expanded in commit `d20a69622d5c3b5f1452f9dacf63e22ba3bc813b` to 36 individually prompted visual beats, covering:
- Digital future, digital promise, global data, printout revival and corporate printing.
- Cyberattack, banking system disruption, inaccessible banking/cloud accounts and unavailable documents.
- Xerox/printing industry, market chart and digital trust/dependence.
- Bangladesh, Portugal, France and India financial-system establishing visuals plus global cyber risk.
- Personal reflection, bank statement, property papers, insurance, identity and financial records.
- Digital convenience, hidden dependency, invisible risk, paper archive and secure physical document protection.
- Encrypted digital backup, dual-layer resilience, emergency access and final balanced digital/paper message.

**Visual coverage rule:** one image per distinct visual beat or meaningful visualizable object/concept, not one image per sentence and not a fixed 8-image cap. A storyboard pass must map every narration line to one or more visual beats before motion assembly. SD Turbo remains the required image model; no substitution. The 36 images are a first complete visual-coverage batch, not a claim that every spoken word needs a separate image.
