"use strict";
const fs=require("node:fs");
const path=require("node:path");
const {validateManifest}=require("../asset-library/validate-manifest");
const ID=/^[a-z][a-z0-9_-]{2,63}$/;
function fail(m){throw new Error(m)}
function record(v){return v!==null&&typeof v==="object"&&!Array.isArray(v)}
function validateCharacterManifest(doc,assetManifest,assetBaseDir=process.cwd()){
  const assetReport=validateManifest(assetManifest,assetBaseDir);
  if(!record(doc)||doc.schema_version!=="1.0.0"||doc.kind!=="character_manifest"||!Array.isArray(doc.characters)||doc.characters.length<1||doc.characters.length>500)fail("invalid character manifest contract");
  const assets=new Map(assetManifest.assets.map(a=>[a.asset_id,a])),ids=new Set();
  for(let i=0;i<doc.characters.length;i++){
    const c=doc.characters[i],label="character["+i+"]";
    if(!record(c))fail(label+" must be an object");
    const allowed=["character_id","display_name","style","primary_asset_id","expression_asset_ids","allowed_scene_roles"];
    for(const k of Object.keys(c))if(!allowed.includes(k))fail(label+": unexpected property "+k);
    for(const k of allowed)if(!Object.prototype.hasOwnProperty.call(c,k))fail(label+": missing "+k);
    if(typeof c.character_id!=="string"||!ID.test(c.character_id))fail(label+": invalid character_id");
    if(ids.has(c.character_id))fail(label+": duplicate character_id");ids.add(c.character_id);
    if(typeof c.display_name!=="string"||!c.display_name.trim()||c.display_name.length>120)fail(label+": invalid display_name");
    if(!["2d_vector","2d_illustration","3d_reference"].includes(c.style))fail(label+": invalid style");
    const refs=[c.primary_asset_id,...(Array.isArray(c.expression_asset_ids)?c.expression_asset_ids:[])];
    if(!Array.isArray(c.expression_asset_ids)||c.expression_asset_ids.length>32||new Set(c.expression_asset_ids).size!==c.expression_asset_ids.length)fail(label+": invalid expression_asset_ids");
    for(const id of refs){if(typeof id!=="string"||!ID.test(id))fail(label+": invalid asset reference");const a=assets.get(id);if(!a)fail(label+": unknown asset reference "+id);if(a.role!=="character")fail(label+": referenced asset must have character role");if(a.rights_review_status==="rejected")fail(label+": rejected asset cannot be referenced")}
    if(!Array.isArray(c.allowed_scene_roles)||c.allowed_scene_roles.length<1||new Set(c.allowed_scene_roles).size!==c.allowed_scene_roles.length||!c.allowed_scene_roles.every(x=>["chapter_opening","concept_explanation"].includes(x)))fail(label+": invalid allowed_scene_roles");
  }
  return {valid:true,character_count:doc.characters.length,asset_count:assetReport.asset_count};
}
function main(argv){const cf=argv[2],mf=argv[3];if(!cf||!mf)fail("usage: node validate-character.js <character-manifest.json> <asset-manifest.json>");const cd=path.resolve(cf),md=path.resolve(mf);const report=validateCharacterManifest(JSON.parse(fs.readFileSync(cd,"utf8")),JSON.parse(fs.readFileSync(md,"utf8")),path.dirname(md));process.stdout.write(JSON.stringify(report)+"\n")}
if(require.main===module){try{main(process.argv)}catch(e){process.stderr.write(JSON.stringify({valid:false,error:e.message})+"\n");process.exitCode=1}}
module.exports={validateCharacterManifest};
