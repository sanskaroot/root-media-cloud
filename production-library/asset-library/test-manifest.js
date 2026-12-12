"use strict";
const assert=require("node:assert/strict");
const path=require("node:path");
const {validateManifest}=require("./validate-manifest");
const fixture=path.join(__dirname,"fixtures");
const valid=require("./fixtures/manifest.v1.json");
let passed=0;
function test(name,fn){try{fn();passed++;process.stdout.write("PASS "+name+"\n")}catch(e){process.stderr.write("FAIL "+name+": "+e.message+"\n");process.exitCode=1}}
function clone(){return JSON.parse(JSON.stringify(valid))}
test("valid synthetic asset manifest and exact file checksum",()=>{const r=validateManifest(clone(),fixture);assert.equal(r.asset_count,1);assert.equal(r.verified_file_count,1)});
test("rejects duplicate asset IDs",()=>{const d=clone();d.assets.push({...d.assets[0]});assert.throws(()=>validateManifest(d,fixture),/duplicate asset_id/)});
test("rejects malformed SHA-256",()=>{const d=clone();d.assets[0].sha256="abc";assert.throws(()=>validateManifest(d,fixture),/invalid sha256/)});
test("rejects checksum mismatch against bytes",()=>{const d=clone();d.assets[0].sha256="0".repeat(64);assert.throws(()=>validateManifest(d,fixture),/checksum does not match/)});
test("rejects missing provenance",()=>{const d=clone();delete d.assets[0].source_reference;assert.throws(()=>validateManifest(d,fixture),/missing source_reference/)});
test("rejects missing license identifier",()=>{const d=clone();delete d.assets[0].license_id;assert.throws(()=>validateManifest(d,fixture),/missing license_id/)});
test("rejects commercial rights while pending",()=>{const d=clone();d.assets[0].commercial_use=true;assert.throws(()=>validateManifest(d,fixture),/require approved rights review/)});
test("rejects redistribution while pending",()=>{const d=clone();d.assets[0].redistribution_allowed=true;assert.throws(()=>validateManifest(d,fixture),/require approved rights review/)});
test("allows explicit approved rights",()=>{const d=clone();d.assets[0].rights_review_status="approved";d.assets[0].commercial_use=true;d.assets[0].redistribution_allowed=true;assert.equal(validateManifest(d,fixture).valid,true)});
test("rejects rejected rights with commercial permission",()=>{const d=clone();d.assets[0].rights_review_status="rejected";d.assets[0].commercial_use=true;assert.throws(()=>validateManifest(d,fixture),/require approved rights review/)});
test("requires third-party attribution",()=>{const d=clone();d.assets[0].source_kind="third_party";delete d.assets[0].attribution;assert.throws(()=>validateManifest(d,fixture),/third-party attribution required/)});
test("rejects unsupported role",()=>{const d=clone();d.assets[0].role="trading-signal";assert.throws(()=>validateManifest(d,fixture),/unsupported role/)});
test("rejects unsupported media type",()=>{const d=clone();d.assets[0].media_type="application/octet-stream";assert.throws(()=>validateManifest(d,fixture),/unsupported media_type/)});
test("rejects unknown properties",()=>{const d=clone();d.assets[0].extra=true;assert.throws(()=>validateManifest(d,fixture),/unexpected property/)});
test("rejects path traversal",()=>{const d=clone();d.assets[0].asset_path="../outside.svg";assert.throws(()=>validateManifest(d,fixture),/must stay within/)});
test("rejects missing file when path is declared",()=>{const d=clone();d.assets[0].asset_path="missing.svg";assert.throws(()=>validateManifest(d,fixture))});
process.stdout.write("RESULT "+passed+"/16 tests passed\n");
if(passed!==16)process.exitCode=1;
