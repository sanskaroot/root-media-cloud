const crypto=require("node:crypto");
function stable(value){if(Array.isArray(value))return value.map(stable);if(value&&typeof value==="object")return Object.fromEntries(Object.keys(value).sort().map(k=>[k,stable(value[k])]));return value;}
function sha(value){return crypto.createHash("sha256").update(JSON.stringify(stable(value))).digest("hex");}
function gatePayload(film,gate){
 if(gate==="outline")return {sources:film.sources,researchClaims:film.researchClaims,chapters:(film.chapters||[]).map(c=>({id:c.id,order:c.order,title:c.title,goal:c.goal}))};
 if(gate==="script")return {chapters:film.chapters};
 if(gate==="stills")return {stills:film.stills};
 throw new Error("Unknown approval gate");
}
function createApproval(film,gate,reviewer,decision,timestamp=new Date().toISOString()){
 if(!["outline","script","stills"].includes(gate))throw new Error("Unknown approval gate");
 if(!reviewer||!["approved","rejected"].includes(decision))throw new Error("Reviewer and valid decision required");
 if(gate==="script"&&!isApprovalValid(film,"outline"))throw new Error("GATE 1 approval required");
 if(gate==="stills"&&!isApprovalValid(film,"script"))throw new Error("GATE 2 approval required");
 return {gate,decision,reviewer,timestamp,revision:film.revision,contentSha256:sha(gatePayload(film,gate))};
}
function isApprovalValid(film,gate){
 const hash=sha(gatePayload(film,gate));return (film.approvals||[]).some(a=>a.gate===gate&&a.decision==="approved"&&a.revision===film.revision&&a.contentSha256===hash);
}
function applyApproval(film,receipt){
 if(!receipt||receipt.revision!==film.revision)throw new Error("Approval revision is stale");
 if(receipt.contentSha256!==sha(gatePayload(film,receipt.gate)))throw new Error("Approval content hash mismatch");
 if(receipt.gate==="script"&&!isApprovalValid(film,"outline"))throw new Error("GATE 1 approval required");
 if(receipt.gate==="stills"&&!isApprovalValid(film,"script"))throw new Error("GATE 2 approval required");
 const next=JSON.parse(JSON.stringify(film));next.approvals.push(receipt);next.status[receipt.gate]=receipt.decision==="approved"?"approved":"rejected";return next;
}
module.exports={stable,sha,gatePayload,createApproval,isApprovalValid,applyApproval};
