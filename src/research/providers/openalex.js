const {fetchJson}=require("../http");const {makeSource}=require("../source-normalize");
async function searchOpenAlex(topic,{fetchImpl=fetch,accessedAt=new Date().toISOString(),limit=10}={}){
 const url=new URL("https://api.openalex.org/works");url.searchParams.set("search",topic);url.searchParams.set("per-page",String(Math.min(Math.max(limit,1),10)));url.searchParams.set("select","doi,display_name,publication_year,authorships,primary_location,open_access");
 const data=await fetchJson(url.toString(),fetchImpl);return (data.results||[]).map(w=>{const landing=w.primary_location?.landing_page_url;const sourceUrl=w.doi||landing||w.id;if(!sourceUrl||!/^https?:\/\//u.test(sourceUrl)||!String(w.display_name||"").trim())return null;const author=w.authorships?.[0]?.author?.display_name;return makeSource({url:sourceUrl,title:w.display_name,publisher:w.primary_location?.source?.display_name||"OpenAlex indexed work",author,publishedAt:w.publication_year?String(w.publication_year):undefined,sourceKind:"academic",provider:"openalex",accessedAt,reliabilityNotes:"metadata discovery only; verify publisher source before factual use"});}).filter(Boolean);
}
module.exports={searchOpenAlex};
