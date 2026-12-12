const PREREQUISITES={research:[],outline:["research"],script:["outline"],voice:["script"],stills:["script"],render:["voice","stills"],mix:["render"],qc:["mix"],publishPack:["qc"]};
const INVALIDATES={research:["outline","script","voice","stills","render","mix","qc","publishPack"],outline:["script","voice","stills","render","mix","qc","publishPack"],script:["voice","stills","render","mix","qc","publishPack"],voice:["render","mix","qc","publishPack"],stills:["render","mix","qc","publishPack"],render:["mix","qc","publishPack"],mix:["qc","publishPack"],qc:["publishPack"],publishPack:[]};
function gateApproved(film,gate){return (film.approvals||[]).some(a=>a.gate===gate&&a.decision==="approved"&&a.revision===film.revision);}
function canComplete(film,stage){
 const prereqs=PREREQUISITES[stage];if(!prereqs)return {ok:false,reason:"Unknown stage"};
 for(const p of prereqs){if(p==="outline"&&!gateApproved(film,"outline"))return {ok:false,reason:"GATE 1 outline approval required"};if(p==="script"&&!gateApproved(film,"script"))return {ok:false,reason:"GATE 2 script approval required"};if(p==="stills"&&!gateApproved(film,"stills"))return {ok:false,reason:"GATE 3 stills approval required"};if(p==="qc"&&film.qc?.status!=="passed")return {ok:false,reason:"QC PASS required"};if(!["outline","script","stills","qc"].includes(p)&&film.status?.[p]!=="complete")return {ok:false,reason:`${p} must be complete`};}
 return {ok:true,reason:"Prerequisites satisfied"};
}
function invalidateDownstream(film,stage){
 const next=JSON.parse(JSON.stringify(film));for(const s of INVALIDATES[stage]||[]){if(s==="outline"||s==="script"||s==="stills")next.status[s]="draft";else if(s==="qc")next.status.qc="not_run";else if(s==="publishPack"){next.status.publishPack="pending";next.publishPack.ready=false;next.publishPack.status="pending";}else next.status[s]="pending";}
 if(stage==="research")next.approvals=[];else if(stage==="outline")next.approvals=next.approvals.filter(a=>a.gate==="outline");else if(stage==="script")next.approvals=next.approvals.filter(a=>a.gate!=="script"&&a.gate!=="stills");else if(stage==="stills")next.approvals=next.approvals.filter(a=>a.gate!=="stills");
 next.revision+=1;return next;
}
function transitionStage(film,stage,status){
 const allowed={research:["complete","partial","blocked"],outline:["draft","pending_review","approved","rejected"],script:["draft","pending_review","approved","rejected"],voice:["complete","partial","blocked"],stills:["pending","pending_review","approved","rejected"],render:["running","partial","complete","blocked"],mix:["complete","blocked"],qc:["passed","failed","partial"],publishPack:["ready","blocked"]};
 if(!allowed[stage]||!allowed[stage].includes(status))throw new Error("Illegal stage/status");
 const gateMap={outline:"outline",script:"script",stills:"stills"};
 if(status==="complete"||status==="approved"||status==="ready"||status==="passed"){
  const check=canComplete(film,stage);if(!check.ok)throw new Error(check.reason);
 }
 const next=invalidateDownstream(film,stage);next.status[stage]=status;
 if(stage==="qc")next.qc.status=status;
 if(stage==="publishPack"){if(status==="ready"&&next.qc.status!=="passed")throw new Error("QC PASS required");next.publishPack.ready=status==="ready";next.publishPack.status=status;}
 if(gateMap[stage]&&status==="approved")next.status[stage]="approved";
 return next;
}
module.exports={PREREQUISITES,INVALIDATES,canComplete,transitionStage,invalidateDownstream};
