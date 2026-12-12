export function validateWordTimings(words,durationMs){
 if(!Array.isArray(words)||words.length===0)return {valid:false,reason:"word timings are absent"};
 if(!Number.isFinite(durationMs)||durationMs<=0)return {valid:false,reason:"measured audio duration is required"};
 let end=0;
 for(const [i,w] of words.entries()){
  if(!w||typeof w.text!=="string"||!w.text.trim())return {valid:false,reason:`word ${i} has no text`};
  if(!Number.isFinite(w.startMs)||!Number.isFinite(w.endMs)||w.startMs<0||w.endMs<=w.startMs||w.endMs>durationMs)return {valid:false,reason:`word ${i} has invalid bounds`};
  if(w.startMs<end)return {valid:false,reason:`word ${i} overlaps or is out of order`};end=w.endMs;
 }
 return {valid:true,count:words.length,coverageMs:words.at(-1).endMs-words[0].startMs};
}
export function voiceLineStatus({audioReceipt,wordTimings,durationMs}){if(!audioReceipt?.sha256||!Number.isFinite(durationMs)||durationMs<=0)return "pending";return validateWordTimings(wordTimings,durationMs).valid?"complete":"partial";}
