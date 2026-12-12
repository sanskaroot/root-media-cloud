const {sha}=require("./approval-receipts");
function chapterPayload(film,chapterId){
 const chapter=(film.chapters||[]).find(c=>c.id===chapterId);if(!chapter)throw new Error("Unknown chapter");
 const sceneIds=new Set(chapter.scenes.map(s=>s.id));
 return {filmId:film.id,style:film.style,resolution:film.resolution,chapter,voiceLines:(film.voice?.lines||[]).filter(l=>sceneIds.has(l.sceneId)),stills:(film.stills?.items||[]).filter(s=>sceneIds.has(s.sceneId))};
}
function chapterInputSha256(film,chapterId){return sha(chapterPayload(film,chapterId));}
function isChapterRenderCurrent(film,receipt){if(!receipt||receipt.status!=="complete"||!receipt.outputAssetId||!receipt.outputSha256)return false;try{return receipt.inputSha256===chapterInputSha256(film,receipt.chapterId);}catch{return false;}}
module.exports={chapterPayload,chapterInputSha256,isChapterRenderCurrent};
