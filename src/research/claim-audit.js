const {reviseContent}=require("../film/state-machine");const {validateFilm}=require("../film/validate-film");
function applyResearchClaims(film,claims){
 if(!Array.isArray(claims)||claims.length===0)throw new Error("At least one research claim is required");
 const sourceMap=new Map((film.sources||[]).map(s=>[s.id,s]));if(sourceMap.size<5)throw new Error("At least five unique source records are required");
 const ids=new Set();const links=new Map();
 for(const claim of claims){
  if(ids.has(claim.id))throw new Error("Duplicate research claim id: "+claim.id);ids.add(claim.id);
  const refs=[...new Set(claim.sourceRefs||[])];if(!refs.length)throw new Error("Claim has no sourceRefs: "+claim.id);
  const sources=refs.map(id=>{const s=sourceMap.get(id);if(!s)throw new Error("Unknown sourceRef "+id+" in "+claim.id);return s;});
  if(claim.confidence==="high"&&new Set(sources.map(s=>s.publisher.toLowerCase())).size<2)throw new Error("High-confidence claim requires two independent publishers: "+claim.id);
  if(claim.confidence==="disputed"&&!claim.notes)throw new Error("Disputed claim requires notes: "+claim.id);
  for(const id of refs){if(!links.has(id))links.set(id,[]);links.get(id).push(claim.id);}
 }
 const next=reviseContent(film,"research",draft=>{draft.researchClaims=claims;draft.sources=draft.sources.map(s=>({...s,claimIds:links.get(s.id)||[],crossCheckRefs:(links.get(s.id)||[]).flatMap(cid=>claims.find(c=>c.id===cid).sourceRefs.filter(id=>id!==s.id))}));});
 next.status.research="complete";
 const errors=validateFilm(next);if(errors.length)throw new Error("Research claim audit failed: "+JSON.stringify(errors.slice(0,10)));
 return next;
}
module.exports={applyResearchClaims};
