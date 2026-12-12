"use strict";
const fs=require("node:fs");
const path=require("node:path");
const {validateManifest}=require("../asset-library/validate-manifest");
const ID=/^[a-z][a-z0-9_-]{2,63}$/;
const ENVIRONMENTS=["forest","jungle","village","city","classroom","office","temple","abstract","other"];
function fail(m){throw new Error(m)}
function record(v){return v!==null&&typeof v==="object"&&!Array.isArray(v)}
function validateBackgroundManifest(doc,assetManifest,assetBaseDir=process.cwd()){
  const assetReport=validateManifest(assetManifest,assetBaseDir);
  if(!record(doc)||doc.schema_version!=="1.0.0"||doc.kind!=="background_manifest"||!Array.isArray(doc.backgrounds)||doc.backgrounds.length<1||doc.backgrounds.length>500)fail("invalid background manifest contract");
  const assets=new Map(assetManifest.assets.map(a=>[a.asset_id,a])),ids=new Set();
  for(let i=0;i<doc.backgrounds.length;i++){
    const b=doc.backgrounds[i],label="background["+i+"]";
    if(!record(b))fail(label+" must be an object");
    const allowed=["background_id","display_name","environment_type","layers"];
    for(const k of Object.keys(b))if(!allowed.includes(k))fail(label+": unexpected property "+k);
    for(const k of allowed)if(!Object.prototype.hasOwnProperty.call(b,k))fail(label+": missing "+k);
    if(typeof b.background_id!=="string"||!ID.test(b.background_id))fail(label+": invalid background_id");
    if(ids.has(b.background_id))fail(label+": duplicate background_id");ids.add(b.background_id);
    if(typeof b.display_name!=="string"||!b.display_name.trim()||b.display_name.length>120)fail(label+": invalid display_name");
    if(!ENVIRONMENTS.includes(b.environment_type))fail(label+": invalid environment_type");
    if(!Array.isArray(b.layers)||b.layers.length<1||b.layers.length>32)fail(label+": invalid layers");
    const orders=new Set(),refs=new Set();
    for(let j=0;j<b.layers.length;j++){
      const layer=b.layers[j],ll=label+".layer["+j+"]";
      if(!record(layer))fail(ll+" must be an object");
      for(const k of Object.keys(layer))if(!["asset_id","layer_order","parallax_factor"].includes(k))fail(ll+": unexpected property "+k);
      for(const k of ["asset_id","layer_order","parallax_factor"])if(!Object.prototype.hasOwnProperty.call(layer,k))fail(ll+": missing "+k);
      if(typeof layer.asset_id!=="string"||!ID.test(layer.asset_id))fail(ll+": invalid asset_id");
      if(refs.has(layer.asset_id))fail(ll+": duplicate layer asset reference");refs.add(layer.asset_id);
      const a=assets.get(layer.asset_id);if(!a)fail(ll+": unknown asset reference "+layer.asset_id);
      if(a.role!=="background")fail(ll+": referenced asset must have background role");
      if(a.rights_review_status==="rejected")fail(ll+": rejected asset cannot be referenced");
      if(!Number.isInteger(layer.layer_order)||layer.layer_order<0||layer.layer_order>=b.layers.length||orders.has(layer.layer_order))fail(ll+": invalid or duplicate layer_order");
      orders.add(layer.layer_order);
      if(typeof layer.parallax_factor!=="number"||!Number.isFinite(layer.parallax_factor)||layer.parallax_factor<0||layer.parallax_factor>1)fail(ll+": parallax_factor must be 0..1");
    }
    for(let j=0;j<b.layers.length;j++)if(!orders.has(j))fail(label+": layer_order must be contiguous");
  }
  return {valid:true,background_count:doc.backgrounds.length,asset_count:assetReport.asset_count};
}
function main(argv){const bf=argv[2],mf=argv[3];if(!bf||!mf)fail("usage: node validate-background.js <background-manifest.json> <asset-manifest.json>");const bd=path.resolve(bf),md=path.resolve(mf);const report=validateBackgroundManifest(JSON.parse(fs.readFileSync(bd,"utf8")),JSON.parse(fs.readFileSync(md,"utf8")),path.dirname(md));process.stdout.write(JSON.stringify(report)+"\n")}
if(require.main===module){try{main(process.argv)}catch(e){process.stderr.write(JSON.stringify({valid:false,error:e.message})+"\n");process.exitCode=1}}
module.exports={validateBackgroundManifest};
