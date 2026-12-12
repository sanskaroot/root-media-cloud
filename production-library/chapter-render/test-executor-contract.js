"use strict";
const test=require("node:test");
const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {safeInside,verifyProbe,makePlan}=require("./execute-chapters");

const root="/tmp/batch5-test";
const validProbe={
 format:{duration:"15.000000",size:"250000"},
 streams:[
  {codec_type:"video",codec_name:"h264",width:1280,height:720,r_frame_rate:"30/1",pix_fmt:"yuv420p",duration:"15.000000"},
  {codec_type:"audio",codec_name:"aac",duration:"15.000000"}
 ]
};
test("chapter output paths remain under isolated root",()=>{
 assert.equal(safeInside(root,"chapters/film/r1/chapter-one.mp4"),path.join(root,"chapters/film/r1/chapter-one.mp4"));
});
test("rejects traversal and absolute chapter output paths",()=>{
 assert.throws(()=>safeInside(root,"../private.mp4"),/unsafe relative path/);
 assert.throws(()=>safeInside(root,"/tmp/private.mp4"),/unsafe relative path/);
 assert.throws(()=>safeInside(root,"chapters\\private.mp4"),/unsafe relative path/);
});
test("accepts canonical 720p 30fps H264 AAC chapter probe",()=>{
 const report=verifyProbe(validProbe,15);
 assert.equal(report.durationSeconds,15);
 assert.ok(Object.values(report.checks).every(Boolean));
});
test("rejects 24fps or non-canonical render profile",()=>{
 const bad=structuredClone(validProbe);bad.streams[0].r_frame_rate="24/1";
 assert.throws(()=>verifyProbe(bad,15),/ffprobe\/QC failed/);
});
test("rejects A/V duration drift above 150ms",()=>{
 const bad=structuredClone(validProbe);bad.streams[1].duration="14.7";
 assert.throws(()=>verifyProbe(bad,15),/ffprobe\/QC failed/);
});
test("builds two ordered synthetic chapters bound to GATE 3 and 30fps",()=>{
 const story=JSON.parse(fs.readFileSync(path.join(__dirname,"../story-engine/fixtures/valid-hindi-story.json"),"utf8"));
 const plan=makePlan(story);
 assert.equal(plan.chapters.length,2);
 assert.deepEqual(plan.chapters.map(x=>x.sequence),[1,2]);
 assert.equal(plan.profile.fps,30);
 assert.ok(plan.chapters.every(x=>/^[a-f0-9]{64}$/.test(x.inputFingerprint)));
});
