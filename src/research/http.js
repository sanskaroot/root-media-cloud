const ALLOWED_HOSTS=new Set(["api.openalex.org","api.crossref.org","en.wikipedia.org"]);
const MAX_RESPONSE_BYTES=1024*1024;
function validateProviderUrl(raw){const u=new URL(raw);if(u.protocol!=="https:"||!ALLOWED_HOSTS.has(u.hostname)||u.username||u.password)throw new Error("Research URL is outside the HTTPS provider allowlist");return u;}
async function fetchJson(raw,fetchImpl=fetch,{timeoutMs=10000,maxBytes=MAX_RESPONSE_BYTES}={}){
 const url=validateProviderUrl(raw);let last;
 for(let attempt=0;attempt<3;attempt++){
  try{
   const response=await fetchImpl(url.toString(),{method:"GET",redirect:"error",signal:AbortSignal.timeout(timeoutMs),headers:{"accept":"application/json","user-agent":"Sanskaroot-FilmStudio/1.0 (research metadata adapter)"}});
   if(response.url){const finalUrl=validateProviderUrl(response.url);if(finalUrl.hostname!==url.hostname)throw new Error("Provider redirect host mismatch");}
   if(response.status===429||response.status>=500){if(attempt<2){await new Promise(r=>setTimeout(r,250*(2**attempt)));continue;}throw new Error("Research provider temporarily unavailable: HTTP "+response.status);}
   if(!response.ok)throw new Error("Research provider HTTP "+response.status);
   const length=Number(response.headers?.get?.("content-length")||0);if(length>maxBytes)throw new Error("Research provider response exceeds size limit");
   const text=await response.text();if(Buffer.byteLength(text,"utf8")>maxBytes)throw new Error("Research provider response exceeds size limit");
   const type=response.headers?.get?.("content-type")||"";if(type&&!type.toLowerCase().includes("json"))throw new Error("Research provider returned non-JSON content");
   return JSON.parse(text);
  }catch(e){last=e;if(attempt===2)break;if(e.name==="AbortError"||e.name==="TimeoutError"||e.name==="TypeError"){await new Promise(r=>setTimeout(r,250*(2**attempt)));continue;}throw e;}
 }
 throw last||new Error("Research provider request failed");
}
module.exports={ALLOWED_HOSTS,MAX_RESPONSE_BYTES,validateProviderUrl,fetchJson};
