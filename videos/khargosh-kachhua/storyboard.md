# खरगोश और कछुआ — Cinematic Shorts Storyboard

**Format:** 9:16 vertical · 1080×1920 · 30 fps · target 60–75 sec  
**Source:** Release `Khargoshkachua`, 15 MP4 clips. Source files remain immutable.  
**Edit principle:** Keep all 15 generated clips in numeric source-timestamp order; trim each to its strongest opening 4.6 seconds (or full duration if shorter). The cloud probe report records actual source duration and chosen range.

| Beat | Story / narration cue | On-screen kinetic text | Visual treatment |
|---|---|---|---|
| 01 Hook | कौन जीतेगा—रफ्तार या धैर्य? | **कौन जीतेगा?** | Immediate close-up/punch-in; bold outlined Hindi title; fast whoosh |
| 02 Setup | हरे-भरे जंगल में अनोखी रेस की चुनौती | जंगल की सबसे बड़ी रेस! | Establishing shot; soft parallax foliage |
| 03 Character | खरगोश को अपनी तेज़ रफ्तार पर घमंड था | रफ्तार का घमंड | Rabbit-focused crop; energetic scale settle |
| 04 Challenge | कछुए ने शांत होकर चुनौती स्वीकार की | कछुआ भी तैयार! | Calm push-in; warm highlight |
| 05 Start | और फिर… रेस शुरू हुई! | 3… 2… 1… दौड़ो! | Punch cut; start-line energy |
| 06 Lead | खरगोश बिजली की तरह आगे निकल गया | खरगोश सबसे आगे! | Fast push / short whip-style transition |
| 07 Persistence | कछुआ धीरे-धीरे चलता रहा | धीरे सही… पर लगातार | Slower camera drift; steady typography |
| 08 Overconfidence | खरगोश ने सोचा, जीत तो पक्की है | जीत पक्की? | Brief freeze/hold; playful emphasis |
| 09 Mistake | वह पेड़ की छाँव में आराम करने लगा | बस एक छोटी-सी झपकी… | Gentle ease-out; soft leaf ambience |
| 10 Persistence | कछुआ बिना रुके आगे बढ़ता रहा | कदम-कदम आगे | Forward tracking feel; staggered text |
| 11 Finish nears | मंज़िल अब कछुए के करीब थी | मंज़िल बस पास है! | Rising energy; subtle glow |
| 12 Wake-up | तभी खरगोश की आँख खुली! | अरे! कछुआ कहाँ पहुँच गया? | Quick snap zoom; impact accent |
| 13 Sprint | खरगोश पूरी ताकत से दौड़ा | अब पूरी रफ्तार! | Fast punch-in; controlled motion blur |
| 14 Resolution | लेकिन कछुआ फिनिश लाइन पार कर चुका था | जीत गया कछुआ! | Celebration beat; bright confetti-like particles |
| 15 Moral | लगातार मेहनत और धैर्य ही असली ताकत हैं | **रुकना मत. चलते रहो.** | Calm end-card; Sanskaroot Kids signature |

## Audio direction
- Hindi narration: warm, expressive, child-friendly male voice; clear diction, moderate pace.
- Keep all source clips muted in the final composition; narration is a separate audio track.
- Add low-level original synthesized forest/wind ambience only; no unlicensed music.
- Voice target around -14 LUFS integrated, true peak below -1.5 dBTP.

## Typography / motion
- Noto Sans Devanagari, whole Unicode strings (never split graphemes).
- Main hook 88–112 px; captions 54–68 px; minimum 1.2 sec readable hold.
- Bright saffron/yellow + leaf green + ivory over a darkened lower/upper vignette; text uses stroke/shadow, not opaque text panels.
- GSAP paused timeline registered in `window.__timelines`; deterministic timing, no wall-clock/random loops.
- HyperFrames renders the composition; FFmpeg performs final audio mix, encode and QC.
- No Blender/full-frame 3D render. Three.js is intentionally omitted unless source inspection proves a 3D explanatory shot is necessary; this fable benefits more from preserving the generated animal footage and restrained 2.5D camera/typography motion.
