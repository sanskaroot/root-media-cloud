#!/usr/bin/env node
"use strict";
const crypto = require("node:crypto");
const fs = require("node:fs");
function fail(message) { throw new Error(message); }
function validateDelivery(delivery, profiles) {
  if (!delivery || delivery.schema_version !== "1.0") fail("unsupported delivery schema");
  const profile = profiles.profiles.find(p => p.id === delivery.profile_id);
  if (!profile) fail("unknown delivery profile");
  if (delivery.width !== profile.width || delivery.height !== profile.height) fail("profile dimensions mismatch");
  if (!Number.isFinite(delivery.fps) || delivery.fps < 1 || delivery.fps > 60) fail("invalid fps");
  if (!Number.isFinite(delivery.duration_seconds) || delivery.duration_seconds <= 0) fail("invalid duration");
  const safe = delivery.safe_area;
  if (!safe || ["left","right","top","bottom"].some(k => !Number.isFinite(safe[k]) || safe[k] < profile.safe_area[k])) fail("safe area below required inset");
  if (!Array.isArray(delivery.sources) || delivery.sources.length === 0) fail("source traceability required");
  for (const source of delivery.sources) {
    if (!source.asset_id || !/^[a-f0-9]{64}$/.test(source.sha256 || "")) fail("source asset SHA-256 required");
    if (!["approved","public-domain","original"].includes(source.rights_status)) fail("source rights not cleared");
  }
  return { valid: true, profile_id: profile.id, source_count: delivery.sources.length };
}
function validateCheckpoint(manifest, currentInputs) {
  if (!manifest || manifest.schema_version !== "1.0" || !Array.isArray(manifest.steps)) fail("invalid checkpoint manifest");
  const ids = new Set();
  for (const step of manifest.steps) {
    if (!step.id || ids.has(step.id)) fail("duplicate or missing checkpoint step");
    ids.add(step.id);
    if (!["pending","complete"].includes(step.status)) fail("invalid checkpoint status");
    if (step.status === "complete" && (!/^[a-f0-9]{64}$/.test(step.output_sha256 || ""))) fail("completed step output SHA-256 required");
    if (step.status === "complete" && step.input_sha256 !== currentInputs[step.id]) fail("checkpoint input changed; recovery refused");
    if (step.accepted === true && step.overwrite !== false) fail("accepted output is immutable");
  }
  return { valid: true, resumable_steps: manifest.steps.filter(s => s.status === "pending").length };
}
if (require.main === module) {
  const [kind, inputPath] = process.argv.slice(2);
  const input = JSON.parse(fs.readFileSync(inputPath, "utf8"));
  if (kind === "delivery") {
    const profiles = JSON.parse(fs.readFileSync(require("node:path").join(__dirname, "profiles.v1.json"), "utf8"));
    process.stdout.write(JSON.stringify(validateDelivery(input, profiles)) + "\n");
  } else if (kind === "checkpoint") {
    process.stdout.write(JSON.stringify(validateCheckpoint(input.manifest, input.current_inputs)) + "\n");
  } else fail("usage: validate.js delivery|checkpoint input.json");
}
module.exports = { validateDelivery, validateCheckpoint };
