const {sha,gatePayload}=require("./approval-receipts");
function words(s){return String(s||"").trim().split(/\s+/u).filter(Boolean).length;}
function createGateReviewPacket(film,gate){
 if(!["outline","script","stills"].includes(gate))throw new Error("Unknown approval gate");
 if(film.status?.[gate]!=="pending_review")throw new Error("Gate is not pending_review");
 const payload=gatePayload(film,gate);const contentSha256=sha(payload);const lines=["# Film Studio human review — "+gate.toUpperCase(),"","Film: "+film.id+" — "+film.title,"Revision: "+film.revision,"Gate content SHA-256: "+contentSha256,"","Decision: merge this review PR to approve; close without merge to reject.",""];
 if(gate==="outline")for(const ch of film.chapters)lines.push("## "+ch.order+". "+ch.title,"",ch.goal,"Claims: "+(ch.claimRefs||[]).join(", "),"Sources: "+(ch.sourceRefs||[]).join(", "),"");
 if(gate==="script")for(const ch of film.chapters){lines.push("## "+ch.title,"");for(const s of ch.scenes)lines.push("### "+s.order+". "+s.type+" ("+s.id+")","",s.narration,"", "Sources: "+s.sourceRefs.join(", "),"Props: "+JSON.stringify(s.props),"Quote words: "+(s.type==="quote-card"?words(s.props.quote):"n/a"),"");}
 if(gate==="stills")for(const st of film.stills.items)lines.push("- "+st.sceneId+" — "+st.assetId+" — SHA256 "+st.sha256+" — "+st.reviewState+" — "+st.rightsStatus);
 return {gate,filmId:film.id,revision:film.revision,contentSha256,markdown:lines.join("\n")};
}
module.exports={createGateReviewPacket};
