const fs=require("node:fs");const path=require("node:path");
const {searchOpenAlex}=require("./providers/openalex");const {searchCrossref}=require("./providers/crossref");const {searchWikimedia}=require("./providers/wikimedia");const {dedupeSources}=require("./source-normalize");const {reviseContent}=require("../film/state-machine");const {validateFilm}=require("../film/validate-film");
async function runResearch(film,{fetchImpl=fetch,accessedAt=new Date().toISOString()}={}){
 const topic=film.title;if(!topic||topic.length<3)throw new Error("Film topic/title is required");
 const outcomes=[];const collected=[];
 for(const [provider,fn] of [["openalex",searchOpenAlex],["crossref",searchCrossref],["wikimedia",searchWikimedia]]){
  try{const items=await fn(topic,{fetchImpl,accessedAt});collected.push(...items);outcomes.push({provider,status:"success",resultCount:items.length});}
  catch(e){outcomes.push({provider,status:"failed",resultCount:0,error:String(e.message).slice(0,240)});}
 }
 const sources=dedupeSources([...(film.sources||[]),...collected]);
 const next=reviseContent(film,"research",draft=>{draft.sources=sources;draft.status.research="partial";});
 const report={filmId:film.id,topic,accessedAt,providers:outcomes,sourceCount:sources.length,uniqueSourceCount:new Set(sources.map(s=>s.url)).size,status:sources.length>=5?"candidate-sources-found":"partial",note:"Source discovery only. Research remains partial until claims are extracted, cross-checked and linked."};
 const errors=validateFilm(next);if(errors.length)throw new Error("Research result failed film validation: "+JSON.stringify(errors.slice(0,8)));
 return {film:next,report};
}
function safeFilmPath(file){const base=path.resolve("films")+path.sep;const resolved=path.resolve(file);if(!resolved.startsWith(base)||path.basename(resolved)!=="film.json")throw new Error("Only films/<film-id>/film.json may be updated");return resolved;}
async function main(file){const resolved=safeFilmPath(file);const original=JSON.parse(fs.readFileSync(resolved,"utf8"));const before=validateFilm(original);if(before.length)throw new Error("Input film is invalid: "+JSON.stringify(before.slice(0,8)));const result=await runResearch(original);const tmp=resolved+".tmp";fs.writeFileSync(tmp,JSON.stringify(result.film,null,2)+"\n",{flag:"wx"});fs.renameSync(tmp,resolved);const reportPath=path.join(path.dirname(resolved),"research-report.json");fs.writeFileSync(reportPath,JSON.stringify(result.report,null,2)+"\n");console.log(JSON.stringify(result.report,null,2));}
if(require.main===module){const file=process.argv[2];if(!file){console.error("Usage: node src/research/run-research.js films/<film-id>/film.json");process.exit(2);}main(file).catch(e=>{console.error(e.message);process.exit(1);});}
module.exports={runResearch,safeFilmPath};
