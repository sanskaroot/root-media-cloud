const PREREQUISITES={research:[],outline:["research"],script:["outline"],voice:["script"],stills:["script"],render:["voice","stills"],mix:["render"],qc:["mix"],publishPack:["qc"]};
const INVALIDATES={research:["outline","script","voice","stills","render","mix","qc","publishPack"],outline:["script","voice","stills","render","mix","qc","publishPack"],script:["voice","stills","render","mix","qc","publishPack"],voice:["render","mix","qc","publishPack"],stills:["render","mix","qc","publishPack"],render:["mix","qc","publishPack"],mix:["qc","publishPack"],qc:["publishPack"],publishPack:[]};
const {isApprovalValid}=require("./approval-receipts");
function prerequisiteSatisfied(film,p){
 if(p==="outline")return isApprovalValid(film,"outline");
 if(p==="script")return isApprovalValid(film,"script");
 if(p==="stills")return isApprovalValid(film,"stills");
 if(p==="qc")return film.qc?.status==="passed";
 return film.status?.[p]==="complete";
}
function canComplete(film,stage){
 const prereqs=PREREQUISITES[stage];if(!prereqs)return {ok:false,reason:"Unknown stage"};
 for(const p of prereqs)if(!prerequisiteSatisfied(film,p))return {ok:false,reason:p==="outline"?"GATE 1 outline approval required":p==="script"?"GATE 2 script approval required":p==="stills"?"GATE 3 stills approval required":p==="qc"?"QC PASS required":`${p} must be complete`};
 return {ok:true,reason:"Prerequisites satisfied"};
}
function invalidateDownstream(film,stage){
 const next=JSON.parse(JSON.stringify(film));for(const s of INVALIDATES[stage]||[]){if(["outline","script"].includes(s))next.status[s]="draft";else if(s==="stills")next.status[s]="pending";else if(s==="qc"){next.status.qc="not_run";next.qc.status="not_run";}else if(s==="publishPack"){next.status.publishPack="pending";next.publishPack.ready=false;next.publishPack.status="pending";}else next.status[s]="pending";}
 const keep={research:[],outline:["outline"],script:["outline","script"],voice:["outline","script"],stills:["outline","script"],render:["outline","script","stills"],mix:["outline","script","stills"],qc:["outline","script","stills"],publishPack:["outline","script","stills"]}[stage]||[];
 next.approvals=(next.approvals||[]).filter(a=>keep.includes(a.gate));
 next.revision+=1;return next;
}
function transitionStage(film,stage,status){
 const allowed={research:["complete","partial","blocked"],outline:["draft","pending_review","rejected"],script:["draft","pending_review","rejected"],voice:["complete","partial","blocked"],stills:["pending","pending_review","rejected"],render:["running","partial","complete","blocked"],mix:["complete","blocked"],qc:["passed","failed","partial"],publishPack:["ready","blocked"]};
 if(!allowed[stage]||!allowed[stage].includes(status))throw new Error("Illegal stage/status; gate approvals must use applyApproval()");
 if(["pending_review","complete","running","passed","ready"].includes(status)){const check=canComplete(film,stage);if(!check.ok)throw new Error(check.reason);}
 if(stage==="publishPack"&&status==="ready"&&film.qc?.status!=="passed")throw new Error("QC PASS required");
 const next=JSON.parse(JSON.stringify(film));next.status[stage]=status;
 if(stage==="mix")next.mix.status=status;
 if(stage==="qc")next.qc.status=status;
 if(stage==="publishPack"){next.publishPack.status=status;next.publishPack.ready=status==="ready";}
 return next;
}
function reviseContent(film,stage,mutator){
 if(typeof mutator!=="function")throw new Error("mutator function required");
 const next=JSON.parse(JSON.stringify(film));mutator(next);return invalidateDownstream(next,stage);
}
module.exports={PREREQUISITES,INVALIDATES,canComplete,transitionStage,invalidateDownstream,reviseContent};
