"use strict";
const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const { validateStory } = require("../story-engine/validate-story");
const { planStoryboard } = require("../storyboard-engine/plan-storyboard");
const { buildManifest } = require("./build-manifest");
const story = {
  schema_version:"1.0.0",kind:"story",story_id:"jaiib-intro",project_id:"jaiib-course",language:"hi",title:"भारतीय वित्तीय प्रणाली",
  source:{type:"original",reference:"synthetic-fixture"},
  chapters:[
    {chapter_id:"chapter-one",sequence:1,title:"परिचय",narration:["भारत की वित्तीय प्रणाली में अनेक संस्थाएँ शामिल हैं।","यह परिचय है—मात्राओं, विराम-चिह्नों और संयुक्ताक्षरों सहित।"]},
    {chapter_id:"chapter-two",sequence:2,title:"मुख्य अवधारणाएँ",narration:["बैंकिंग, ऋण और मुद्रा के बीच संबंध समझें।"]}
  ]
};
function execution() {
 return {
  schema_version:"1.0.0",kind:"execution",
  assets:[{asset_id:"hindi-title-svg",media_type:"image/svg+xml",sha256:"a".repeat(64),source:"original synthetic fixture",license:"CC0-1.0",commercial_use:true,redistribution_allowed:true}],
  job:{job_id:"render-job-001",idempotency_key:"batch8-integration-test-001",concurrency:1,retry_limit:2,checkpoint:"storyboard-validated",approval_required:true},
  approval:{before_render:true,before_publish:true,publish_approved:false},
  output:{version:"v1",destination:"artifacts/render/v1.mp4",overwrite_accepted:false}
 };
}
let passed=0;
function test(name,fn){try{fn();passed++;process.stdout.write("PASS "+name+"\n");}catch(e){process.stderr.write("FAIL "+name+": "+e.message+"\n");process.exitCode=1;}}
function build(s=story,b=planStoryboard(s),e=execution()){return buildManifest(s,b,e);}
test("valid Hindi story builds complete manifest",()=>{const m=build();assert.equal(m.scenes.length,3);assert.equal(m.profile.width,1280);assert.equal(m.profile.height,720);assert.equal(m.profile.fps,30);assert.equal(m.final_renderer,"ffmpeg");});
test("preserves Devanagari narration exactly",()=>{const m=build();assert.equal(m.scenes[1].narration_text,story.chapters[0].narration[1]);});
test("maps every paragraph exactly once in source order",()=>{const m=build();assert.deepEqual(m.scenes.map(s=>s.source.chapter_id+":"+s.source.narration_paragraph_index),["chapter-one:0","chapter-one:1","chapter-two:0"]);});
test("assigns HyperFrames and GSAP ownership",()=>{const m=build();assert.ok(m.scenes.every(s=>s.animation.owner==="hyperframes"&&s.animation.motion==="gsap"));});
test("keeps FFmpeg as sole final renderer and no TTS",()=>{const m=build();assert.equal(m.final_renderer,"ffmpeg");assert.equal(m.audio_policy,"external-asset-only-no-tts");});
test("is deterministic byte-for-byte",()=>{const a=JSON.stringify(build()),b=JSON.stringify(build());assert.equal(a,b);assert.equal(crypto.createHash("sha256").update(a).digest("hex"),crypto.createHash("sha256").update(b).digest("hex"));});
test("rejects story ID mismatch",()=>{const s=JSON.parse(JSON.stringify(story)),b=planStoryboard(s);b.story_id="other-story";assert.throws(()=>buildManifest(s,b,execution()),/does not match/);});
test("rejects incomplete paragraph coverage",()=>{const s=JSON.parse(JSON.stringify(story)),b=planStoryboard(s);b.scenes.pop();b.total_duration_seconds=b.scenes.reduce((n,x)=>n+x.duration_seconds,0);assert.throws(()=>buildManifest(s,b,execution()),/every narration paragraph/);});
test("rejects duplicate scene IDs",()=>{const s=JSON.parse(JSON.stringify(story)),b=planStoryboard(s);b.scenes[1].scene_id=b.scenes[0].scene_id;assert.throws(()=>buildManifest(s,b,execution()),/duplicate scene_id/);});
test("rejects absent render approval",()=>{const e=execution();e.approval.before_render=false;assert.throws(()=>build(story,planStoryboard(story),e),/approval before final render/);});
test("requires separate publish approval gate but does not auto-publish",()=>{const m=build();assert.equal(m.approvals.before_publish,true);assert.equal(m.approvals.publish_approved,false);assert.equal(m.publication.enabled,false);});
test("rejects missing asset provenance or license",()=>{const e=execution();e.assets[0].license="";assert.throws(()=>build(story,planStoryboard(story),e),/provenance and license/);});
test("rejects non-commercial or non-redistributable asset",()=>{const e=execution();e.assets[0].commercial_use=false;assert.throws(()=>build(story,planStoryboard(story),e),/not cleared/);});
test("rejects concurrency above one",()=>{const e=execution();e.job.concurrency=2;assert.throws(()=>build(story,planStoryboard(story),e),/concurrency must equal 1/);});
test("rejects retries outside bounded policy",()=>{const e=execution();e.job.retry_limit=4;assert.throws(()=>build(story,planStoryboard(story),e),/retry_limit/);});
test("requires idempotency key and checkpoint",()=>{const e=execution();e.job.idempotency_key="short";assert.throws(()=>build(story,planStoryboard(story),e),/idempotency_key/);});
test("rejects unsafe output destination",()=>{const e=execution();e.output.destination="../private.mp4";assert.throws(()=>build(story,planStoryboard(story),e),/safe relative path/);});
test("rejects accepted-output overwrite",()=>{const e=execution();e.output.overwrite_accepted=true;assert.throws(()=>build(story,planStoryboard(story),e),/immutable/);});
test("rejects unsupported asset digest",()=>{const e=execution();e.assets[0].sha256="not-a-hash";assert.throws(()=>build(story,planStoryboard(story),e),/sha256/);});
test("rejects invalid Story before manifest generation",()=>{const s=JSON.parse(JSON.stringify(story));s.chapters[0].narration[0]="";assert.throws(()=>build(s,planStoryboard(story),execution()),/invalid string length\/type/);});
process.stdout.write("RESULT "+passed+"/20 tests passed\n");
if(passed!==20)process.exitCode=1;
