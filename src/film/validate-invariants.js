const {TYPES,schemaFor}=require("./scene-types");
const {validateSchema}=require("./schema-validator");
const {isApprovalValid}=require("./approval-receipts");
const {isChapterRenderCurrent}=require("./chapter-render-receipts");
function words(s){return String(s||"").trim().split(/\s+/u).filter(Boolean).length;}
function validateInvariants(film,root=process.cwd()){
 const errors=[];const add=(path,code,message)=>errors.push({path,code,message});
 const sourceIds=new Set(),sourceUrls=new Set(),claimIds=new Set();for(const [i,s] of (film.sources||[]).entries()){if(sourceIds.has(s.id))add("$.sources["+i+"].id","DUPLICATE_SOURCE_ID","Duplicate source id");sourceIds.add(s.id);try{const normalized=new URL(s.url);normalized.hash="";normalized.search="";const key=normalized.toString();if(sourceUrls.has(key))add("$.sources["+i+"].url","DUPLICATE_SOURCE_URL","Duplicate canonical source URL");sourceUrls.add(key);}catch{}}for(const [i,c] of (film.researchClaims||[]).entries()){if(claimIds.has(c.id))add("$.researchClaims["+i+"].id","DUPLICATE_CLAIM_ID","Duplicate research claim id");claimIds.add(c.id);}
 const chapterIds=new Set(),sceneIds=new Set(),sceneTypes=new Set(TYPES);
 (film.sources||[]).forEach((s,i)=>{if(s.quote&&words(s.quote)>15)add(`$.sources[${i}].quote`,"QUOTE_TOO_LONG","Source quote exceeds 15 words");for(const id of s.claimIds||[]){if(!claimIds.has(id))add(`$.sources[${i}].claimIds`,"DANGLING_CLAIM_REF",`Unknown claim: ${id}`);else if(!(film.researchClaims.find(c=>c.id===id)?.sourceRefs||[]).includes(s.id))add(`$.sources[${i}].claimIds`,"CLAIM_SOURCE_MISMATCH",`Claim ${id} does not reference source ${s.id}`);}for(const id of s.crossCheckRefs||[])if(!sourceIds.has(id))add(`$.sources[${i}].crossCheckRefs`,"DANGLING_CROSSCHECK_REF",`Unknown cross-check source: ${id}`);});
 (film.researchClaims||[]).forEach((c,i)=>{for(const ref of c.sourceRefs||[])if(!sourceIds.has(ref))add(`$.researchClaims[${i}].sourceRefs`,"DANGLING_SOURCE_REF",`Unknown source: ${ref}`);if(c.confidence==="high"){const pubs=new Set((c.sourceRefs||[]).map(id=>film.sources.find(s=>s.id===id)?.publisher?.toLowerCase()).filter(Boolean));if(pubs.size<2)add(`$.researchClaims[${i}].sourceRefs`,"INDEPENDENT_CROSSCHECK_REQUIRED","High-confidence claims require two distinct publishers");}if(c.confidence==="disputed"&&!c.notes)add(`$.researchClaims[${i}].notes`,"DISPUTED_CLAIM_NOTES","Disputed claims require explanatory notes");});
 (film.chapters||[]).forEach((ch,ci)=>{
  const cp=`$.chapters[${ci}]`;if(chapterIds.has(ch.id))add(cp+".id","DUPLICATE_CHAPTER_ID","Duplicate chapter id");chapterIds.add(ch.id);
  if(ch.order!==ci+1)add(cp+".order","CHAPTER_ORDER","Chapter order must be contiguous starting at 1");for(const id of ch.claimRefs||[])if(!claimIds.has(id))add(cp+".claimRefs","DANGLING_CLAIM_REF","Unknown chapter claim: "+id);for(const id of ch.sourceRefs||[])if(!sourceIds.has(id))add(cp+".sourceRefs","DANGLING_SOURCE_REF","Unknown chapter source: "+id);
  (ch.scenes||[]).forEach((sc,si)=>{
   const p=`${cp}.scenes[${si}]`;if(sceneIds.has(sc.id))add(p+".id","DUPLICATE_SCENE_ID","Duplicate scene id");sceneIds.add(sc.id);
   if(sc.order!==si+1)add(p+".order","SCENE_ORDER","Scene order must be contiguous within its chapter");
   if(!sceneTypes.has(sc.type)){add(p+".type","UNKNOWN_SCENE_TYPE",`Unsupported scene type: ${sc.type}`);return;}
   if(!Array.isArray(sc.sourceRefs)||sc.sourceRefs.length===0)add(p+".sourceRefs","SOURCE_REQUIRED","Every factual scene needs a sourceRef");
   for(const ref of sc.sourceRefs||[])if(!sourceIds.has(ref))add(p+".sourceRefs","DANGLING_SOURCE_REF",`Unknown source: ${ref}`);
   const schema=schemaFor(sc.type,root);for(const e of validateSchema(sc.props,schema,schema,p+".props",[]))errors.push(e);
   const propRefs=[];if(sc.type==="quote-card"||sc.type==="stat-counter")propRefs.push(sc.props.sourceRef);if(sc.type==="timeline")for(const ev of sc.props.events||[])propRefs.push(...(ev.sourceRefs||[]));if(sc.type==="compare-split")propRefs.push(...(sc.props.left?.sourceRefs||[]),...(sc.props.right?.sourceRefs||[]));
   for(const ref of propRefs)if(!sourceIds.has(ref))add(p+".props","DANGLING_PROP_SOURCE_REF",`Unknown source in props: ${ref}`);
   if(sc.type==="quote-card"&&words(sc.props.quote)>15)add(p+".props.quote","QUOTE_TOO_LONG","Quote card text exceeds 15 words");
   if(sc.durationSec!==null&&(sc.durationSec<=0||sc.durationSec>25))add(p+".durationSec","SCENE_DURATION","Scene duration must be >0 and <=25 seconds");
  });
 });
 if(film.status?.research==="complete"&&(film.sources||[]).length<5)add("$.sources","SOURCE_MINIMUM","Completed research requires at least five sources");
 if(film.status?.research==="complete"&&(film.researchClaims||[]).length===0)add("$.researchClaims","RESEARCH_CLAIMS_REQUIRED","Completed research requires source-linked claims");
 if(["pending_review","approved"].includes(film.status?.script))for(const [i,ch] of (film.chapters||[]).entries())if(!ch.scenes||ch.scenes.length===0)add("$.chapters["+i+"].scenes","CHAPTER_SCENE_REQUIRED","Every chapter needs at least one scene before script review");
 const voiceLines=film.voice?.lines||[];const lineMap=new Map(),sceneMap=new Map((film.chapters||[]).flatMap(c=>c.scenes).map(s=>[s.id,s]));
 for(const [li,line] of voiceLines.entries()){
  if(lineMap.has(line.id))add("$.voice.lines["+li+"].id","DUPLICATE_VOICE_LINE_ID","Duplicate voice line id");lineMap.set(line.id,line);
  if(!sceneMap.has(line.sceneId))add("$.voice.lines["+li+"].sceneId","VOICE_SCENE_REF","Voice line references an unknown scene");else if(!(sceneMap.get(line.sceneId).audioLineIds||[]).includes(line.id))add("$.voice.lines["+li+"].sceneId","VOICE_LINE_NOT_ATTACHED","Voice line must be attached to its scene");
  if(Math.abs((line.sampleCount*1000/line.sampleRate)-line.durationMs)>1.5)add("$.voice.lines["+li+"].durationMs","AUDIO_DURATION_MISMATCH","Duration must agree with sample count and sample rate");
  let last=-1;for(const [ti,t] of (line.wordTimings||[]).entries()){if(t.startMs<last||t.endMs<=t.startMs||t.endMs>line.durationMs)add("$.voice.lines["+li+"].wordTimings["+ti+"]","WORD_TIMING_ORDER","Word timings must be ordered, positive and within audio duration");last=t.endMs;}
  if(line.alignmentStatus==="verified"&&(line.wordTimings||[]).length!==words(line.text))add("$.voice.lines["+li+"].wordTimings","WORD_TIMING_COVERAGE","Verified word timing must cover every spoken word");
  if(line.alignmentStatus==="verified"&&line.alignmentMethod==="none")add("$.voice.lines["+li+"].alignmentMethod","ALIGNMENT_METHOD_REQUIRED","Verified alignment needs a concrete method");\n  if(film.status?.voice==="complete"&&line.licenseStatus!=="approved")add("$.voice.lines["+li+"].licenseStatus","VOICE_LICENSE_PENDING","Voice-complete output requires approved model/engine licensing");
 }
 for(const [ci,ch] of (film.chapters||[]).entries())for(const [si,sc] of ch.scenes.entries()){
  const refs=sc.audioLineIds||[];for(const lineId of refs){const line=lineMap.get(lineId);if(!line)add("$.chapters["+ci+"].scenes["+si+"].audioLineIds","AUDIO_LINE_REF","Scene references an unknown voice line");else if(line.sceneId!==sc.id)add("$.chapters["+ci+"].scenes["+si+"].audioLineIds","AUDIO_SCENE_MISMATCH","Voice line belongs to a different scene");}
  if(["complete","partial"].includes(film.status?.voice)&&sc.narration&&refs.length===0&&film.status.voice==="complete")add("$.chapters["+ci+"].scenes["+si+"].audioLineIds","AUDIO_LINE_REQUIRED","Voice-complete narrated scenes need audio");
  if(film.status?.voice==="complete"){
   if(sc.durationSec===null||sc.durationSec<=0)add("$.chapters["+ci+"].scenes["+si+"].durationSec","VOICE_DURATION_REQUIRED","Voice-complete scenes require measured duration");
   const lines=refs.map(id=>lineMap.get(id)).filter(Boolean);if(lines.some(l=>l.alignmentStatus!=="verified"))add("$.chapters["+ci+"].scenes["+si+"].audioLineIds","VOICE_ALIGNMENT_PENDING","Voice-complete scenes require verified word timing");
   if(lines.length&&Math.abs(sc.durationSec-(lines.reduce((n,l)=>n+l.durationMs,0)/1000))>0.2)add("$.chapters["+ci+"].scenes["+si+"].durationSec","SCENE_AUDIO_DURATION_MISMATCH","Scene duration must match its line audio within 200ms");
  }
 }
 if(film.status?.voice==="complete"&&voiceLines.length===0)add("$.voice.lines","VOICE_LINES_REQUIRED","Voice-complete film requires line audio records");\n if(film.status?.voice==="complete"&&film.voice?.selectionStatus!=="approved")add("$.voice.selectionStatus","VOICE_SELECTION_PENDING","Voice-complete film requires human-approved engine selection");
 if(film.status?.stills==="approved"){
  const byScene=new Map();for(const st of film.stills?.items||[])byScene.set(st.sceneId,(byScene.get(st.sceneId)||0)+1);
  for(const id of sceneIds)if(byScene.get(id)!==1)add("$.stills.items","STILL_COVERAGE",`Expected exactly one still for scene ${id}`);
  for(const st of film.stills?.items||[]){if(!sceneIds.has(st.sceneId))add("$.stills.items","ORPHAN_STILL",`Still references unknown scene ${st.sceneId}`);if(st.reviewState!=="approved"||st.rightsStatus!=="approved")add("$.stills.items","STILL_NOT_APPROVED",`Still ${st.sceneId} is not review- and rights-approved`);}
 }
 const rendered=new Set();for(const [i,r] of (film.render?.chapters||[]).entries()){if(rendered.has(r.chapterId))add(`$.render.chapters[${i}]`,"DUPLICATE_CHAPTER_RENDER","Duplicate render receipt for chapter");rendered.add(r.chapterId);if(!chapterIds.has(r.chapterId))add(`$.render.chapters[${i}]`,"UNKNOWN_RENDER_CHAPTER","Render receipt references unknown chapter");if(r.status==="complete"&&!isChapterRenderCurrent(film,r))add(`$.render.chapters[${i}]`,"STALE_CHAPTER_RENDER","Completed chapter render is stale or missing output hashes");}
 for(const gate of ["outline","script","stills"])if(film.status?.[gate]==="approved"&&!isApprovalValid(film,gate))add(`$.status.${gate}`,"APPROVAL_INVALID",`Status says ${gate} approved but no current revision-bound receipt exists`);
 if(film.publishPack?.ready&&film.qc?.status!=="passed")add("$.publishPack.ready","QC_REQUIRED","Publish pack cannot be ready unless QC passed");
 if(film.status?.publishPack==="ready"&&!film.publishPack?.ready)add("$.status.publishPack","PUBLISH_STATE","Ready status requires publishPack.ready=true");
 return errors;
}
module.exports={validateInvariants};
