"use strict";
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");
const ID = /^[a-z][a-z0-9_-]{2,63}$/;
const SHA = /^[a-f0-9]{64}$/;
const ROLES = ["character","background","illustration","motion_asset","font","audio","footage","other"];
const MEDIA = ["image/svg+xml","image/png","image/jpeg","application/lottie+json","audio/wav","video/mp4","font/otf","font/ttf"];
const SOURCES = ["original","generated_fixture","user_supplied","third_party","public_domain"];
function fail(message) { throw new Error(message); }
function record(v) { return v !== null && typeof v === "object" && !Array.isArray(v); }
function keys(v, allowed, label) { for (const k of Object.keys(v)) if (!allowed.includes(k)) fail(label + ": unexpected property " + k); }
function required(v, list, label) { for (const k of list) if (!Object.prototype.hasOwnProperty.call(v,k)) fail(label + ": missing " + k); }
function nonblank(v,label,max=1024) { if(typeof v!=="string"||v.trim().length===0||v.length>max) fail(label+": invalid string"); }
function verifyAssetPath(asset, baseDir) {
  if (asset.asset_path === undefined) return false;
  nonblank(asset.asset_path,"asset_path",512);
  if (path.isAbsolute(asset.asset_path) || asset.asset_path.split(/[\\/]/).includes("..")) fail("asset_path must stay within the fixture/base directory");
  const base = fs.realpathSync(baseDir);
  const candidate = path.resolve(base, asset.asset_path);
  const real = fs.realpathSync(candidate);
  if (!real.startsWith(base + path.sep)) fail("asset_path escapes the fixture/base directory");
  const digest = crypto.createHash("sha256").update(fs.readFileSync(real)).digest("hex");
  if (digest !== asset.sha256) fail("asset checksum does not match file bytes");
  return true;
}
function validateManifest(doc, baseDir=process.cwd()) {
  if(!record(doc)) fail("manifest must be an object");
  keys(doc,["schema_version","kind","manifest_id","assets"],"manifest");
  required(doc,["schema_version","kind","manifest_id","assets"],"manifest");
  if(doc.schema_version!=="1.0.0"||doc.kind!=="asset_manifest") fail("unsupported asset manifest contract");
  if(typeof doc.manifest_id!=="string"||!ID.test(doc.manifest_id)) fail("invalid manifest_id");
  if(!Array.isArray(doc.assets)||doc.assets.length<1||doc.assets.length>5000) fail("assets must contain 1..5000 records");
  const ids=new Set();let verifiedFiles=0;
  for(let i=0;i<doc.assets.length;i++){
    const a=doc.assets[i],label="asset["+i+"]";
    if(!record(a)) fail(label+" must be an object");
    keys(a,["asset_id","role","media_type","sha256","source_kind","source_reference","asset_path","license_id","attribution","commercial_use","redistribution_allowed","rights_review_status"],label);
    required(a,["asset_id","role","media_type","sha256","source_kind","source_reference","license_id","commercial_use","redistribution_allowed","rights_review_status"],label);
    if(typeof a.asset_id!=="string"||!ID.test(a.asset_id)) fail(label+": invalid asset_id");
    if(ids.has(a.asset_id)) fail(label+": duplicate asset_id");ids.add(a.asset_id);
    if(!ROLES.includes(a.role)) fail(label+": unsupported role");
    if(!MEDIA.includes(a.media_type)) fail(label+": unsupported media_type");
    if(typeof a.sha256!=="string"||!SHA.test(a.sha256)) fail(label+": invalid sha256");
    if(!SOURCES.includes(a.source_kind)) fail(label+": unsupported source_kind");
    nonblank(a.source_reference,label+".source_reference");
    nonblank(a.license_id,label+".license_id",160);
    if(typeof a.commercial_use!=="boolean"||typeof a.redistribution_allowed!=="boolean") fail(label+": rights flags must be booleans");
    if(!["pending","approved","rejected"].includes(a.rights_review_status)) fail(label+": invalid rights_review_status");
    if((a.commercial_use||a.redistribution_allowed)&&a.rights_review_status!=="approved") fail(label+": commercial use and redistribution require approved rights review");
    if(a.source_kind==="third_party"&&(!a.attribution||a.attribution.trim().length===0)) fail(label+": third-party attribution required");
    if(a.attribution!==undefined&&(typeof a.attribution!=="string"||a.attribution.length>1024)) fail(label+": invalid attribution");
    if(a.asset_path!==undefined&&verifyAssetPath(a,baseDir)) verifiedFiles++;
  }
  return {valid:true,manifest_id:doc.manifest_id,asset_count:doc.assets.length,verified_file_count:verifiedFiles};
}
function main(argv){
  const file=argv[2];if(!file)fail("usage: node validate-manifest.js <manifest.json>");
  const abs=path.resolve(file),doc=JSON.parse(fs.readFileSync(abs,"utf8"));
  const result=validateManifest(doc,path.dirname(abs));
  process.stdout.write(JSON.stringify(result)+"\n");
}
if(require.main===module){try{main(process.argv)}catch(error){process.stderr.write(JSON.stringify({valid:false,error:error.message})+"\n");process.exitCode=1}}
module.exports={validateManifest};
