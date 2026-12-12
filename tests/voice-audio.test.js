import test from "node:test";
import assert from "node:assert/strict";
import { mkdtemp, writeFile, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { inspectWavBuffer, inspectWavFile, assertAudioQc } from "../src/voice/audio-qc.js";
import { validateWordTimings, voiceLineStatus } from "../src/voice/alignment.js";
import { VOICE_ENGINES, getVoiceEngine } from "../src/voice/engine-registry.js";
import { createVoiceLineReceipt } from "../src/voice/line-receipt.js";

function wav(samples, { rate=22050, channels=1 }={}) {
 const data=Buffer.alloc(samples.length*2);
 samples.forEach((v,i)=>data.writeInt16LE(v,i*2));
 const b=Buffer.alloc(44+data.length);
 b.write("RIFF",0);b.writeUInt32LE(36+data.length,4);b.write("WAVE",8);
 b.write("fmt ",12);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(channels,22);
 b.writeUInt32LE(rate,24);b.writeUInt32LE(rate*channels*2,28);b.writeUInt16LE(channels*2,32);b.writeUInt16LE(16,34);
 b.write("data",36);b.writeUInt32LE(data.length,40);data.copy(b,44);return b;
}
test("PCM WAV inspection measures duration, peak and silence",()=>{
 const m=inspectWavBuffer(wav([0,1000,-1000,2000]));
 assert.equal(m.sampleRate,22050);assert.equal(m.sampleFrames,4);assert.equal(m.durationMs,0);
 assert.ok(m.peak>0);assert.ok(m.silenceRatio<1);
});
test("audio QC rejects silence and clipping",()=>{
 const silent=inspectWavBuffer(wav(new Array(4410).fill(0)));
 assert.throws(()=>assertAudioQc(silent),/predominantly silent/);
 const clipped=inspectWavBuffer(wav([32767,...new Array(4409).fill(0)]));
 assert.throws(()=>assertAudioQc(clipped),/clipped peak/);
});
test("audio QC rejects malformed and truncated WAV",()=>{
 assert.throws(()=>inspectWavBuffer(Buffer.from("no")),/too short/);
 const b=wav([1,2,3]);b.writeUInt32LE(9999,4);
 assert.throws(()=>inspectWavBuffer(b),/truncated RIFF/);
});
test("word timings must be ordered, bounded and positive",()=>{
 assert.equal(validateWordTimings([{text:"नमस्ते",startMs:0,endMs:300}],500).valid,true);
 assert.equal(validateWordTimings([{text:"एक",startMs:0,endMs:300},{text:"दो",startMs:250,endMs:400}],500).valid,false);
 assert.equal(validateWordTimings([],500).valid,false);
 assert.equal(validateWordTimings([{text:"गलत",startMs:10,endMs:10}],500).valid,false);
});
test("audio without verified timings remains PARTIAL, never complete",()=>{
 assert.equal(voiceLineStatus({audioReceipt:{sha256:"a".repeat(64)},durationMs:1200,wordTimings:[]}),"partial");
 assert.equal(voiceLineStatus({audioReceipt:null,durationMs:1200,wordTimings:[]}),"pending");
});
test("candidate registry is explicit and unknown engines fail closed",()=>{
 assert.deepEqual(Object.keys(VOICE_ENGINES),["piper","mithi","espeak"]);
 assert.equal(getVoiceEngine("piper").voice,"hi_IN-rohan-medium");
 assert.throws(()=>getVoiceEngine("unknown"),/Unknown voice engine/);
});
test("line receipt hashes audio and does not invent word timings",async()=>{
 const dir=await mkdtemp(join(tmpdir(),"film-voice-"));
 try {
  const path=join(dir,"line.wav");
  const samples=Array.from({length:22050},(_,i)=>i%100<50?5000:-5000);
  await writeFile(path,wav(samples));
  const receipt=await createVoiceLineReceipt({lineId:"line_01",audioPath:path,engine:getVoiceEngine("espeak"),voiceId:"hi",wordTimings:null});
  assert.match(receipt.audio.sha256,/^[a-f0-9]{64}$/);assert.equal(receipt.audio.durationMs,1000);
  assert.equal(receipt.alignmentStatus,"pending");assert.equal(receipt.stageStatus,"partial");
  assert.equal((await inspectWavFile(path)).sha256,receipt.audio.sha256);
 } finally { await rm(dir,{recursive:true,force:true}); }
});
test("line IDs are bounded and safe",async()=>{
 await assert.rejects(()=>createVoiceLineReceipt({lineId:"../bad",audioPath:"missing.wav",engine:getVoiceEngine("piper"),voiceId:"x"}),/Invalid lineId/);
});
