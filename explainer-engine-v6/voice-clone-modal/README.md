# Modal Serverless Voice Cloner (`ChatterboxMultilingualTTS` — Hindi / Hinglish)

अपनी **खुद की आवाज़ के 15–30 second clean sample** को केवल **1 बार** Modal पर upload करके हर अगले वीडियो के लिए अपनी ही आवाज़ में Hindi/Hinglish voiceover generate करने का setup।

> ⚠️ **सुरक्षा नियम:**
> - केवल **अपनी खुद की** (या authorized) आवाज़ का ही sample इस्तेमाल करें।
> - Modal में पहले अपने **$1.00 card-free credit** से Step 1–4 test करें। अगर GPU के लिए card मांगता है और आप `$30/mo` unlock करते हैं, तो **Usage & Billing** में तुरंत **`Spend limit = $0`** और **`Usage limit = $25`** set करें।

---

## Step 1: अपनी आवाज़ का Clean Sample तैयार करें (`my_voice.wav`)
- शांत कमरे में बिना पंखे/AC के शोर के, मोबाइल या माइक के करीब से **20–30 सेकंड** पूरे जोश/storytelling टोन में बोलें।
- उसे WAV में convert करें (16-bit PCM, mono):
  ```bash
  ffmpeg -i recording.m4a -ac 1 -ar 24000 my_voice.wav
  ```

## Step 2: Modal CLI Install & Login (केवल 1 बार)
```bash
pip install modal
modal setup
```

## Step 3: API Secret बनाएं & Voice Sample Upload करें (केवल 1 बार)
अपना एक मजबूत secret password चुनकर Modal Secret बनाएं (ताकि कोई और आपका URL इस्तेमाल न कर सके):
```bash
modal secret create sanskaroot-voice-secret VOICE_CLONE_API_KEY="अपना_मजबूत_पासवर्ड_यहाँ"
```
अपना sample Modal Volume में upload करें:
```bash
modal volume put sanskaroot-voices my_voice.wav /default.wav
```

## Step 4: Quick Test (`T4 GPU`, `$0.000150/sec`)
```bash
cd explainer-engine-v6/voice-clone-modal
modal run modal_voice_clone.py --voice-file my_voice.wav --out cloned_test.wav
```
*(पहली बार model weights `chatterbox-hf-cache` Volume में download होने में ~2–3 मिनट लगेंगे; उसके बाद हर call सिर्फ़ 15–30 सेकंड लेगी और `scaledown_window=30` की वजह से 30 सेकंड बाद GPU अपने-आप बंद हो जाएगा!)*

## Step 5: Permanent API Deploy करें (GitHub Actions से Auto-Call के लिए)
```bash
modal deploy modal_voice_clone.py
```
Deploy पूरा होते ही terminal में आपका **Endpoint URL** (`https://srjsings--sanskaroot-voice-cloner-voicecloner-generate.modal.run` जैसा) दिखेगा।

1. GitHub Repo Settings → **Secrets and variables → Actions** में 2 Secrets जोड़ें:
   - `MODAL_VOICE_URL` = ऊपर मिला Endpoint URL
   - `MODAL_VOICE_API_KEY` = Step 3 में बनाया पासवर्ड
2. अब कहीं से भी test या pipeline run करें:
   ```bash
   python3 clone_client.py \
     --text "मिक्सर छूते ही करंट लगा? पर सूखे डंडे से धक्का देना भी हमेशा काम नहीं आता!" \
     --out final_voice.mp3
   ```

> **प्रो टिप (Hindi/Hinglish High Accuracy):** `ChatterboxMultilingualTTS` में `RCCB`, `20 mA`, `MCB` जैसे English शब्दों को script में देवनागरी में लिखने (`आरसीसीबी`, `बीस मिली-एम्पियर`, `एमसीबी`) से उच्चारण 100% प्राकृतिक भारतीय आवाज़ में आता है!
