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
  return {
    schema_version: "1.0.0",
    kind: "storyboard",
    storyboard_id: "storyboard-" + story.story_id,
    story_id: story.story_id,
    total_duration_seconds: total,
    scenes
  };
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
module.exports = { planStoryboard, estimateDuration, MAX_SCENES, MAX_RUNTIME };
