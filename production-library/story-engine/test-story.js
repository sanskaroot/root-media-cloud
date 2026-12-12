"use strict";
const assert = require("node:assert/strict");
const { validateStory } = require("./validate-story");

const valid = {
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
function clone() { return JSON.parse(JSON.stringify(valid)); }

test("valid multi-chapter Hindi story", () => assert.equal(validateStory(clone()).chapter_count, 2));
test("preserves Hindi text exactly", () => { const d=clone(); const s=d.chapters[0].narration[1]; validateStory(d); assert.equal(d.chapters[0].narration[1], s); });
test("rejects duplicate chapter IDs", () => { const d=clone(); d.chapters[1].chapter_id=d.chapters[0].chapter_id; assert.throws(()=>validateStory(d), /duplicate chapter_id/); });
test("rejects duplicate sequence", () => { const d=clone(); d.chapters[1].sequence=1; assert.throws(()=>validateStory(d), /duplicate sequence|contiguous/); });
test("rejects non-contiguous sequence", () => { const d=clone(); d.chapters[1].sequence=3; assert.throws(()=>validateStory(d), /contiguous/); });
test("rejects missing source provenance", () => { const d=clone(); delete d.source; assert.throws(()=>validateStory(d), /missing source/); });
test("rejects empty narration", () => { const d=clone(); d.chapters[0].narration=["   "]; assert.throws(()=>validateStory(d), /must not be blank/); });
test("rejects malformed IDs", () => { const d=clone(); d.story_id="Bad ID"; assert.throws(()=>validateStory(d), /invalid story_id/); });
test("rejects unknown properties", () => { const d=clone(); d.extra=true; assert.throws(()=>validateStory(d), /unexpected property/); });
test("rejects unsupported schema version", () => { const d=clone(); d.schema_version="2.0.0"; assert.throws(()=>validateStory(d), /unsupported story contract/); });
test("rejects unsupported language tag", () => { const d=clone(); d.language="Hindi"; assert.throws(()=>validateStory(d), /invalid language/); });
test("rejects oversized narration paragraph", () => { const d=clone(); d.chapters[0].narration[0]="क".repeat(12001); assert.throws(()=>validateStory(d), /invalid string length/); });
test("rejects invalid top-level type", () => assert.throws(()=>validateStory([]), /story must be an object/));
process.stdout.write("RESULT " + passed + "/13 tests passed\n");
if (passed !== 13) process.exitCode = 1;
