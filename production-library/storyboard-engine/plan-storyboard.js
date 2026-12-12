"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { validateStory } = require("../story-engine/validate-story");

const MAX_SCENES = 500;
const MAX_RUNTIME = 3600;

function assert(condition, message) { if (!condition) throw new Error(message); }
function estimateDuration(text) {
  const words = text.trim().split(/\s+/u).filter(Boolean).length;
  return Math.max(5, Math.min(20, Math.ceil(words / 2.5)));
}
function planStoryboard(story) {
  validateStory(story);
  const scenes = [];
  for (const chapter of story.chapters) {
    for (let paragraphIndex = 0; paragraphIndex < chapter.narration.length; paragraphIndex++) {
      assert(scenes.length < MAX_SCENES, "story exceeds maximum storyboard scene count");
      const first = paragraphIndex === 0;
      scenes.push({
        scene_id: "scene-" + String(chapter.sequence).padStart(3, "0") + "-" + String(paragraphIndex + 1).padStart(3, "0"),
        sequence: scenes.length + 1,
        chapter_id: chapter.chapter_id,
        narration_paragraph_index: paragraphIndex,
        duration_seconds: estimateDuration(chapter.narration[paragraphIndex]),
        visual_intent: first ? "chapter_opening" : "concept_explanation",
        on_screen_text: first ? [chapter.title] : []
      });
    }
  }
  const total = scenes.reduce((sum, scene) => sum + scene.duration_seconds, 0);
  assert(total <= MAX_RUNTIME, "storyboard exceeds maximum total runtime");
  const storyboard = {
    schema_version: "1.0.0",
    kind: "storyboard",
    storyboard_id: "sb-" + story.story_id,
    story_id: story.story_id,
    total_duration_seconds: total,
    scenes
  };
  validateStoryboard(storyboard, story);
  return storyboard;
}

function validateStoryboard(board, story) {
  validateStory(story);
  assert(board && typeof board === "object" && !Array.isArray(board), "storyboard must be an object");
  assert(board.schema_version === "1.0.0" && board.kind === "storyboard", "unsupported storyboard contract");
  assert(board.story_id === story.story_id, "storyboard story_id does not match source story");
  assert(typeof board.storyboard_id === "string" && /^([a-z][a-z0-9_-]{2,66})$/.test(board.storyboard_id), "invalid storyboard_id");
  assert(Array.isArray(board.scenes) && board.scenes.length > 0 && board.scenes.length <= MAX_SCENES, "invalid storyboard scene count");
  const chapterMap = new Map(story.chapters.map(chapter => [chapter.chapter_id, chapter]));
  const seenIds = new Set(), seenRefs = new Set();
  let total = 0;
  for (let i=0; i<board.scenes.length; i++) {
    const scene = board.scenes[i];
    assert(scene && typeof scene === "object", "scene must be an object");
    assert(typeof scene.scene_id === "string" && /^[a-z][a-z0-9_-]{2,63}$/.test(scene.scene_id), "invalid scene_id");
    assert(!seenIds.has(scene.scene_id), "duplicate scene_id");
    seenIds.add(scene.scene_id);
    assert(scene.sequence === i + 1, "scene sequence must be contiguous");
    const chapter = chapterMap.get(scene.chapter_id);
    assert(chapter, "scene references unknown chapter");
    assert(Number.isInteger(scene.narration_paragraph_index) && scene.narration_paragraph_index >= 0 && scene.narration_paragraph_index < chapter.narration.length, "scene references unknown narration paragraph");
    const refKey = scene.chapter_id + ":" + scene.narration_paragraph_index;
    assert(!seenRefs.has(refKey), "duplicate narration reference");
    seenRefs.add(refKey);
    assert(Number.isInteger(scene.duration_seconds) && scene.duration_seconds >= 5 && scene.duration_seconds <= 20, "invalid scene duration");
    assert(["chapter_opening","concept_explanation"].includes(scene.visual_intent), "invalid visual intent");
    assert(Array.isArray(scene.on_screen_text) && scene.on_screen_text.length <= 1 && scene.on_screen_text.every(x => typeof x === "string" && x.length > 0 && x.length <= 160), "invalid on-screen text");
    total += scene.duration_seconds;
  }
  const expectedRefs = story.chapters.reduce((sum, chapter) => sum + chapter.narration.length, 0);
  assert(seenRefs.size === expectedRefs, "storyboard must reference every narration paragraph exactly once");
  assert(total <= MAX_RUNTIME && board.total_duration_seconds === total, "storyboard total runtime mismatch or limit exceeded");
  return { valid: true, scene_count: board.scenes.length, total_duration_seconds: total };
}
function main(argv) {
  const input = argv[2], output = argv[3];
  if (!input || !output) throw new Error("usage: node plan-storyboard.js <story.json> <storyboard.json>");
  const story = JSON.parse(fs.readFileSync(input, "utf8"));
  const storyboard = planStoryboard(story);
  fs.mkdirSync(path.dirname(path.resolve(output)), { recursive: true });
  fs.writeFileSync(output, JSON.stringify(storyboard, null, 2) + "\n", "utf8");
  process.stdout.write(JSON.stringify({ valid: true, storyboard_id: storyboard.storyboard_id, scenes: storyboard.scenes.length, total_duration_seconds: storyboard.total_duration_seconds }) + "\n");
}
if (require.main === module) {
  try { main(process.argv); }
  catch (error) { process.stderr.write(JSON.stringify({ valid: false, error: error.message }) + "\n"); process.exitCode = 1; }
}
module.exports = { planStoryboard, validateStoryboard, estimateDuration, MAX_SCENES, MAX_RUNTIME };
