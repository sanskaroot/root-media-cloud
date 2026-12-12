#!/usr/bin/env node
"use strict";
const fs=require("node:fs");
const crypto=require("node:crypto");
const CONTRACT=require("./pipeline.v1.json");
const SHA=/^[a-f0-9]{64}$/;
function fail(m){throw new Error(m);}
function validatePilot(p){
 if(!p||p.schema_version!=="1.0"||p.kind!=="sanskaroot.production-pilot")fail("unsupported pilot manifest");
 if(!p.pilot_id||!p.channel||!p.title)fail("pilot identity fields required");
 if(!Array.isArray(p.stages)||p.stages.length!==CONTRACT.stages.length)fail("all pipeline stages must be present");
 const seen=new Set();
 for(let i=0;i<CONTRACT.stages.length;i++){
  const s=p.stages[i], expected=CONTRACT.stages[i];
  if(!s||s.name!==expected)fail("pipeline stages missing or out of order: "+expected);
  if(seen.has(s.name))fail("duplicate stage: "+s.name); seen.add(s.name);
  if(!CONTRACT.stage_statuses.includes(s.status))fail("invalid status for "+s.name);
  if(s.status==="complete"){
   if(!s.output||!SHA.test(s.output.sha256||""))fail("completed stage requires output SHA-256: "+s.name);
   if(!s.output.artifact_id||!s.output.media_type)fail("completed stage requires artifact identity and media type: "+s.name);
   if(s.input_sha256!==undefined&&!SHA.test(s.input_sha256))fail("invalid input SHA-256: "+s.name);
  }
  if(s.status==="blocked"&&!s.blocker)fail("blocked stage requires explicit blocker: "+s.name);
 }
 const review=p.stages.find(s=>s.name==="human_review");
 const render=p.stages.find(s=>s.name==="render");
 const qc=p.stages.find(s=>s.name==="qc");
 const delivery=p.stages.find(s=>s.name==="delivery");
 const allComplete=p.stages.every(s=>s.status==="complete");
 const hasVideo=!!(render.output&&render.output.media_type==="video/mp4"&&SHA.test(render.output.sha256||""));
 const hasAudio=render.output?.audio_stream===true;
 const qcPass=qc.status==="complete"&&qc.result==="PASS";
 const reviewAccepted=review.status==="complete"&&review.decision==="accepted"&&!!review.reviewer_id;
 const immutable=delivery.status==="complete"&&delivery.immutable===true;
 const releaseReady=allComplete&&hasVideo&&hasAudio&&qcPass&&reviewAccepted&&immutable;
 return {valid:true,pilot_id:p.pilot_id,completed_stages:p.stages.filter(s=>s.status==="complete").length,total_stages:CONTRACT.stages.length,release_ready:releaseReady,blockers:p.stages.filter(s=>s.status==="blocked").map(s=>({stage:s.name,blocker:s.blocker})),release_checks:{all_stages_complete:allComplete,video_artifact:hasVideo,audio_stream:hasAudio,qc_pass:qcPass,human_acceptance:reviewAccepted,immutable_delivery:immutable}};
}
if(require.main===module){const p=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));const r=validatePilot(p);process.stdout.write(JSON.stringify(r,null,2)+"\n");if(!r.valid||!r.release_ready)process.exitCode=2;}
module.exports={validatePilot};
