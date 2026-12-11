"use strict";
const assert = require("node:assert/strict");
const { planStoryboard, validateStoryboard } = require("./plan-storyboard");

const story = {
  schema_version: "1.0.0", kind: "story", story_id: "jaiib-intro", project_id: "jaiib-course",
  language: "hi", title: "भारतीय वित्तीय प्रणाली",
  source: { type: "original", reference: "synthetic-fixture" },
  chapters: [
    { chapter_id: "chapter-one", sequence: 1, title: "परिचय", narration: ["भारत की वित्तीय प्रणाली में अनेक संस्थाएँ शामिल हैं।", "यह परिचय है—मात्राओं, विराम-चिह्नों और संयुक्ताक्षरों सहित।"] },
    { chapter_id: "chapter-two", sequence: 2, title: "मुख्य अवधारणाएँ", narration: ["बैंकिंग, ऋण और मुद्रा के बीच संबंध समझें।"] }
  ]
};
let passed = 0;
function test(name, fn) { try { fn(); passed++; process.stdout.write("PASS " + name + "\n"); } catch (e) { process.stderr.write("FAIL " + name + ": " + e.message + "\n"); process.exitCode = 1; } }
function clone() { return JSON.parse(JSON.stringify(story)); }

test("plans every chapter paragraph in source order", () => { const p=planStoryboard(clone()); assert.equal(p.scenes.length,3); assert.deepEqual(p.scenes.map(s=>s.sequence),[1,2,3]); assert.deepEqual(p.scenes.map(s=>s.narration_paragraph_index),[0,1,0]); });
test("references source story and chapter IDs", () => { const p=planStoryboard(clone()); assert.equal(p.story_id,"jaiib-intro"); assert.equal(p.scenes[2].chapter_id,"chapter-two"); });
test("preserves Hindi chapter title exactly", () => { const p=planStoryboard(clone()); assert.equal(p.scenes[0].on_screen_text[0],"परिचय"); });
test("does not mutate the input story", () => { const s=clone(), before=JSON.stringify(s); planStoryboard(s); assert.equal(JSON.stringify(s),before); });
test("uses opening and explanation intents", () => { const p=planStoryboard(clone()); assert.equal(p.scenes[0].visual_intent,"chapter_opening"); assert.equal(p.scenes[1].visual_intent,"concept_explanation"); });
test("duration is bounded per scene", () => { const p=planStoryboard(clone()); for(const s of p.scenes) assert.ok(s.duration_seconds>=5&&s.duration_seconds<=20); });
test("rejects unknown chapter and paragraph references", () => { const s=clone(), p=planStoryboard(s); p.scenes[0].chapter_id="missing-chapter"; assert.throws(()=>validateStoryboard(p,s),/unknown chapter/); });
test("rejects duplicate narration references", () => { const s=clone(), p=planStoryboard(s); p.scenes[1].narration_paragraph_index=0; assert.throws(()=>validateStoryboard(p,s),/duplicate narration reference/); });
test("rejects duplicate chapter IDs from invalid story", () => { const s=clone(); s.chapters[1].chapter_id=s.chapters[0].chapter_id; assert.throws(()=>planStoryboard(s),/duplicate chapter_id/); });
test("rejects missing narration references by rejecting empty narration", () => { const s=clone(); s.chapters[0].narration=[]; assert.throws(()=>planStoryboard(s),/narration must contain/); });
test("rejects invalid story sequence", () => { const s=clone(); s.chapters[1].sequence=3; assert.throws(()=>planStoryboard(s),/contiguous/); });
test("rejects excessive scene count", () => { const s=clone(); s.chapters=Array.from({length:3},(_,i)=>({chapter_id:"chapter-"+(i+1),sequence:i+1,title:"अध्याय",narration:Array.from({length:200},()=> "शब्द ".repeat(5))})); assert.throws(()=>planStoryboard(s),/maximum storyboard scene count/); });
test("rejects excessive total runtime", () => { const s=clone(); s.chapters=Array.from({length:100},(_,i)=>({chapter_id:"chapter-"+(i+1),sequence:i+1,title:"अध्याय",narration:Array.from({length:5},()=> "शब्द ".repeat(40))})); assert.throws(()=>planStoryboard(s),/maximum total runtime/); });
test("rejects invalid source provenance", () => { const s=clone(); delete s.source; assert.throws(()=>planStoryboard(s),/missing source/); });
test("deterministic output for identical input", () => { assert.equal(JSON.stringify(planStoryboard(clone())),JSON.stringify(planStoryboard(clone()))); });
process.stdout.write("RESULT " + passed + "/15 tests passed\n");
if (passed !== 15) process.exitCode = 1;
