const {fetchJson}=require("../http");const {makeSource}=require("../source-normalize");
async function searchCrossref(topic,{fetchImpl=fetch,accessedAt=new Date().toISOString(),limit=10}={}){
 const url=new URL("https://api.crossref.org/works");url.searchParams.set("query.bibliographic",topic);url.searchParams.set("rows",String(Math.min(Math.max(limit,1),10)));url.searchParams.set("select","DOI,title,publisher,published,author,URL,type");
 const data=await fetchJson(url.toString(),fetchImpl);return (data.message?.items||[]).map(w=>{const doi=w.DOI?"https://doi.org/"+w.DOI:w.URL;if(!doi||!String(w.title?.[0]||"").trim())return null;const date=w.published?.["date-parts"]?.[0]?.join("-");const author=w.author?.[0]?[w.author[0].given,w.author[0].family].filter(Boolean).join(" "):undefined;return makeSource({url:doi,title:w.title?.[0],publisher:w.publisher,author,publishedAt:date,sourceKind:"academic",provider:"crossref",accessedAt,reliabilityNotes:"bibliographic metadata only; verify publisher source before factual use"});}).filter(Boolean);
}
module.exports={searchCrossref};
