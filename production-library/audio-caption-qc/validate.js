"use strict";
const crypto=require("node:crypto");
function fail(m){throw new Error("BATCH6_QC: "+m);}
const SHA=/^[a-f0-9]{64}$/;
function validateMix(m){
 if(!m||m.schema_version!=="1.0"||!Array.isArray(m.tracks)||m.tracks.length<2||m.tracks.length>16)fail("invalid mix manifest");
 const ids=new Set(),roles=new Set();
 for(const t of m.tracks){
  if(!t||typeof t.id!=="string"||!/^[a-z][a-z0-9_-]{1,40}$/.test(t.id)||ids.has(t.id))fail("invalid or duplicate track id");
  ids.add(t.id);
  if(!["narration_proxy","music_proxy","sfx_proxy"].includes(t.role))fail("unsupported track role");
  roles.add(t.role);
  if(!SHA.test(t.sha256||""))fail("track SHA-256 required");
  if(!["synthetic","original","approved","public-domain"].includes(t.rights_status))fail("track rights not cleared");
  if(!Number.isFinite(t.gain_db)||t.gain_db < -60||t.gain_db>6)fail("track gain out of bounds");
  if(!Number.isFinite(t.start_seconds)||t.start_seconds<0||!Number.isFinite(t.end_seconds)||t.end_seconds<=t.start_seconds)fail("invalid track timing");
  if(t.end_seconds>180)fail("track exceeds 180 second timeline");
 }
 if(!roles.has("narration_proxy")||!roles.has("music_proxy"))fail("narration and music tracks required");
 return {valid:true,track_count:m.tracks.length,roles:[...roles].sort()};
}
function validateCaptions(c){
 if(!c||c.schema_version!=="1.0"||c.duration_seconds!==180||!Array.isArray(c.cues)||c.cues.length<3||c.cues.length>600)fail("invalid caption manifest");
 let end=0;
 for(let i=0;i<c.cues.length;i++){
  const q=c.cues[i];
  if(!q||typeof q.text!=="string"||!q.text.trim()||q.text.length>72)fail("caption text missing or too long");
  if(!Number.isFinite(q.start_seconds)||!Number.isFinite(q.end_seconds)||q.start_seconds<0||q.end_seconds<=q.start_seconds||q.end_seconds>180)fail("caption timing out of bounds");
  if(q.start_seconds<end)fail("caption cues overlap or are unordered");
  if(q.end_seconds-q.start_seconds<0.6||q.end_seconds-q.start_seconds>8)fail("caption duration outside readable range");
  if(!Number.isFinite(q.safe_bottom_px)||q.safe_bottom_px<80||q.safe_bottom_px>180)fail("caption outside safe-area policy");
  if(!/[\u0900-\u097F]/u.test(q.text))fail("Hindi caption text required");
  end=q.end_seconds;
 }
 return {valid:true,cue_count:c.cues.length,language:"hi",last_end_seconds:end};
}
function validateRelease(q){
 if(!q||q.schema_version!=="1.0"||q.duration_seconds!==180||q.width!==1280||q.height!==720||q.fps!==30)fail("output profile/duration mismatch");
 const required=["video_stream","audio_stream","h264","aac","av_sync","integrated_loudness","true_peak","no_clipping","no_black_frames","no_frozen_frames","captions_timed","captions_safe_area","captions_readable","approvals_current","inputs_unchanged","sha256_valid"];
 for(const k of required)if(q.checks?.[k]!==true)fail("release blocked: "+k+" did not pass");
 if(!SHA.test(q.output_sha256||""))fail("output SHA-256 missing");
 if(!Number.isFinite(q.integrated_lufs)||q.integrated_lufs < -24||q.integrated_lufs > -14)fail("integrated loudness outside -24 to -14 LUFS");
 if(!Number.isFinite(q.true_peak_dbtp)||q.true_peak_dbtp > -1)fail("true peak exceeds -1 dBTP");
 if(!Number.isFinite(q.av_sync_ms)||Math.abs(q.av_sync_ms)>80)fail("A/V sync exceeds 80ms");
 return {released:true,checks:required.length,output_sha256:q.output_sha256};
}
function manifestHash(value){const copy={...value};delete copy.manifest_sha256;return crypto.createHash("sha256").update(JSON.stringify(copy)).digest("hex");}
module.exports={validateMix,validateCaptions,validateRelease,manifestHash};
