const {createGateReviewPacket}=require("./gate-review-packet");const {createApproval,applyApproval}=require("./approval-receipts");
function verifyMergeBackedApproval({pullRequest,gate,expectedFilmId,expectedRevision,expectedContentSha,changedFiles=[]}){
 if(!pullRequest||pullRequest.state!=="closed"||pullRequest.merged!==true)throw new Error("Gate review PR must be merged");
 if(!/^[a-f0-9]{40}$/u.test(pullRequest.merge_commit_sha||""))throw new Error("Gate PR merge commit SHA is missing or invalid");\n const reviewer=pullRequest.merged_by?.login;if(!reviewer||/\[bot\]$/iu.test(reviewer)||reviewer==="github-actions")throw new Error("Gate approval must be merged by an authenticated human");
 const expectedBranch="film-gate-"+gate+"-"+expectedFilmId+"-r"+expectedRevision;
 if(pullRequest.head_ref!==expectedBranch)throw new Error("Gate PR branch does not exactly match film, gate and revision");
 if(!Array.isArray(changedFiles)||changedFiles.some(f=>f!=="films/"+expectedFilmId+"/film.json"&&f!=="films/"+expectedFilmId+"/review/"+gate+".md"))throw new Error("Gate PR contains unrelated file changes");
 const bodyHash=pullRequest.gate_content_sha256||(pullRequest.body||"").match(/Gate content SHA-256:\s*([a-f0-9]{64})/iu)?.[1];
 if(bodyHash!==expectedContentSha)throw new Error("Gate PR content hash does not match reviewed content");
 return {reviewer,mergedAt:pullRequest.merged_at,mergeCommitSha:pullRequest.merge_commit_sha};
}
function recordMergedApproval(film,{pullRequest,changedFiles,gate}){
 const packet=createGateReviewPacket(film,gate);
 const verified=verifyMergeBackedApproval({pullRequest,changedFiles,gate,expectedFilmId:film.id,expectedRevision:film.revision,expectedContentSha:packet.contentSha256});
 const receipt=createApproval(film,gate,verified.reviewer,"approved",verified.mergedAt||new Date().toISOString());
 if(verified.mergeCommitSha)receipt.mergeCommitSha=verified.mergeCommitSha;
 return {film:applyApproval(film,receipt),receipt,mergeCommitSha:verified.mergeCommitSha,reviewPacket:packet};
}
module.exports={verifyMergeBackedApproval,recordMergedApproval};
