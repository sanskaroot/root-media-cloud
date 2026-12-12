"use strict";
const crypto = require("node:crypto");
const path = require("node:path");

function fail(message) { throw new Error(message); }
function isRecord(value) { return value !== null && typeof value === "object" && !Array.isArray(value); }
function sha(value, label) {
  if (typeof value !== "string" || !/^[a-f0-9]{64}$/.test(value)) fail(label + " must be a lowercase SHA-256");
  return value;
}
function safeRelativePath(value) {
  if (typeof value !== "string" || !value.trim() || path.isAbsolute(value) || value.includes("\\") || value.split("/").some(p => !p || p === "." || p === "..")) fail("unsafe relative output path");
  return value;
}
function digest(value) {
  return crypto.createHash("sha256").update(JSON.stringify(value), "utf8").digest("hex");
}

/**
 * Build deterministic chapter work items from a frozen, already-approved render input.
 * This module plans and verifies work; it does not invoke FFmpeg or mutate film.json.
 */
function buildChapterPlan(input) {
  if (!isRecord(input) || input.schemaVersion !== 1) fail("unsupported chapter render input");
  if (typeof input.filmId !== "string" || !/^[a-z][a-z0-9_-]{2,63}$/.test(input.filmId)) fail("invalid filmId");
  if (!Number.isInteger(input.filmRevision) || input.filmRevision < 1) fail("invalid filmRevision");
  sha(input.filmContentSha256, "filmContentSha256");
  if (input.gate3Approved !== true) fail("GATE 3 approval is required before chapter rendering");
  if (!isRecord(input.profile) || input.profile.width !== 1280 || input.profile.height !== 720 || input.profile.fps !== 30 || input.profile.videoCodec !== "h264" || input.profile.pixelFormat !== "yuv420p") fail("unsupported render profile");
  if (typeof input.rendererVersion !== "string" || !input.rendererVersion.trim()) fail("rendererVersion is required");
  if (!Array.isArray(input.chapters) || input.chapters.length < 2 || input.chapters.length > 100) fail("at least two chapters are required");
  const ids = new Set();
  const chapters = input.chapters.map((chapter, index) => {
    if (!isRecord(chapter) || !/^[a-z][a-z0-9_-]{2,63}$/.test(chapter.chapterId || "") || ids.has(chapter.chapterId)) fail("invalid or duplicate chapterId");
    ids.add(chapter.chapterId);
    if (chapter.sequence !== index + 1) fail("chapter sequence must be contiguous and ordered");
    if (!Array.isArray(chapter.sceneIds) || chapter.sceneIds.length < 1 || chapter.sceneIds.some(id => typeof id !== "string" || !/^[a-z][a-z0-9_-]{2,63}$/.test(id))) fail("chapter sceneIds are invalid");
    if (!Array.isArray(chapter.stillSha256) || chapter.stillSha256.length !== chapter.sceneIds.length) fail("every scene requires a still SHA-256");
    chapter.stillSha256.forEach((v, i) => sha(v, "stillSha256[" + i + "]"));
    if (!Array.isArray(chapter.voiceSha256) || chapter.voiceSha256.some(v => !/^[a-f0-9]{64}$/.test(v))) fail("voiceSha256 must contain only SHA-256 values");
    const core = {
      filmId: input.filmId, filmRevision: input.filmRevision, filmContentSha256: input.filmContentSha256,
      gate3Approved: true, profile: input.profile, rendererVersion: input.rendererVersion,
      chapterId: chapter.chapterId, sequence: chapter.sequence, sceneIds: chapter.sceneIds,
      stillSha256: chapter.stillSha256, voiceSha256: chapter.voiceSha256
    };
    return {
      chapterId: chapter.chapterId,
      sequence: chapter.sequence,
      inputFingerprint: digest(core),
      outputPath: safeRelativePath("chapters/" + input.filmId + "/r" + input.filmRevision + "/" + chapter.chapterId + ".mp4")
    };
  });
  return { schemaVersion: 1, filmId: input.filmId, filmRevision: input.filmRevision, profile: input.profile, rendererVersion: input.rendererVersion, chapters };
}

function classifyChapterWork(plan, receipts, outputHashes) {
  if (!isRecord(plan) || !Array.isArray(plan.chapters) || !Array.isArray(receipts) || !isRecord(outputHashes)) fail("invalid resume inputs");
  const byId = new Map(receipts.map(receipt => [receipt.chapterId, receipt]));
  return plan.chapters.map(chapter => {
    const receipt = byId.get(chapter.chapterId);
    const actualHash = outputHashes[chapter.outputPath];
    const reusable = receipt && receipt.status === "accepted" &&
      receipt.filmId === plan.filmId && receipt.filmRevision === plan.filmRevision &&
      receipt.inputFingerprint === chapter.inputFingerprint &&
      /^[a-f0-9]{64}$/.test(receipt.outputSha256 || "") &&
      actualHash === receipt.outputSha256;
    return { chapterId: chapter.chapterId, action: reusable ? "REUSE_ACCEPTED" : "RENDER", outputPath: chapter.outputPath };
  });
}

function assertImmutableOutput(existingReceipt, nextInputFingerprint) {
  if (existingReceipt && existingReceipt.status === "accepted") {
    if (existingReceipt.inputFingerprint !== nextInputFingerprint) fail("accepted chapter output is immutable; write a new versioned destination");
    fail("accepted chapter output already exists; reuse it instead of overwriting");
  }
  return true;
}

function aggregateChapterReceipts(plan, receipts) {
  if (!isRecord(plan) || !Array.isArray(plan.chapters) || !Array.isArray(receipts)) fail("invalid aggregation inputs");
  const byId = new Map();
  for (const receipt of receipts) {
    if (!isRecord(receipt) || byId.has(receipt.chapterId)) fail("invalid or duplicate chapter receipt");
    byId.set(receipt.chapterId, receipt);
  }
  const ordered = plan.chapters.map(chapter => {
    const receipt = byId.get(chapter.chapterId);
    if (!receipt || receipt.status !== "accepted") fail("chapter is not accepted: " + chapter.chapterId);
    if (receipt.filmId !== plan.filmId || receipt.filmRevision !== plan.filmRevision || receipt.inputFingerprint !== chapter.inputFingerprint) fail("stale or mismatched chapter receipt: " + chapter.chapterId);
    sha(receipt.outputSha256, "chapter outputSha256");
    safeRelativePath(receipt.outputPath);
    if (receipt.outputPath !== chapter.outputPath) fail("chapter output path mismatch: " + chapter.chapterId);
    return { chapterId: chapter.chapterId, sequence: chapter.sequence, outputPath: receipt.outputPath, outputSha256: receipt.outputSha256 };
  });
  return { filmId: plan.filmId, filmRevision: plan.filmRevision, chapterCount: ordered.length, ordered, concatEligible: true };
}

module.exports = { buildChapterPlan, classifyChapterWork, assertImmutableOutput, aggregateChapterReceipts };
