const fs=require("node:fs");const os=require("node:os");const path=require("node:path");const {spawnSync}=require("node:child_process");
function createEspeakNgAdapter({command="espeak-ng",voiceId="hi",baseSpeed=160,licenseStatus="pending",timeoutMs=30000}={}){
 const v=spawnSync(command,["--version"],{encoding:"utf8",timeout:10000});if(v.error)throw v.error;if(v.status!==0)throw new Error("Unable to identify eSpeak NG version");const version=(v.stdout||v.stderr||"").trim().split(/\r?\n/u)[0].slice(0,80);
 const describe=()=>({engineId:"espeak-ng",engineVersion:version,modelId:"espeak-ng-hi",modelRevision:version,modelSha256:null,modelLicense:"GPL-3.0-or-later",licenseStatus,voiceId,alignmentStatus:"unavailable",alignmentMethod:"none",wordTimings:[],generationParams:{baseSpeed}});
 return {id:"espeak-ng",version,license:"GPL-3.0-or-later",licenseStatus,modelId:"espeak-ng-hi",modelRevision:version,deterministic:true,capabilities:["hindi","line-audio","cpu"],describe,async synthesize({text,voiceId:requestedVoice,rate=1}){
  if(!String(text||"").trim())throw new Error("eSpeak NG input text is empty");if(!Number.isFinite(rate)||rate<0.5||rate>2)throw new Error("Voice rate must be between 0.5 and 2");
  const dir=fs.mkdtempSync(path.join(os.tmpdir(),"film-espeak-"));const output=path.join(dir,"line.wav");const speed=Math.max(80,Math.min(450,Math.round(baseSpeed*rate)));const selectedVoice=requestedVoice==="hi"?requestedVoice:voiceId;
  try{const r=spawnSync(command,["-v",selectedVoice,"-s",String(speed),"-w",output,String(text)],{encoding:"utf8",timeout:timeoutMs,maxBuffer:1024*1024,windowsHide:true});if(r.error)throw r.error;if(r.status!==0)throw new Error("eSpeak NG failed: "+String(r.stderr||"").slice(0,400));if(!fs.existsSync(output))throw new Error("eSpeak NG did not create a WAV file");return {wavBuffer:fs.readFileSync(output),...describe(),voiceId:selectedVoice,generationParams:{baseSpeed,speed,rate}};}
  finally{fs.rmSync(dir,{recursive:true,force:true});}
 }};
}
module.exports={createEspeakNgAdapter};
