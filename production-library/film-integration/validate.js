"use strict";
const crypto=require("node:crypto");
const SHA=/^[a-f0-9]{64}$/;
function fail(message){throw new Error("FILM_INTEGRATION: "+message);}
function isObject(x){return x!==null&&typeof x==="object"&&!Array.isArray(x);}
function digest(value){return crypto.createHash("sha256").update(JSON.stringify(value)).digest("hex");}
function sha(value,label){if(typeof value!=="string"||!SHA.test(value))fail(label+" must be lowercase SHA-256");return value;}
function validateFilmManifest(m){
 if(!isObject(m)||m.schema_version!=="1.0"||m.kind!=="film_integration")fail("unsupported film integration manifest");
 if(typeof m.film_id!=="string"||!/^[a-z][a-z0-9_-]{2,63}$/.test(m.film_id))fail("invalid film_id");
 if(!Number.isInteger(m.film_revision)||m.film_revision<1)fail("invalid film_revision");
 if(!isObject(m.profile)||m.profile.width!==1280||m.profile.height!==720||m.profile.fps!==30||m.profile.video_codec!=="h264"||m.profile.pixel_format!=="yuv420p"||m.profile.audio_codec!=="aac")fail("unsupported final media profile");
 if(!Array.isArray(m.chapters)||m.chapters.length<2||m.chapters.length>100)fail("at least two chapters required");
 const ids=new Set();let total=0;
 for(let i=0;i<m.chapters.length;i++){
  const c=m.chapters[i];
  if(!isObject(c)||typeof c.chapter_id!=="string"||!/^[a-z][a-z0-9_-]{2,63}$/.test(c.chapter_id)||ids.has(c.chapter_id))fail("invalid or duplicate chapter_id");
  ids.add(c.chapter_id);
  if(c.sequence!==i+1)fail("chapters must be contiguous and in declared order");
  if(c.status!=="accepted")fail("chapter is not accepted: "+c.chapter_id);
  if(!Number.isFinite(c.duration_seconds)||c.duration_seconds<=0||c.duration_seconds>3600)fail("invalid chapter duration");
  sha(c.output_sha256,"chapter output_sha256");
  if(typeof c.receipt_id!=="string"||!c.receipt_id.trim())fail("chapter receipt_id required");
  total+=c.duration_seconds;
 }
 if(!Number.isFinite(m.expected_duration_seconds)||Math.abs(total-m.expected_duration_seconds)>0.15)fail("chapter duration sum mismatch");
 const upstream=digest(m.chapters.map(c=>({chapter_id:c.chapter_id,sequence:c.sequence,output_sha256:c.output_sha256,duration_seconds:c.duration_seconds})));
 const stages=["concat","mix","captions","final_qc"];
 for(const stage of stages){
  const r=m.receipts?.[stage];
  if(!isObject(r)||typeof r.receipt_id!=="string"||!r.receipt_id.trim())fail("missing "+stage+" receipt");
  if(r.status!=="accepted")fail(stage+" receipt is not accepted");
  if(r.upstream_fingerprint!==upstream)fail(stage+" receipt stale: upstream chapter inputs changed");
  sha(r.output_sha256,stage+" output_sha256");
 }
 const approvalStages=["outline","script","stills"];
 let approvalsCurrent=true;
 for(const stage of approvalStages){
  const a=m.approvals?.[stage];
  if(!isObject(a)||a.status!=="approved"||a.film_revision!==m.film_revision||typeof a.receipt_id!=="string"||!a.receipt_id.trim())approvalsCurrent=false;
 }
 const releaseEligible=approvalsCurrent&&m.production_assets?.rights_cleared===true&&m.production_assets?.human_av_reviewed===true;
 if(m.promotion_status==="PROMOTED"&&!releaseEligible)fail("promotion blocked: approvals or production asset review missing");
 if(!["BLOCKED","READY_FOR_HUMAN_RELEASE_REVIEW","PROMOTED"].includes(m.promotion_status))fail("invalid promotion_status");
 return {valid:true,chapter_count:m.chapters.length,total_duration_seconds:total,upstream_fingerprint:upstream,approvals_current:approvalsCurrent,release_eligible:releaseEligible,promotion_status:m.promotion_status};
}
function downstreamInvalidation(previous,next){
 const before=digest(previous.chapters.map(c=>({chapter_id:c.chapter_id,sequence:c.sequence,output_sha256:c.output_sha256,duration_seconds:c.duration_seconds})));
 const after=digest(next.chapters.map(c=>({chapter_id:c.chapter_id,sequence:c.sequence,output_sha256:c.output_sha256,duration_seconds:c.duration_seconds})));
 return before===after?[]:["concat","mix","captions","final_qc"];
}
module.exports={validateFilmManifest,downstreamInvalidation,digest};
