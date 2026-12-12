import { createHash } from "node:crypto";
import { readFile } from "node:fs/promises";
function fail(message) { throw new Error(`AUDIO_QC: ${message}`); }
export function inspectWavBuffer(buffer) {
  if (!Buffer.isBuffer(buffer) || buffer.length < 44) fail("WAV is missing or too short");
  if (buffer.toString("ascii", 0, 4) !== "RIFF" || buffer.toString("ascii", 8, 12) !== "WAVE") fail("invalid RIFF/WAVE header");
  const declaredSize = buffer.readUInt32LE(4) + 8;
  if (declaredSize > buffer.length) fail("truncated RIFF payload");
  let offset = 12, format = null, data = null;
  while (offset + 8 <= declaredSize) {
    const id = buffer.toString("ascii", offset, offset + 4), size = buffer.readUInt32LE(offset + 4);
    const start = offset + 8, end = start + size;
    if (end > declaredSize) fail(`truncated ${id} chunk`);
    if (id === "fmt ") { if (size < 16) fail("invalid fmt chunk"); format = { audioFormat: buffer.readUInt16LE(start), channels: buffer.readUInt16LE(start + 2), sampleRate: buffer.readUInt32LE(start + 4), blockAlign: buffer.readUInt16LE(start + 12), bitsPerSample: buffer.readUInt16LE(start + 14) }; }
    else if (id === "data") data = { start, size };
    offset = end + (size % 2);
  }
  if (!format || !data) fail("fmt or data chunk missing");
  if (format.audioFormat !== 1 || ![8,16,24,32].includes(format.bitsPerSample)) fail("only integer PCM WAV is supported");
  if (!format.channels || !format.sampleRate || !format.blockAlign || !data.size || data.size % format.blockAlign) fail("empty or invalid audio stream");
  const sampleFrames = data.size / format.blockAlign, bytes = format.bitsPerSample / 8;
  let peak = 0, nonSilent = 0, count = 0;
  for (let p=data.start; p<data.start+data.size; p+=bytes) {
    let v;
    if(bytes===1) v=(buffer[p]-128)/128;
    else if(bytes===2) v=buffer.readInt16LE(p)/32768;
    else if(bytes===3){let n=buffer[p]|(buffer[p+1]<<8)|(buffer[p+2]<<16);if(n&0x800000)n|=0xff000000;v=n/8388608;}
    else v=buffer.readInt32LE(p)/2147483648;
    const a=Math.abs(v); peak=Math.max(peak,a); if(a>0.001) nonSilent++; count++;
  }
  return {codec:"pcm",channels:format.channels,sampleRate:format.sampleRate,bitsPerSample:format.bitsPerSample,sampleFrames,durationMs:Math.round(sampleFrames/format.sampleRate*1000),peak,clippedSamples:peak>=0.999?1:0,silenceRatio:count?1-nonSilent/count:1};
}
export async function inspectWavFile(path){const b=await readFile(path);return {...inspectWavBuffer(b),bytes:b.length,sha256:createHash("sha256").update(b).digest("hex")};}
export function assertAudioQc(m,{minDurationMs=100,maxDurationMs=120000,maxSilenceRatio=0.98}={}){if(m.durationMs<minDurationMs||m.durationMs>maxDurationMs)fail("duration outside configured bounds");if(m.clippedSamples!==0)fail("clipped peak detected");if(m.silenceRatio>maxSilenceRatio)fail("audio is predominantly silent");return {passed:true,checks:["duration","no-clipping","non-silent"],metrics:m};}
