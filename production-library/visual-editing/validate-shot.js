#!/usr/bin/env node
const fs=require("node:fs");
const [manifestPath,assetManifestPath]=process.argv.slice(2);
if(!manifestPath||!assetManifestPath){console.error("usage: validate-shot.js manifest.json asset-manifest.json");process.exit(2);}
const m=JSON.parse(fs.readFileSync(manifestPath,"utf8"));
const a=JSON.parse(fs.readFileSync(assetManifestPath,"utf8"));
const fail=(s)=>{throw new Error(s)};
const id=/^[a-z][a-z0-9_-]{2,63}$/;
if(m.schema_version!=="1.0.0"||m.kind!=="visual_editing_shot_manifest")fail("unsupported manifest");
if(!m.canvas||![m.canvas.width,m.canvas.height,m.canvas.fps].every(Number.isFinite))fail("invalid canvas");
if(!Array.isArray(m.shots)||!m.shots.length)fail("shots required");
const assets=new Map((a.assets||[]).map(x=>[x.asset_id,x]));
const seen=new Set(); let previousStart=-1, previousEnd=0;
for(const s of m.shots){
 if(!id.test(s.shot_id||"")||!id.test(s.scene_id||""))fail("invalid shot/scene id");
 if(seen.has(s.shot_id))fail("duplicate shot id"); seen.add(s.shot_id);
 if(!Number.isFinite(s.start)||s.start<0||!Number.isFinite(s.duration)||s.duration<=0||s.duration>600)fail("invalid timing");
 if(s.start<previousStart)fail("shots must be ordered by start"); if(s.start<previousEnd)fail("shot timeline overlap"); previousStart=s.start; previousEnd=s.start+s.duration;
 if(!Array.isArray(s.source_asset_ids)||!s.source_asset_ids.length)fail("source assets required");
 for(const aid of s.source_asset_ids){const asset=assets.get(aid);if(!asset)fail("missing source asset: "+aid);if(asset.rights_review_status==="rejected")fail("rejected source asset: "+aid);}
 if(!Array.isArray(s.visuals)||!s.visuals.length)fail("visual treatment required");
 for(const v of s.visuals){
  if(!["transition","lower_third","pip","b_roll","diagram","manim"].includes(v.kind))fail("unsupported visual kind");
  if(v.asset_id){const asset=assets.get(v.asset_id);if(!asset)fail("missing visual asset: "+v.asset_id);if(asset.rights_review_status==="rejected")fail("rejected visual asset: "+v.asset_id);}
  if(v.duration!==undefined&&(!Number.isFinite(v.duration)||v.duration<=0||v.duration>s.duration))fail("visual duration exceeds shot");
  if(v.kind==="lower_third"&&(!v.text||!v.position))fail("lower third requires text and position");
  if(v.kind==="pip"&&(!v.asset_id||!v.position))fail("PIP requires asset and position");
  if(v.kind==="transition"&&(!v.duration||v.duration>s.duration/2))fail("transition duration must fit half shot");
 }
}
console.log(JSON.stringify({valid:true,shot_count:m.shots.length,asset_count:assets.size}));
