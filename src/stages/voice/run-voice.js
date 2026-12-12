const fs=require("node:fs");const path=require("node:path");const {assertVoiceAdapter}=require("../../voice/adapter");const {validateVoiceWav}=require("../../voice/audio-qc");const {invalidateDownstream}=require("../../film/state-machine");const {isApprovalValid}=require("../../film/approval-receipts");const {validateFilm}=require("../../film/validate-film");
function assertPrivateOutputDir(dir){const resolved=path.resolve(dir);const repo=path.resolve(process.cwd());const rel=path.relative(repo,resolved);if(!path.isAbsolute(rel)&&!rel.startsWith(".."+path.sep)&&rel!=="..")throw new Error("Voice audio must be written outside the public repository workspace");return resolved;}
async function runVoiceStage(film,adapter,{outputDir}={}){
 assertVoiceAdapter(adapter);if(!isApprovalValid(film,"script"))throw new Error("GATE 2 script approval is required before voice generation");if(!outputDir)throw new Error("A private output directory is required");const out=assertPrivateOutputDir(outputDir);fs.mkdirSync(out,{recursive:true});
 const approval=film.approvals.find(a=>a.gate==="script");const scriptSha256=approval.contentSha256;const results=[];const sceneUpdates=new Map();
 for(const chapter of film.chapters)for(const scene of chapter.scenes){if(!scene.narration)continue;const lineId="voice-"+scene.id;const fileName=lineId+"-"+scriptSha256.slice(0,12)+".wav";const filePath=path.join(out,fileName);const existing=film.voice.lines.find(l=>l.id===lineId&&l.scriptSha256===scriptSha256);let wavBuffer,meta,writeAfterQc=false;
  if(fs.existsSync(filePath)){if(!existing)throw new Error("Untracked voice output exists; refusing to reuse or overwrite "+fileName);wavBuffer=fs.readFileSync(filePath);meta=existing;}
  else{const generated=await adapter.synthesize({text:scene.narration,lineId,voiceId:film.voice.voiceId,rate:film.voice.rate});wavBuffer=Buffer.from(generated.wavBuffer||[]);meta=generated;writeAfterQc=true;if(!wavBuffer.length)throw new Error("Voice engine returned an empty audio buffer");}
  const qc=validateVoiceWav(wavBuffer);if(!qc.valid)throw new Error("Voice audio QC failed for "+lineId+": "+qc.errors.join("; "));
  if(existing&&existing.audioSha256!==qc.audioSha256)throw new Error("Existing immutable voice output hash mismatch for "+lineId);
  if(writeAfterQc){const tmp=filePath+".tmp";fs.writeFileSync(tmp,wavBuffer,{flag:"wx"});fs.renameSync(tmp,filePath);}
  const modelLicense=meta.modelLicense||adapter.license;if(!modelLicense)throw new Error("Voice engine/model license metadata is required");
  const line={id:lineId,sceneId:scene.id,text:scene.narration,audioAssetId:"audio/lines/"+fileName,audioSha256:qc.audioSha256,engineId:meta.engineId||adapter.id,engineVersion:meta.engineVersion||adapter.version,modelId:meta.modelId||adapter.modelId||adapter.id,modelRevision:meta.modelRevision||adapter.modelRevision||"system-package",modelSha256:meta.modelSha256||adapter.modelSha256||null,modelLicense,licenseStatus:meta.licenseStatus||adapter.licenseStatus||"pending",voiceId:meta.voiceId||film.voice.voiceId,durationMs:qc.durationMs,sampleRate:qc.sampleRate,channels:qc.channels,sampleCount:qc.sampleCount,alignmentStatus:meta.alignmentStatus||"pending",alignmentMethod:meta.alignmentMethod||"none",wordTimings:meta.wordTimings||[],generationParams:meta.generationParams||{},scriptRevision:approval.revision,scriptSha256};
  results.push(line);sceneUpdates.set(scene.id,lineId);
 }
 const next=invalidateDownstream(film,"voice");next.voice={...next.voice,adapterId:adapter.id,adapterVersion:adapter.version,voiceId:film.voice.voiceId,rate:film.voice.rate,selectionStatus:film.voice.selectionStatus||"candidate",modelLicense:adapter.license||next.voice.modelLicense,lines:results};
 next.chapters=next.chapters.map(ch=>({...ch,scenes:ch.scenes.map(sc=>{const id=sceneUpdates.get(sc.id);if(!id)return sc;const line=results.find(x=>x.id===id);return {...sc,audioLineIds:[id],durationSec:line.durationMs/1000};})}));
 next.status.voice=results.length>0&&next.voice.selectionStatus==="approved"&&results.every(l=>l.alignmentStatus==="verified"&&l.licenseStatus==="approved")?"complete":"partial";
 const errors=validateFilm(next);if(errors.length)throw new Error("Voice stage failed canonical validation: "+JSON.stringify(errors.slice(0,12)));
 return {film:next,lines:results,outputDir:out};
}
module.exports={assertPrivateOutputDir,runVoiceStage};
