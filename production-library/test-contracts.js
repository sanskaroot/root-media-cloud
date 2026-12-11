"use strict";
const assert=require("node:assert/strict");
const {validate}=require("./validate-contracts");
const project={schema_version:"1.0.0",kind:"project",project_id:"jaiib-chapter-01",title:"JAIIB Hindi Chapter 01",language:"hi-IN",profile:{width:1280,height:720,fps:24,video_codec:"h264",audio_codec:"aac"},approval:{before_render:true,before_publish:true}};
const scene={schema_version:"1.0.0",kind:"scene",scene_id:"scene-intro-001",project_id:"jaiib-chapter-01",sequence:0,duration_seconds:12,owner:"hyperframes",motion_owner:"gsap",assets:["asset-bg-001"],text:["बैंकिंग व्यवस्था का परिचय"]};
const asset={schema_version:"1.0.0",kind:"asset",asset_id:"asset-bg-001",media_type:"image/svg+xml",sha256:"a".repeat(64),source:"original-in-repository",license:"original-authored",commercial_use:true,redistribution_allowed:true};
const job={schema_version:"1.0.0",kind:"job",job_id:"render-job-001",idempotency_key:"render-job-001-idempotent",job_type:"render",dependencies:["scene-intro-001"],concurrency:1,retry_limit:2,checkpoint:"scene-animation-complete",approval_required:true};
for(const sample of [project,scene,asset,job]) assert.equal(validate(sample),true);
const rejects=[
 [project,p=>p.approval.before_render=false,/approval/],
 [project,p=>p.profile.fps=60,/render profile/],
 [scene,s=>s.owner="ffmpeg",/ownership/],
 [scene,s=>s.assets=["bad id"],/asset references/],
 [asset,a=>a.sha256="not-a-hash",/sha256/],
 [asset,a=>delete a.license,/provenance\/license/],
 [job,j=>j.concurrency=4,/concurrency/],
 [job,j=>j.approval_required=false,/approval gate/],
 [job,j=>j.idempotency_key="short",/idempotency/]
];
for(const [base,mut,rx] of rejects){const copy=structuredClone(base);mut(copy);assert.throws(()=>validate(copy),rx);}
console.log("Production Library contract tests: 4 valid + 9 rejected = 13/13 PASS");
