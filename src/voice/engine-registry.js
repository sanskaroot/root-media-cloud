export const VOICE_ENGINES=Object.freeze({
 piper:Object.freeze({id:"piper",version:"1.9.0",voice:"hi_IN-rohan-medium",license:"GPL-3.0-or-later",voiceTerms:"IITM IndicTTS EULA; commercial derivative rights with notice and downstream resale/sublicensing restrictions",alignment:"experimental-phoneme-samples",executable:"piper"}),
 mithi:Object.freeze({id:"mithi-tiny",version:"pinned-model-revision-required",voice:"Satvik|Charvi",license:"Apache-2.0",voiceTerms:"model-card attribution/notice; human listening review required",alignment:"not-documented",executable:null}),
 espeak:Object.freeze({id:"espeak-ng",version:"runtime-version-required",voice:"hi",license:"GPL-3.0-or-later",voiceTerms:"verify installed package build",alignment:"not-documented",executable:"espeak-ng"})
});
export function getVoiceEngine(id){const e=VOICE_ENGINES[id];if(!e)throw new Error(`Unknown voice engine: ${id}`);return e;}
