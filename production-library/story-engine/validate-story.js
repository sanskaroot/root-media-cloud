"use strict";
const fs = require("node:fs");

const ID = /^[a-z][a-z0-9_-]{2,63}$/;
const LANG = /^[a-z]{2}(-[A-Z]{2})?$/;
const MAX_TOTAL_CHARS = 500000;

function fail(message) { throw new Error(message); }
function isRecord(value) { return value !== null && typeof value === "object" && !Array.isArray(value); }
function exactKeys(value, allowed, label) {
  for (const key of Object.keys(value)) if (!allowed.includes(key)) fail(label + ": unexpected property " + key);
}
function requiredKeys(value, required, label) {
  for (const key of required) if (!Object.prototype.hasOwnProperty.call(value, key)) fail(label + ": missing " + key);
}
function boundedString(value, min, max, label) {
  if (typeof value !== "string" || value.length < min || value.length > max) fail(label + ": invalid string length/type");
  if (value.trim().length === 0) fail(label + ": must not be blank");
}
function validateStory(doc) {
  if (!isRecord(doc)) fail("story must be an object");
  exactKeys(doc, ["schema_version","kind","story_id","project_id","language","title","source","chapters"], "story");
  requiredKeys(doc, ["schema_version","kind","story_id","project_id","language","title","source","chapters"], "story");
  if (doc.schema_version !== "1.0.0" || doc.kind !== "story") fail("unsupported story contract");
  if (typeof doc.story_id !== "string" || !ID.test(doc.story_id)) fail("invalid story_id");
  if (typeof doc.project_id !== "string" || !ID.test(doc.project_id)) fail("invalid project_id");
  if (typeof doc.language !== "string" || !LANG.test(doc.language)) fail("invalid language");
  boundedString(doc.title, 1, 160, "title");

  if (!isRecord(doc.source)) fail("source must be an object");
  exactKeys(doc.source, ["type","reference"], "source");
  requiredKeys(doc.source, ["type","reference"], "source");
  if (!["user_supplied","original","public_domain"].includes(doc.source.type)) fail("unsupported source type");
  boundedString(doc.source.reference, 1, 512, "source.reference");

  if (!Array.isArray(doc.chapters) || doc.chapters.length < 1 || doc.chapters.length > 100) fail("chapters must contain 1..100 entries");
  const ids = new Set();
  const sequences = new Set();
  let totalChars = doc.title.length;
  for (let i=0; i<doc.chapters.length; i++) {
    const c = doc.chapters[i], label = "chapter[" + i + "]";
    if (!isRecord(c)) fail(label + " must be an object");
    exactKeys(c, ["chapter_id","sequence","title","narration"], label);
    requiredKeys(c, ["chapter_id","sequence","title","narration"], label);
    if (typeof c.chapter_id !== "string" || !ID.test(c.chapter_id)) fail(label + ": invalid chapter_id");
    if (ids.has(c.chapter_id)) fail(label + ": duplicate chapter_id");
    ids.add(c.chapter_id);
    if (!Number.isInteger(c.sequence) || c.sequence < 1 || c.sequence > 100) fail(label + ": invalid sequence");
    if (sequences.has(c.sequence)) fail(label + ": duplicate sequence");
    sequences.add(c.sequence);
    if (c.sequence !== i + 1) fail("chapter sequence must be contiguous and match array order");
    boundedString(c.title, 1, 160, label + ".title");
    if (!Array.isArray(c.narration) || c.narration.length < 1 || c.narration.length > 200) fail(label + ": narration must contain 1..200 paragraphs");
    for (let p=0; p<c.narration.length; p++) {
      boundedString(c.narration[p], 1, 12000, label + ".narration[" + p + "]");
      totalChars += c.narration[p].length;
    }
    totalChars += c.title.length;
    if (totalChars > MAX_TOTAL_CHARS) fail("story exceeds total text limit");
  }
  return { valid: true, schema_version: doc.schema_version, story_id: doc.story_id, chapter_count: doc.chapters.length, total_characters: totalChars };
}

function main(argv) {
  const file = argv[2];
  if (!file) fail("usage: node validate-story.js <story.json>");
  const raw = fs.readFileSync(file, "utf8");
  const doc = JSON.parse(raw);
  const result = validateStory(doc);
  process.stdout.write(JSON.stringify(result) + "\n");
}
if (require.main === module) {
  try { main(process.argv); }
  catch (error) {
    process.stderr.write(JSON.stringify({ valid: false, error: error.message }) + "\n");
    process.exitCode = 1;
  }
}
module.exports = { validateStory, MAX_TOTAL_CHARS };
