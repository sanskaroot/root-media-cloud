const crypto=require("node:crypto");
function parseWav(input){
 const b=Buffer.isBuffer(input)?input:Buffer.from(input);if(b.length<44||b.toString("ascii",0,4)!=="RIFF"||b.toString("ascii",8,12)!=="WAVE")throw new Error("Invalid RIFF/WAVE audio");
 let offset=12,fmt=null,data=null;
 while(offset+8<=b.length){const id=b.toString("ascii",offset,offset+4);const size=b.readUInt32LE(offset+4);const start=offset+8,end=start+size;if(end>b.length)throw new Error("Truncated WAV chunk");
  if(id==="fmt "){if(size<16)throw new Error("Invalid WAV fmt chunk");fmt={format:b.readUInt16LE(start),channels:b.readUInt16LE(start+2),sampleRate:b.readUInt32LE(start+4),byteRate:b.readUInt32LE(start+8),blockAlign:b.readUInt16LE(start+12),bitsPerSample:b.readUInt16LE(start+14)};}
  if(id==="data")data={start,end,size};
  offset=end+(size%2);
 }
 if(!fmt||!data)throw new Error("WAV is missing fmt or data chunk");if(fmt.format!==1||fmt.bitsPerSample!==16)throw new Error("Only PCM16 WAV is supported by voice QC");
 if(fmt.channels!==1)throw new Error("Voice WAV must be mono");if(fmt.sampleRate<8000||fmt.sampleRate>96000)throw new Error("Unsupported voice sample rate");
 if(data.size===0||data.size%2!==0)throw new Error("WAV data chunk is empty or misaligned");
 const sampleCount=data.size/2;let peak=0,sum=0,silent=0,clipped=0;
 for(let i=data.start;i<data.end;i+=2){const v=b.readInt16LE(i)/32768;const a=Math.abs(v);if(a>peak)peak=a;sum+=v*v;if(a<0.001)silent++;if(a>=0.999)clipped++;}
 const rms=Math.sqrt(sum/sampleCount);const durationMs=sampleCount*1000/fmt.sampleRate;
 return {sampleRate:fmt.sampleRate,channels:fmt.channels,bitsPerSample:fmt.bitsPerSample,sampleCount,durationMs:Math.round(durationMs),peak,rmsDbfs:rms?20*Math.log10(rms):-120,silenceRatio:silent/sampleCount,clippedSamples:clipped,audioSha256:crypto.createHash("sha256").update(b).digest("hex")};
}
function validateVoiceWav(input,{minDurationMs=100,maxSilenceRatio=0.85}={}){const report=parseWav(input);const errors=[];if(report.durationMs<minDurationMs)errors.push("Audio is shorter than minimum duration");if(report.peak===0||report.silenceRatio>maxSilenceRatio)errors.push("Audio is silent or mostly silent");if(report.clippedSamples>0)errors.push("Audio contains clipped samples");return {valid:errors.length===0,errors,...report};}
module.exports={parseWav,validateVoiceWav};
