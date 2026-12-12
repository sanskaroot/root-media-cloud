"use strict";
const assert=require("node:assert/strict");
const path=require("node:path");
const {validateCharacterManifest}=require("./validate-character");
const assetManifest=require("../character-background-fixtures/asset-manifest.v1.json");
const fixture=path.join(__dirname,"../character-background-fixtures");
const valid=require("./fixtures/character-manifest.v1.json");
let passed=0;
function test(n,f){try{f();passed++;console.log("PASS "+n)}catch(e){console.error("FAIL "+n+": "+e.message);process.exitCode=1}}
function clone(){return JSON.parse(JSON.stringify(valid))}
test("valid character references verified character asset",()=>assert.equal(validateCharacterManifest(clone(),assetManifest,fixture).character_count,1));
test("rejects missing asset reference",()=>{const d=clone();d.characters[0].primary_asset_id="missing-asset";assert.throws(()=>validateCharacterManifest(d,assetManifest,fixture),/unknown asset reference/)});
test("rejects wrong asset role",()=>{const d=clone();d.characters[0].primary_asset_id="background-sample";assert.throws(()=>validateCharacterManifest(d,assetManifest,fixture),/character role/)});
test("rejects duplicate character IDs",()=>{const d=clone();d.characters.push({...d.characters[0]});assert.throws(()=>validateCharacterManifest(d,assetManifest,fixture),/duplicate character_id/)});
test("rejects invalid style",()=>{const d=clone();d.characters[0].style="photorealistic";assert.throws(()=>validateCharacterManifest(d,assetManifest,fixture),/invalid style/)});
test("rejects empty display name",()=>{const d=clone();d.characters[0].display_name=" ";assert.throws(()=>validateCharacterManifest(d,assetManifest,fixture),/invalid display_name/)});
test("rejects duplicate expression references",()=>{const d=clone();d.characters[0].expression_asset_ids=["character-sample","character-sample"];assert.throws(()=>validateCharacterManifest(d,assetManifest,fixture),/invalid expression_asset_ids/)});
test("rejects rejected character asset",()=>{const m=JSON.parse(JSON.stringify(assetManifest));m.assets[0].rights_review_status="rejected";assert.throws(()=>validateCharacterManifest(clone(),m,fixture),/rejected asset/)});
test("rejects invalid scene role",()=>{const d=clone();d.characters[0].allowed_scene_roles=["trading"];assert.throws(()=>validateCharacterManifest(d,assetManifest,fixture),/invalid allowed_scene_roles/)});
test("rejects unknown character property",()=>{const d=clone();d.characters[0].extra=true;assert.throws(()=>validateCharacterManifest(d,assetManifest,fixture),/unexpected property/)});
process.stdout.write("RESULT "+passed+"/10 tests passed\n");if(passed!==10)process.exitCode=1;
