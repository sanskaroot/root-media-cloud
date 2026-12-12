const fs=require("node:fs");const path=require("node:path");
const TYPES=["title-card","narration-still","map-pan","timeline","quote-card","stat-counter","compare-split","outro-card"];
function schemaFor(type,root=process.cwd()){if(!TYPES.includes(type))return null;const file=path.join(root,"schema","scene-types",type+".schema.json");return JSON.parse(fs.readFileSync(file,"utf8"));}
module.exports={TYPES,schemaFor};
