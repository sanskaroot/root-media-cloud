#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { inspectWavBuffer, assertAudioQc } from "../src/voice/audio-qc.js";

const require=createRequire(import.meta.url);
const {createEspeakNgAdapter}=require("../src/voice/engines/espeak-ng.js");
const here=path.dirname(fileURLToPath(import.meta.url));
const arg=process.argv.indexOf("--out");
const out=arg>=0?path.resolve(process.argv[arg+1]||""):path.resolve(here,"../.voice-preflight");
fs.mkdirSync(out,{recursive:true});
const report={schemaVersion:1,mode:"no-download-cpu-preflight",status:"PENDING",engine:"espeak-ng",syntheticOnly:true,downloads:false,installations:false,workerCount:1,samples:[],limitations:["This checks only an already-installed eSpeak NG runtime; it does not complete the three-engine bakeoff.","Word-level alignment is unavailable from this adapter and must not be fabricated.","No human Hindi listening or production license approval is implied."]};
const command=process.env.ESPEAK_NG_BIN||"espeak-ng";
const version=spawnSync(command,["--version"],{encoding:"utf8",timeout:10000});
if(version.error||version.status!==0){
 report.status="SKIPPED_RUNTIME_NOT_INSTALLED";
 report.reason="eSpeak NG executable is not already installed; no installation or download was attempted.";
 fs.writeFileSync(path.join(out,"voice-preflight-report.json"),JSON.stringify(report,null,2)+"\n");
 console.log("VOICE_PREFLIGHT=SKIPPED_RUNTIME_NOT_INSTALLED");
 process.exit(0);
}
const voices=spawnSync(command,["--voices=hi"],{encoding:"utf8",timeout:10000});
if(voices.status!==0||!/(^|\\s)hi(\\s|$)/m.test((voices.stdout||"")+"\n"+(voices.stderr||""))){
 report.status="SKIPPED_HINDI_VOICE_UNAVAILABLE";
 report.engineVersion=(version.stdout||version.stderr||"").trim().split(/\r?\n/u)[0];
 report.reason="eSpeak NG is installed but its Hindi voice was not confirmed; no substitution was attempted.";
 fs.writeFileSync(path.join(out,"voice-preflight-report.json"),JSON.stringify(report,null,2)+"\n");
 console.log("VOICE_PREFLIGHT=SKIPPED_HINDI_VOICE_UNAVAILABLE");
 process.exit(0);
}
const adapter=createEspeakNgAdapter({command,voiceId:"hi",licenseStatus:"review_required"});
report.engineVersion=adapter.version;
report.voiceId="hi";
const lines=[
 ["neutral","नमस्ते बच्चों, आज हम एक नई कहानी सुनेंगे।"],
 ["compound","सच्चाई और आत्मविश्वास जीवन को मजबूत बनाते हैं।"],
 ["names","आरव, मीरा और चंद्रगुप्त की कहानी ध्यान से सुनिए।"],
 ["numbers","एक, दो, तीन और इक्कीस दीपक आँगन में जल रहे हैं।"],
 ["long","जब कठिन समय आता है, तब धैर्य, समझदारी और मिल-जुलकर काम करने की आदत हमें सही रास्ता दिखाती है।"]
];
for(let i=0;i<lines.length;i++){
 const [kind,text]=lines[i];
 const result=await adapter.synthesize({text,rate:1});
 const metrics=inspectWavBuffer(result.wavBuffer);
 const qc=assertAudioQc(metrics,{minDurationMs:100,maxDurationMs:30000,maxSilenceRatio:0.98});
 const filename=String(i+1).padStart(2,"0")+"-"+kind+".wav";
 fs.writeFileSync(path.join(out,filename),result.wavBuffer);
 const {createHash}=await import("node:crypto");
 report.samples.push({kind,filename,characters:text.length,bytes:result.wavBuffer.length,sha256:createHash("sha256").update(result.wavBuffer).digest("hex"),metrics,qc:qc.passed?"PASS":"FAIL",alignmentStatus:"unavailable"});
}
report.status="SAMPLES_GENERATED_REVIEW_REQUIRED";
report.sampleCount=report.samples.length;
fs.writeFileSync(path.join(out,"voice-preflight-report.json"),JSON.stringify(report,null,2)+"\n");
console.log("VOICE_PREFLIGHT=SAMPLES_GENERATED_REVIEW_REQUIRED");
console.log("VOICE_PREFLIGHT_SAMPLES="+report.samples.length);
