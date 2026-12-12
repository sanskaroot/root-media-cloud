"use strict";
const assert=require("node:assert/strict");
const {validatePilot}=require("./validate-pilot");
const sha="a".repeat(64);
const names=["brief","script","story","storyboard","assets","narration","animation","render","qc","human_review","delivery"];
function completeStages(){return names.map(name=>({name,status:"complete",input_sha256:sha,output:{artifact_id:name+"-artifact",sha256:sha,media_type:name==="render"?"video/mp4":"application/json",...(name==="render"?{audio_stream:true}:{})},...(name==="qc"?{result:"PASS"}:{}),...(name==="human_review"?{decision:"accepted",reviewer_id:"human-reviewer"}:{}),...(name==="delivery"?{immutable:true}:{})}));}
function pilot(stages=completeStages()){return {schema_version:"1.0",kind:"sanskaroot.production-pilot",pilot_id:"pilot-fixture",channel:"Sanskaroot Kids",title:"Fixture-only educational pilot",stages};}
let n=0;function t(name,fn){fn();n++;console.log("PASS "+name);}
t("complete accepted pilot reaches release-ready",()=>assert.equal(validatePilot(pilot()).release_ready,true));
t("missing stage rejected",()=>assert.throws(()=>validatePilot(pilot(pilot().stages.slice(1))),/all pipeline stages/));
t("out-of-order stages rejected",()=>{const s=completeStages();[s[0],s[1]]=[s[1],s[0]];assert.throws(()=>validatePilot(pilot(s),),/out of order/);});
t("duplicate stage rejected",()=>{const s=completeStages();s[1].name="brief";assert.throws(()=>validatePilot(pilot(s)),/out of order|duplicate/);});
t("unknown status rejected",()=>{const s=completeStages();s[2].status="done";assert.throws(()=>validatePilot(pilot(s)),/invalid status/);});
t("completed stage requires output hash",()=>{const s=completeStages();delete s[2].output.sha256;assert.throws(()=>validatePilot(pilot(s)),/output SHA/);});
t("malformed output hash rejected",()=>{const s=completeStages();s[2].output.sha256="bad";assert.throws(()=>validatePilot(pilot(s)),/output SHA/);});
t("missing artifact ID rejected",()=>{const s=completeStages();delete s[2].output.artifact_id;assert.throws(()=>validatePilot(pilot(s)),/artifact identity/);});
t("blocked stage requires blocker reason",()=>{const s=completeStages();s[5]={name:"narration",status:"blocked"};assert.throws(()=>validatePilot(pilot(s)),/explicit blocker/);});
t("blocked real audio keeps pilot release blocked",()=>{const s=completeStages();s[5]={name:"narration",status:"blocked",blocker:"approved narration WAV unavailable"};assert.equal(validatePilot(pilot(s)).release_ready,false);});
t("synthetic/no-audio render cannot pass release",()=>{const s=completeStages();s[7].output.audio_stream=false;assert.equal(validatePilot(pilot(s)).release_ready,false);});
t("failed QC cannot pass release",()=>{const s=completeStages();s[8].result="FAIL";assert.equal(validatePilot(pilot(s)).release_ready,false);});
t("pending human review cannot pass release",()=>{const s=completeStages();s[9].decision="pending";assert.equal(validatePilot(pilot(s)).release_ready,false);});
t("missing reviewer identity cannot pass release",()=>{const s=completeStages();delete s[9].reviewer_id;assert.equal(validatePilot(pilot(s)).release_ready,false);});
t("delivery must be immutable",()=>{const s=completeStages();s[10].immutable=false;assert.equal(validatePilot(pilot(s)).release_ready,false);});
t("render artifact must be MP4",()=>{const s=completeStages();s[7].output.media_type="application/octet-stream";assert.equal(validatePilot(pilot(s)).release_ready,false);});
console.log(n+"/16 tests passed");
