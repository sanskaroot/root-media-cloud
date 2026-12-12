import {createHash} from "node:crypto";
import {readFile} from "node:fs/promises";
import {inspectWavFile,assertAudioQc} from "./audio-qc.js";
import {validateWordTimings} from "./alignment.js";
export async function createVoiceLineReceipt({lineId,audioPath,engine,model=null,voiceId,wordTimings=null}){
 if(!/^[a-zA-Z0-9_-]{1,80}$/.test(lineId))throw new Error("Invalid lineId");
 const metrics=await inspectWavFile(audioPath);assertAudioQc(metrics);
 const audio=await readFile(audioPath),timing=validateWordTimings(wordTimings,metrics.durationMs);
 return {lineId,audio:{path:audioPath,sha256:createHash("sha256").update(audio).digest("hex"),...metrics},engine:{id:engine.id,version:engine.version,license:engine.license},model,voiceId,alignmentStatus:timing.valid?"verified":"pending",wordTimings:timing.valid?wordTimings:[],stageStatus:timing.valid?"complete":"partial"};
}
