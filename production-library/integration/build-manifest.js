"use strict";
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");
const { validateStory } = require("../story-engine/validate-story");
const { validateStoryboard } = require("../storyboard-engine/plan-storyboard");

function fail(message) { throw new Error(message); }
function record(v) { return v !== null && typeof v === "object" && !Array.isArray(v); }
function validId(v) { return typeof v === "string" && /^[a-z][a-z0-9_-]{2,63}$/.test(v); }
function validateExecution(execution) {
  if (!record(execution)) fail("execution must be an object");
  if (execution.schema_version !== "1.0.0" || execution.kind !== "execution") fail("unsupported execution contract");
  if (!Array.isArray(execution.assets) || execution.assets.length < 1) fail("at least one declared asset is required");
  const ids = new Set();
  for (const asset of execution.assets) {
    if (!record(asset) || !validId(asset.asset_id) || ids.has(asset.asset_id)) fail("invalid or duplicate asset_id");
    ids.add(asset.asset_id);
    if (!/^[a-f0-9]{64}$/.test(asset.sha256 || "")) fail("asset sha256 must be a 64-character lowercase hex digest");
    if (typeof asset.source !== "string" || !asset.source.trim() || typeof asset.license !== "string" || !asset.license.trim()) fail("asset provenance and license are required");
    if (asset.commercial_use !== true || asset.redistribution_allowed !== true) fail("asset is not cleared for commercial use and redistribution");
    if (typeof asset.media_type !== "string" || !["image/svg+xml","application/lottie+json","audio/wav","video/mp4","font/otf","font/ttf"].includes(asset.media_type)) fail("unsupported asset media_type");
  }
  const job = execution.job;
  if (!record(job) || !validId(job.job_id)) fail("valid job is required");
  if (typeof job.idempotency_key !== "string" || job.idempotency_key.length < 16 || job.idempotency_key.length > 128) fail("invalid idempotency_key");
  if (job.concurrency !== 1) fail("concurrency must equal 1");
  if (!Number.isInteger(job.retry_limit) || job.retry_limit < 0 || job.retry_limit > 3) fail("retry_limit must be between 0 and 3");
  if (typeof job.checkpoint !== "string" || !job.checkpoint.trim() || job.checkpoint.length > 128) fail("valid resumable checkpoint is required");
  if (job.approval_required !== true) fail("approval_required must be true");
  const approval = execution.approval;
  if (!record(approval) || approval.before_render !== true) fail("explicit human approval before final render is required");
  if (approval.before_publish !== true) fail("separate human approval gate before publishing must be configured");
  if (approval.publish_approved === true && approval.before_publish !== true) fail("publishing cannot be approved without a publish gate");
  if (execution.output && execution.output.overwrite_accepted === true) fail("accepted outputs are immutable; create a new version instead of overwriting");
  if (execution.output && (typeof execution.output.version !== "string" || !/^[a-z0-9][a-z0-9._-]{0,31}$/.test(execution.output.version))) fail("invalid output version");
  if (execution.output && execution.output.destination && (typeof execution.output.destination !== "string" || execution.output.destination.startsWith("/") || execution.output.destination.includes("..") || execution.output.destination.includes("\\"))) fail("output destination must be a safe relative path");
  return { assetIds: ids, job, approval };
}
function buildManifest(story, storyboard, execution) {
  validateStory(story);
  validateStoryboard(storyboard, story);
  const gate = validateExecution(execution);
  const chapterMap = new Map(story.chapters.map(c => [c.chapter_id,c]));
  const scenes = storyboard.scenes.map(scene => {
    const chapter = chapterMap.get(scene.chapter_id);
    return {
      scene_id: scene.scene_id,
      sequence: scene.sequence,
      source: { chapter_id: chapter.chapter_id, narration_paragraph_index: scene.narration_paragraph_index },
      duration_seconds: scene.duration_seconds,
      visual_intent: scene.visual_intent,
      on_screen_text: scene.on_screen_text.slice(),
      narration_text: chapter.narration[scene.narration_paragraph_index],
      animation: { owner: "hyperframes", motion: "gsap", hindi_text_mode: "whole-node" },
      asset_ids: execution.assets.map(a => a.asset_id)
    };
  });
  const core = {
    schema_version: "1.0.0",
    kind: "render_manifest",
    project_id: story.project_id,
    story_id: story.story_id,
    storyboard_id: storyboard.storyboard_id,
    language: story.language,
    title: story.title,
    profile: { width: 1280, height: 720, fps: 24, video_codec: "h264", pixel_format: "yuv420p", audio_codec: "aac" },
    pipeline: ["story-validation","storyboard-validation","hyperframes-gsap-scene-authoring","external-audio-sync-optional","ffmpeg-final-render","qc"],
    final_renderer: "ffmpeg",
    audio_policy: "external-asset-only-no-tts",
    scenes,
    assets: execution.assets.map(a => ({ asset_id:a.asset_id, media_type:a.media_type, sha256:a.sha256, source:a.source, license:a.license, commercial_use:a.commercial_use, redistribution_allowed:a.redistribution_allowed })),
    job: { job_id:gate.job.job_id, idempotency_key:gate.job.idempotency_key, concurrency:1, retry_limit:gate.job.retry_limit, checkpoint:gate.job.checkpoint, approval_required:true },
    approvals: { before_render:true, render_approved:true, before_publish:true, publish_approved:gate.approval.publish_approved === true },
    output: execution.output || { version:"v1", destination:"artifacts/render/v1.mp4", overwrite_accepted:false },
    publication: { enabled:false, mode:"private_youtube_handoff_requires_separate_approval" }
  };
  const canonical = JSON.stringify(core);
  return { ...core, manifest_sha256: crypto.createHash("sha256").update(canonical,"utf8").digest("hex") };
}
function main(argv) {
  if (argv.length < 5) fail("usage: node build-manifest.js <story.json> <storyboard.json> <execution.json> <output.json>");
  const [storyFile, boardFile, executionFile, outputFile] = argv.slice(2);
  const story = JSON.parse(fs.readFileSync(storyFile,"utf8"));
  const board = JSON.parse(fs.readFileSync(boardFile,"utf8"));
  const execution = JSON.parse(fs.readFileSync(executionFile,"utf8"));
  const manifest = buildManifest(story,board,execution);
  fs.mkdirSync(path.dirname(path.resolve(outputFile)),{recursive:true});
  fs.writeFileSync(outputFile,JSON.stringify(manifest,null,2)+"\n","utf8");
  process.stdout.write(JSON.stringify({valid:true,story_id:manifest.story_id,scene_count:manifest.scenes.length,manifest_sha256:manifest.manifest_sha256})+"\n");
}
if (require.main === module) {
  try { main(process.argv); } catch(error) { process.stderr.write(JSON.stringify({valid:false,error:error.message})+"\n"); process.exitCode=1; }
}
module.exports = { buildManifest, validateExecution };
