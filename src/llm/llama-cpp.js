const fs=require("node:fs");const crypto=require("node:crypto");const {spawnSync}=require("node:child_process");const {validateSchema}=require("../film/schema-validator");
function hashFile(file){return new Promise((resolve,reject)=>{const h=crypto.createHash("sha256");const stream=fs.createReadStream(file);stream.on("data",d=>h.update(d));stream.on("error",reject);stream.on("end",()=>resolve(h.digest("hex")));});}
function extractJson(output){const start=output.indexOf("{"),end=output.lastIndexOf("}");if(start<0||end<start)throw new Error("Local model output did not contain a JSON object");return JSON.parse(output.slice(start,end+1));}
function createLlamaCppAdapter({command,commandArgs=[],modelPath,modelSha256,threads=1,contextSize=4096,timeoutMs=180000}){
 if(!command||!modelPath||!/^([a-f0-9]{64})$/u.test(modelSha256||""))throw new Error("Pinned llama.cpp command, model path and SHA-256 are required");
 return {id:"llama-cpp-cpu",version:"configured-pinned",async generateStructured({prompt,schema,maxTokens=1200}){
  if(!fs.existsSync(modelPath))throw new Error("Local model file is missing");
  const actual=await hashFile(modelPath);if(actual!==modelSha256)throw new Error("Local model SHA-256 mismatch");
  const schemaText=JSON.stringify(schema);
  const fullPrompt=prompt+"\nReturn exactly one JSON object matching this schema. Do not add markdown or unsupported facts. Schema: "+schemaText;
  const args=[...commandArgs,"-m",modelPath,"-p",fullPrompt,"-n",String(maxTokens),"-t",String(threads),"-c",String(contextSize),"--temp","0.2","--simple-io","--no-display-prompt","--single-turn","--json-schema",schemaText];
  const result=spawnSync(command,args,{encoding:"utf8",timeout:timeoutMs,maxBuffer:4*1024*1024,windowsHide:true});
  if(result.error)throw result.error;if(result.status!==0)throw new Error("llama.cpp exited with status "+result.status+": "+String(result.stderr||"").slice(0,500));
  const data=extractJson(result.stdout||"");const errors=validateSchema(data,schema,schema,"$",[]);if(errors.length)throw new Error("Local model JSON failed schema validation: "+JSON.stringify(errors.slice(0,8)));
  return data;
 }};
}
module.exports={hashFile,extractJson,createLlamaCppAdapter};
