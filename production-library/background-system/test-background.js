"use strict";
const assert=require("node:assert/strict");
const path=require("node:path");
const {validateBackgroundManifest}=require("./validate-background");
const assetManifest=require("../character-background-fixtures/asset-manifest.v1.json");
const fixture=path.join(__dirname,"../character-background-fixtures");
const valid=require("./fixtures/background-manifest.v1.json");
let passed=0;
function test(n,f){try{f();passed++;console.log("PASS "+n)}catch(e){console.error("FAIL "+n+": "+e.message);process.exitCode=1}}
function clone(){return JSON.parse(JSON.stringify(valid))}
test("valid background references verified background asset",()=>assert.equal(validateBackgroundManifest(clone(),assetManifest,fixture).background_count,1));
test("rejects missing asset reference",()=>{const d=clone();d.backgrounds[0].layers[0].asset_id="missing-asset";assert.throws(()=>validateBackgroundManifest(d,assetManifest,fixture),/unknown asset reference/)});
test("rejects wrong asset role",()=>{const d=clone();d.backgrounds[0].layers[0].asset_id="character-sample";assert.throws(()=>validateBackgroundManifest(d,assetManifest,fixture),/background role/)});
test("rejects duplicate background IDs",()=>{const d=clone();d.backgrounds.push({...d.backgrounds[0]});assert.throws(()=>validateBackgroundManifest(d,assetManifest,fixture),/duplicate background_id/)});
test("rejects invalid environment type",()=>{const d=clone();d.backgrounds[0].environment_type="exchange-floor";assert.throws(()=>validateBackgroundManifest(d,assetManifest,fixture),/invalid environment_type/)});
test("rejects empty display name",()=>{const d=clone();d.backgrounds[0].display_name=" ";assert.throws(()=>validateBackgroundManifest(d,assetManifest,fixture),/invalid display_name/)});
test("rejects parallax below zero",()=>{const d=clone();d.backgrounds[0].layers[0].parallax_factor=-0.1;assert.throws(()=>validateBackgroundManifest(d,assetManifest,fixture),/parallax_factor must be 0..1/)});
test("rejects parallax above one",()=>{const d=clone();d.backgrounds[0].layers[0].parallax_factor=1.1;assert.throws(()=>validateBackgroundManifest(d,assetManifest,fixture),/parallax_factor must be 0..1/)});
test("rejects duplicate layer order",()=>{const d=clone();d.backgrounds[0].layers.push({asset_id:"background-sample",layer_order:0,parallax_factor:0.5});assert.throws(()=>validateBackgroundManifest(d,assetManifest,fixture),/duplicate layer asset reference|invalid or duplicate layer_order/)});
test("rejects non-contiguous layer order",()=>{const d=clone();d.backgrounds[0].layers=[{asset_id:"background-sample",layer_order:1,parallax_factor:0.5}];assert.throws(()=>validateBackgroundManifest(d,assetManifest,fixture),/invalid or duplicate layer_order|contiguous/)});
test("rejects unknown background property",()=>{const d=clone();d.backgrounds[0].extra=true;assert.throws(()=>validateBackgroundManifest(d,assetManifest,fixture),/unexpected property/)});
test("rejects rejected background asset",()=>{const m=JSON.parse(JSON.stringify(assetManifest));m.assets[1].rights_review_status="rejected";assert.throws(()=>validateBackgroundManifest(clone(),m,fixture),/rejected asset/)});
process.stdout.write("RESULT "+passed+"/12 tests passed\n");if(passed!==12)process.exitCode=1;
