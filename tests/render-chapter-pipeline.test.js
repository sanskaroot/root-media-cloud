"use strict";
const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const { buildChapterPlan, classifyChapterWork, assertImmutableOutput, aggregateChapterReceipts } = require("../src/render/chapter-pipeline");
const h = value => crypto.createHash("sha256").update(value).digest("hex");
const input = () => ({
  schemaVersion:1, filmId:"kids-lesson-01", filmRevision:4, filmContentSha256:h("film-r4"), gate3Approved:true,
  profile:{width:1280,height:720,fps:30,videoCodec:"h264",pixelFormat:"yuv420p"}, rendererVersion:"hyperframes-0.10.18+ffmpeg-9",
  chapters:[
    {chapterId:"chapter-one",sequence:1,sceneIds:["scene-one","scene-two"],stillSha256:[h("still-1"),h("still-2")],voiceSha256:[h("voice-1")]},
    {chapterId:"chapter-two",sequence:2,sceneIds:["scene-three"],stillSha256:[h("still-3")],voiceSha256:[h("voice-2")]}
  ]
});
const plan=buildChapterPlan(input());
const receipts=plan.chapters.map((c,i)=>({chapterId:c.chapterId,filmId:plan.filmId,filmRevision:plan.filmRevision,status:"accepted",inputFingerprint:c.inputFingerprint,outputPath:c.outputPath,outputSha256:h("mp4-"+i)}));
let passed=0;
function test(name,fn){try{fn();passed++;process.stdout.write("PASS "+name+"\n")}catch(e){process.stderr.write("FAIL "+name+": "+e.message+"\n");process.exitCode=1}}
test("builds two ordered chapter jobs from frozen approved revision",()=>{assert.equal(plan.chapters.length,2);assert.deepEqual(plan.chapters.map(x=>x.sequence),[1,2]);assert.equal(plan.filmRevision,4)});
test("binds every chapter fingerprint to frozen film and still/voice hashes",()=>{const changed=input();changed.chapters[0].stillSha256[0]=h("changed-still");assert.notEqual(buildChapterPlan(changed).chapters[0].inputFingerprint,plan.chapters[0].inputFingerprint)});
test("rejects render before GATE 3 approval",()=>{const x=input();x.gate3Approved=false;assert.throws(()=>buildChapterPlan(x),/GATE 3/)});
test("rejects duplicate chapter identifiers",()=>{const x=input();x.chapters[1].chapterId=x.chapters[0].chapterId;assert.throws(()=>buildChapterPlan(x),/duplicate/)});
test("rejects non-contiguous chapter sequence",()=>{const x=input();x.chapters[1].sequence=3;assert.throws(()=>buildChapterPlan(x),/contiguous/)});
test("rejects 24fps profile",()=>{const x=input();x.profile.fps=24;assert.throws(()=>buildChapterPlan(x),/render profile/)});
test("rejects missing still hash",()=>{const x=input();x.chapters[0].stillSha256.pop();assert.throws(()=>buildChapterPlan(x),/still SHA/)});
test("rejects malformed voice hash",()=>{const x=input();x.chapters[0].voiceSha256=["not-a-hash"];assert.throws(()=>buildChapterPlan(x),/voiceSha256/)});
test("rejects unsafe output traversal",()=>{const x=input();x.filmId="../private";assert.throws(()=>buildChapterPlan(x),/invalid filmId/)});
test("reuses accepted chapter only when fingerprint and output hash match",()=>{const hashes=Object.fromEntries(plan.chapters.map((c,i)=>[c.outputPath,receipts[i].outputSha256]));assert.deepEqual(classifyChapterWork(plan,receipts,hashes).map(x=>x.action),["REUSE_ACCEPTED","REUSE_ACCEPTED"])});
test("retries only one failed or stale chapter",()=>{const hashes={[plan.chapters[0].outputPath]:receipts[0].outputSha256,[plan.chapters[1].outputPath]:h("corrupt")};assert.deepEqual(classifyChapterWork(plan,receipts,hashes).map(x=>x.action),["REUSE_ACCEPTED","RENDER"])});
test("rerenders when any render-affecting input fingerprint changes",()=>{const x=input();x.chapters[1].voiceSha256=[h("new-voice")];const changed=buildChapterPlan(x);assert.equal(classifyChapterWork(changed,receipts,{[plan.chapters[0].outputPath]:receipts[0].outputSha256,[plan.chapters[1].outputPath]:receipts[1].outputSha256})[1].action,"RENDER")});
test("does not reuse receipt from a different film revision",()=>{const x={...plan,filmRevision:5};assert.equal(classifyChapterWork(x,receipts,{[plan.chapters[0].outputPath]:receipts[0].outputSha256,[plan.chapters[1].outputPath]:receipts[1].outputSha256})[0].action,"RENDER")});
test("rejects overwriting an accepted chapter output",()=>{assert.throws(()=>assertImmutableOutput(receipts[0],receipts[0].inputFingerprint),/immutable/)});
test("permits a first write without an accepted receipt",()=>{assert.equal(assertImmutableOutput(null,plan.chapters[0].inputFingerprint),true)});
test("aggregates receipts in canonical chapter order",()=>{const result=aggregateChapterReceipts(plan,receipts.slice().reverse());assert.deepEqual(result.ordered.map(x=>x.chapterId),["chapter-one","chapter-two"]);assert.equal(result.concatEligible,true)});
test("blocks concat if any chapter is missing",()=>{assert.throws(()=>aggregateChapterReceipts(plan,receipts.slice(0,1)),/not accepted/)});
test("blocks stale chapter receipt",()=>{const x=receipts.map(r=>({...r}));x[1].inputFingerprint=h("stale");assert.throws(()=>aggregateChapterReceipts(plan,x),/stale or mismatched/)});
test("blocks path traversal in a chapter receipt",()=>{const x=receipts.map(r=>({...r}));x[0].outputPath="../accepted.mp4";assert.throws(()=>aggregateChapterReceipts(plan,x),/unsafe relative/)});
test("blocks duplicate receipts",()=>{assert.throws(()=>aggregateChapterReceipts(plan,[receipts[0],receipts[0],receipts[1]]),/duplicate/)});
process.stdout.write("RESULT "+passed+"/20 tests passed\n");
if(passed!==20)process.exitCode=1;
