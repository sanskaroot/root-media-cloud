const {fetchJson}=require("../http");const {makeSource}=require("../source-normalize");
async function searchWikimedia(topic,{fetchImpl=fetch,accessedAt=new Date().toISOString(),limit=5}={}){
 const url=new URL("https://en.wikipedia.org/w/api.php");url.searchParams.set("action","query");url.searchParams.set("list","search");url.searchParams.set("srsearch",topic);url.searchParams.set("srlimit",String(Math.min(Math.max(limit,1),5)));url.searchParams.set("format","json");url.searchParams.set("utf8","1");
 const data=await fetchJson(url.toString(),fetchImpl);return (data.query?.search||[]).map(item=>{const slug=encodeURIComponent(item.title.replace(/ /gu,"_"));return makeSource({url:"https://en.wikipedia.org/wiki/"+slug,title:item.title,publisher:"Wikipedia / Wikimedia Foundation",sourceKind:"reference",provider:"wikimedia",accessedAt,reliabilityNotes:"discovery/reference only; follow citations to independent primary sources"});});
}
module.exports={searchWikimedia};
