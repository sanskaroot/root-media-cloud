const crypto=require("node:crypto");
function cleanText(v,max=300){return String(v??"").replace(/\s+/gu," ").trim().slice(0,max);}
function normalizeUrl(raw){const u=new URL(raw);if(!["https:","http:"].includes(u.protocol)||u.username||u.password)throw new Error("Source URL must be HTTP(S) without embedded credentials");u.hash="";u.search="";u.hostname=u.hostname.toLowerCase();u.pathname=u.pathname.replace(/\/$/u,"");return u.toString();}
function stableSourceId(url){return "src-"+crypto.createHash("sha256").update(normalizeUrl(url)).digest("hex").slice(0,16);}
function makeSource({url,title,publisher,author,publishedAt,sourceKind,provider,accessedAt=new Date().toISOString(),reliabilityNotes=""}){
 const normalized=normalizeUrl(url);return {id:stableSourceId(normalized),url:normalized,title:cleanText(title),publisher:cleanText(publisher,160)||"Unknown publisher",...(author?{author:cleanText(author,160)}:{}),...(publishedAt?{publishedAt:cleanText(publishedAt,40)}:{}),accessedAt,claimIds:[],sourceKind,reliabilityNotes:cleanText("provider="+provider+"; "+reliabilityNotes,1000),crossCheckRefs:[]};
}
function dedupeSources(items){const map=new Map();for(const item of items){const key=normalizeUrl(item.url);const old=map.get(key);if(!old)map.set(key,item);else{const providers=new Set([...(old.reliabilityNotes||"").split(";"),...(item.reliabilityNotes||"").split(";")].map(x=>x.trim()).filter(Boolean));old.reliabilityNotes=[...providers].join("; ").slice(0,1000);if(!old.author&&item.author)old.author=item.author;if(!old.publishedAt&&item.publishedAt)old.publishedAt=item.publishedAt;}}return [...map.values()].sort((a,b)=>a.id.localeCompare(b.id));}
module.exports={cleanText,normalizeUrl,stableSourceId,makeSource,dedupeSources};
