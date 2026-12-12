const fs=require("node:fs");const crypto=require("node:crypto");
function hashFile(file){return new Promise((resolve,reject)=>{const h=crypto.createHash("sha256");const s=fs.createReadStream(file);s.on("data",d=>h.update(d));s.on("error",reject);s.on("end",()=>resolve(h.digest("hex")));});}
module.exports={hashFile};
