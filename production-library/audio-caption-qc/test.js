"use strict";
const assert=require("node:assert/strict");
const {validateMix,validateCaptions,validateRelease}=require("./validate");
const sha="a".repeat(64);
const mix={schema_version:"1.0",tracks:[
{id:"voice_proxy",role:"narration_proxy",sha256:sha,rights_status:"synthetic",gain_db:-6,start_seconds:0,end_seconds:180},
{id:"music_bed",role:"music_proxy",sha256:sha,rights_status:"synthetic",gain_db:-22,start_seconds:0,end_seconds:180},
{id:"bird_sfx",role:"sfx_proxy",sha256:sha,rights_status:"synthetic",gain_db:-28,start_seconds:24,end_seconds:30}]};
const captions={schema_version:"1.0",duration_seconds:180,cues:[
{text:"नमस्ते बच्चों, आज हम सीखेंगे।",start_seconds:0,end_seconds:3,safe_bottom_px:112},
{text:"ध्यान से देखो और समझो।",start_seconds:4,end_seconds:7,safe_bottom_px:112},
{text:"सीख को जीवन में अपनाएँ।",start_seconds:8,end_seconds:11,safe_bottom_px:112}]};
const checks=Object.fromEntries(["video_stream","audio_stream","h264","aac","av_sync","integrated_loudness","true_peak","no_clipping","no_black_frames","no_frozen_frames","captions_timed","captions_safe_area","captions_readable","approvals_current","inputs_unchanged","sha256_valid"].map(k=>[k,true]));
const release={schema_version:"1.0",duration_seconds:180,width:1280,height:720,fps:30,checks,integrated_lufs:-18,true_peak_dbtp:-2,av_sync_ms:12,output_sha256:sha};
let passed=0;function test(n,f){f();passed++;console.log("PASS "+n);}
test("valid deterministic audio mix accepted",()=>assert.equal(validateMix(mix).valid,true));
test("duplicate track IDs rejected",()=>assert.throws(()=>validateMix({...mix,tracks:[...mix.tracks,mix.tracks[0]]}),/duplicate/));
test("missing track hash rejected",()=>assert.throws(()=>validateMix({...mix,tracks:[{...mix.tracks[0],sha256:"bad"},mix.tracks[1]]}),/SHA-256/));
test("uncleared music rights rejected",()=>assert.throws(()=>validateMix({...mix,tracks:[mix.tracks[0],{...mix.tracks[1],rights_status:"unknown"}]}),/rights/));
test("track gain above ceiling rejected",()=>assert.throws(()=>validateMix({...mix,tracks:[{...mix.tracks[0],gain_db:7},mix.tracks[1]]}),/gain/));
test("track beyond film duration rejected",()=>assert.throws(()=>validateMix({...mix,tracks:[{...mix.tracks[0],end_seconds:181},mix.tracks[1]]}),/timeline/));
test("valid Hindi caption cues accepted",()=>assert.equal(validateCaptions(captions).valid,true));
test("overlapping captions rejected",()=>assert.throws(()=>validateCaptions({...captions,cues:[captions.cues[0],{...captions.cues[1],start_seconds:2},captions.cues[2]]}),/overlap/));
test("non-Hindi caption rejected",()=>assert.throws(()=>validateCaptions({...captions,cues:[{...captions.cues[0],text:"Hello world"},...captions.cues.slice(1)]}),/Hindi/));
test("caption too long rejected",()=>assert.throws(()=>validateCaptions({...captions,cues:[{...captions.cues[0],text:"क".repeat(73)},...captions.cues.slice(1)]}),/too long/));
test("caption safe-area violation rejected",()=>assert.throws(()=>validateCaptions({...captions,cues:[{...captions.cues[0],safe_bottom_px:20},...captions.cues.slice(1)]}),/safe-area/));
test("caption duration too short rejected",()=>assert.throws(()=>validateCaptions({...captions,cues:[{...captions.cues[0],end_seconds:0.2},...captions.cues.slice(1)]}),/readable range/));
test("valid release report passes all mandatory gates",()=>assert.equal(validateRelease(release).released,true));
test("release blocked when frozen-frame scan missing",()=>assert.throws(()=>validateRelease({...release,checks:{...checks,no_frozen_frames:false}}),/no_frozen_frames/));
test("release blocked on stale approvals",()=>assert.throws(()=>validateRelease({...release,checks:{...checks,approvals_current:false}}),/approvals_current/));
test("release blocked on A/V drift",()=>assert.throws(()=>validateRelease({...release,av_sync_ms:120}),/A\/V sync/));
test("release blocked on excessive true peak",()=>assert.throws(()=>validateRelease({...release,true_peak_dbtp:-0.2}),/true peak/));
test("release blocked on loudness outside target",()=>assert.throws(()=>validateRelease({...release,integrated_lufs:-9}),/loudness/));
test("release blocked on missing output hash",()=>assert.throws(()=>validateRelease({...release,output_sha256:"bad"}),/SHA-256/));
console.log(passed+"/19 tests passed");
