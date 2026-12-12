const {TYPES,schemaFor}=require("./scene-types");
const {validateSchema}=require("./schema-validator");
function words(s){return String(s||"").trim().split(/\s+/u).filter(Boolean).length;}
function validateInvariants(film,root=process.cwd()){
 const errors=[];const add=(path,code,message)=>errors.push({path,code,message});
 const sourceIds=new Set((film.sources||[]).map(s=>s.id));
 const claimIds=new Set((film.researchClaims||[]).map(c=>c.id));
 const chapterIds=new Set(),sceneIds=new Set(),sceneById=new Map();
 (film.sources||[]).forEach((s,i)=>{if(s.quote&&words(s.quote)>15)add(`$.sources[${i}].quote`,"QUOTE_TOO_LONG","Source quote exceeds 15 words");});
 (film.researchClaims||[]).forEach((c,i)=>{for(const ref of c.sourceRefs||[])if(!sourceIds.has(ref))add(`$.researchClaims[${i}].sourceRefs`,"DANGLING_SOURCE_REF",`Unknown source: ${ref}`);});
 (film.chapters||[]).forEach((ch,ci)=>{
  if(chapterIds.has(ch.id))add(`$.chapters[${ci}].id`,"DUPLICATE_CHAPTER_ID","Duplicate chapter id");chapterIds.add(ch.id);
  (ch.scenes||[]).forEach((sc,si)=>{
   const p=`$.chapters[${ci}].scenes[${si}]`;
   if(sceneIds.has(sc.id))add(p+".id","DUPLICATE_SCENE_ID","Duplicate scene id");sceneIds.add(sc.id);sceneById.set(sc.id,sc);
   if(!TYPES.includes(sc.type)){add(p+".type","UNKNOWN_SCENE_TYPE",`Unsupported scene type: ${sc.type}`);return;}
   if(!Array.isArray(sc.sourceRefs)||sc.sourceRefs.length===0)add(p+".sourceRefs","SOURCE_REQUIRED","Every factual scene needs a sourceRef");
   for(const ref of sc.sourceRefs||[])if(!sourceIds.has(ref))add(p+".sourceRefs","DANGLING_SOURCE_REF",`Unknown source: ${ref}`);
   const schema=schemaFor(sc.type,root);for(const e of validateSchema(sc.props,schema,schema,p+".props",[]))errors.push(e);
   if(sc.durationSec!==null&&(sc.durationSec<=0||sc.durationSec>25))add(p+".durationSec","SCENE_DURATION","Scene duration must be >0 and <=25 seconds");
  });
 });
 if(film.status?.research==="complete"&&(film.sources||[]).length<5)add("$.sources","SOURCE_MINIMUM","Completed research requires at least five sources");
 if(film.status?.voice==="complete"){
  for(const [ci,ch] of (film.chapters||[]).entries())for(const [si,sc] of ch.scenes.entries())if(sc.durationSec===null||sc.durationSec<=0)add(`$.chapters[${ci}].scenes[${si}].durationSec`,"VOICE_DURATION_REQUIRED","Voice-complete scenes require measured duration");
 }
 if(film.status?.stills==="approved"){
  const byScene=new Map();for(const st of film.stills?.items||[])byScene.set(st.sceneId,(byScene.get(st.sceneId)||0)+1);
  for(const id of sceneIds)if(byScene.get(id)!==1)add("$.stills.items","STILL_COVERAGE",`Expected exactly one still for scene ${id}`);
  for(const st of film.stills?.items||[])if(!sceneIds.has(st.sceneId))add("$.stills.items","ORPHAN_STILL",`Still references unknown scene ${st.sceneId}`);
 }
 for(const a of film.approvals||[])if(!["outline","script","stills"].includes(a.gate))add("$.approvals","UNKNOWN_GATE","Approval gate is not one of the three allowed gates");
 if(film.publishPack?.ready&&film.qc?.status!=="passed")add("$.publishPack.ready","QC_REQUIRED","Publish pack cannot be ready unless QC passed");
 if(film.status?.publishPack==="ready"&&!film.publishPack?.ready)add("$.status.publishPack","PUBLISH_STATE","Ready status requires publishPack.ready=true");
 return errors;
}
module.exports={validateInvariants};
