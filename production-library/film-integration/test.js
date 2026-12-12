"use strict";
const assert=require("node:assert/strict");
const {validateFilmManifest,downstreamInvalidation,digest}=require("./validate");
const h=n=>String(n).repeat(64);
function fixture(){
 const chapters=[
  {chapter_id:"chapter-one",sequence:1,status:"accepted",duration_seconds:15,output_sha256:h(1),receipt_id:"chapter-receipt-1"},
  {chapter_id:"chapter-two",sequence:2,status:"accepted",duration_seconds:20,output_sha256:h(2),receipt_id:"chapter-receipt-2"}
 ];
 const upstream=digest(chapters.map(c=>({chapter_id:c.chapter_id,sequence:c.sequence,output_sha256:c.output_sha256,duration_seconds:c.duration_seconds})));
 const receipts={};
 for(const stage of ["concat","mix","captions","final_qc"])receipts[stage]={receipt_id:stage+"-receipt",status:"accepted",upstream_fingerprint:upstream,output_sha256:h(3)};
 return {schema_version:"1.0",kind:"film_integration",film_id:"sanskaroot-film",film_revision:1,profile:{width:1280,height:720,fps:30,video_codec:"h264",pixel_format:"yuv420p",audio_codec:"aac"},chapters,expected_duration_seconds:35,receipts,approvals:{outline:{status:"pending",film_revision:1,receipt_id:""},script:{status:"pending",film_revision:1,receipt_id:""},stills:{status:"pending",film_revision:1,receipt_id:""}},production_assets:{rights_cleared:false,human_av_reviewed:false},promotion_status:"BLOCKED"};
}
let passed=0;
function test(name,fn){fn();passed++;console.log("PASS "+name);}
test("accepts ordered immutable chapters and current finishing receipts",()=>{const m=fixture();assert.equal(validateFilmManifest(m).valid,true);});
test("rejects duplicate chapter identity",()=>{const m=fixture();m.chapters[1].chapter_id=m.chapters[0].chapter_id;assert.throws(()=>validateFilmManifest(m),/duplicate/);});
test("rejects non-contiguous or out-of-order chapters",()=>{const m=fixture();m.chapters[1].sequence=3;assert.throws(()=>validateFilmManifest(m),/contiguous/);});
test("rejects missing chapter output hash",()=>{const m=fixture();m.chapters[0].output_sha256="bad";assert.throws(()=>validateFilmManifest(m),/SHA-256/);});
test("rejects unaccepted chapter",()=>{const m=fixture();m.chapters[1].status="failed";assert.throws(()=>validateFilmManifest(m),/not accepted/);});
test("rejects chapter duration drift",()=>{const m=fixture();m.expected_duration_seconds=40;assert.throws(()=>validateFilmManifest(m),/duration sum/);});
test("rejects unsupported final profile",()=>{const m=fixture();m.profile.fps=24;assert.throws(()=>validateFilmManifest(m),/profile/);});
test("rejects missing finishing receipt",()=>{const m=fixture();delete m.receipts.mix;assert.throws(()=>validateFilmManifest(m),/missing mix receipt/);});
test("rejects stale concat receipt after upstream hash change",()=>{const m=fixture();m.chapters[0].output_sha256=h(4);assert.throws(()=>validateFilmManifest(m),/concat receipt stale/);});
test("detects every downstream receipt invalidation on upstream change",()=>{const a=fixture(),b=fixture();b.chapters[1].output_sha256=h(5);assert.deepEqual(downstreamInvalidation(a,b),["concat","mix","captions","final_qc"]);});
test("does not invalidate downstream receipts when chapter fingerprints are unchanged",()=>{const a=fixture(),b=fixture();assert.deepEqual(downstreamInvalidation(a,b),[]);});
test("synthetic manifest remains blocked without human approvals",()=>{const m=fixture();assert.equal(validateFilmManifest(m).release_eligible,false);assert.equal(validateFilmManifest(m).promotion_status,"BLOCKED");});
test("rejects stale approval revision for promotion",()=>{const m=fixture();for(const k of ["outline","script","stills"])m.approvals[k]={status:"approved",film_revision:0,receipt_id:k};m.production_assets={rights_cleared:true,human_av_reviewed:true};m.promotion_status="PROMOTED";assert.throws(()=>validateFilmManifest(m),/promotion blocked/);});
test("rejects promotion without rights-cleared assets",()=>{const m=fixture();for(const k of ["outline","script","stills"])m.approvals[k]={status:"approved",film_revision:1,receipt_id:k};m.production_assets={rights_cleared:false,human_av_reviewed:true};m.promotion_status="PROMOTED";assert.throws(()=>validateFilmManifest(m),/promotion blocked/);});
test("rejects promotion without human AV review",()=>{const m=fixture();for(const k of ["outline","script","stills"])m.approvals[k]={status:"approved",film_revision:1,receipt_id:k};m.production_assets={rights_cleared:true,human_av_reviewed:false};m.promotion_status="PROMOTED";assert.throws(()=>validateFilmManifest(m),/promotion blocked/);});
test("permits release-ready review state but not auto-promotion",()=>{const m=fixture();for(const k of ["outline","script","stills"])m.approvals[k]={status:"approved",film_revision:1,receipt_id:k};m.production_assets={rights_cleared:true,human_av_reviewed:true};m.promotion_status="READY_FOR_HUMAN_RELEASE_REVIEW";assert.equal(validateFilmManifest(m).release_eligible,true);});
console.log("RESULT "+passed+"/16 tests passed");
