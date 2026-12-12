function groupPhonemeAlignmentsToWords(text,alignments,sampleRate){
 if(!Array.isArray(alignments)||!alignments.length||!Number.isInteger(sampleRate)||sampleRate<=0)throw new Error("Phoneme alignments and sample rate are required");
 const words=String(text||"").trim().split(/\s+/u).filter(Boolean);const groups=[];let current=[];
 const isBoundary=a=>a.wordBoundary===true||a.phoneme===" "||a.phoneme==="_"||a.phoneme==="|";
 for(const a of alignments){if(isBoundary(a)){if(current.length){groups.push(current);current=[];}continue;}if(!Number.isFinite(a.startSample)||!Number.isFinite(a.endSample)||a.startSample<0||a.endSample<=a.startSample)throw new Error("Invalid phoneme sample alignment");current.push(a);}
 if(current.length)groups.push(current);
 if(groups.length!==words.length)throw new Error("Phoneme word boundaries do not match the source text word count");
 return groups.map((g,i)=>{const startMs=Math.floor(Math.min(...g.map(x=>x.startSample))*1000/sampleRate);const endMs=Math.ceil(Math.max(...g.map(x=>x.endSample))*1000/sampleRate);if(endMs<=startMs)throw new Error("Mapped word alignment has no duration");return {word:words[i],startMs,endMs};});
}
function piperSamplesToWordTimings(text,phonemeAlignments,sampleRate){
 if(!Array.isArray(phonemeAlignments)||!phonemeAlignments.length)throw new Error("Piper phoneme alignments are unavailable");
 let cursor=0;const timed=[];
 for(const item of phonemeAlignments){const count=Number(item.numSamples??item.num_samples);if(!Number.isInteger(count)||count<0)throw new Error("Invalid Piper phoneme sample count");const startSample=cursor,endSample=cursor+count;cursor=endSample;const phoneme=String(item.phoneme??"");if(["^","$","BOS","EOS"].includes(phoneme)||count===0)continue;timed.push({phoneme,startSample,endSample,wordBoundary:phoneme===" "||phoneme==="_"});}
 return groupPhonemeAlignmentsToWords(text,timed,sampleRate);
}
module.exports={groupPhonemeAlignmentsToWords,piperSamplesToWordTimings};
