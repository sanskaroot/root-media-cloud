"use strict";
const fs = require("node:fs");
const path = require("node:path");

const SUPPORTED_SHAPES = new Set(["gr", "rc", "el", "fl", "st", "tr"]);
const MAX_LAYERS = 12;
const MAX_DIMENSION = 1920;
const MAX_FPS = 60;
const MAX_SECONDS = 30;

function fail(message) { throw new Error(message); }
function walk(value, visit, trail = "$") {
  visit(value, trail);
  if (Array.isArray(value)) value.forEach((v, i) => walk(v, visit, trail + "[" + i + "]"));
  else if (value && typeof value === "object") {
    for (const [key, child] of Object.entries(value)) walk(child, visit, trail + "." + key);
  }
}
function validateLottie(doc) {
  if (!doc || typeof doc !== "object" || Array.isArray(doc)) fail("root must be an object");
  for (const key of ["v", "fr", "ip", "op", "w", "h", "layers", "assets"]) {
    if (!(key in doc)) fail("missing required field: " + key);
  }
  if (!Number.isFinite(doc.fr) || doc.fr <= 0 || doc.fr > MAX_FPS) fail("frame rate outside supported range");
  if (!Number.isFinite(doc.w) || !Number.isFinite(doc.h) || doc.w < 1 || doc.h < 1 || doc.w > MAX_DIMENSION || doc.h > MAX_DIMENSION) fail("dimensions outside supported range");
  if (!Number.isFinite(doc.ip) || !Number.isFinite(doc.op) || doc.ip < 0 || doc.op <= doc.ip) fail("invalid in/out frame range");
  if ((doc.op - doc.ip) / doc.fr > MAX_SECONDS) fail("duration exceeds supported maximum");
  if (!Array.isArray(doc.layers) || doc.layers.length < 1 || doc.layers.length > MAX_LAYERS) fail("layer count outside supported range");
  if (!Array.isArray(doc.assets) || doc.assets.length !== 0) fail("external or embedded assets are not permitted in shape-only pilot");
  const ids = new Set();
  for (const layer of doc.layers) {
    if (layer.ty !== 4) fail("only vector shape layers are supported");
    if (!Number.isInteger(layer.ind) || ids.has(layer.ind)) fail("layer indices must be unique integers");
    ids.add(layer.ind);
    if (!Number.isFinite(layer.ip) || !Number.isFinite(layer.op) || layer.ip < doc.ip || layer.op > doc.op || layer.op <= layer.ip) fail("layer timing outside composition bounds");
    if (!Array.isArray(layer.shapes) || layer.shapes.length === 0) fail("shape layer must contain shapes");
    for (const group of layer.shapes) {
      if (!group || group.ty !== "gr" || !Array.isArray(group.it) || group.it.length < 2) fail("shape layers must contain standard shape groups with an it array");
      if (group.it[group.it.length - 1]?.ty !== "tr") fail("shape group must end with a transform element");
    }
    walk(layer.shapes, (node, trail) => {
      if (!node || typeof node !== "object" || Array.isArray(node)) return;
      if (node.ty && !SUPPORTED_SHAPES.has(node.ty)) fail("unsupported shape primitive at " + trail + ": " + node.ty);
      if ("x" in node || "expr" in node || "expression" in node) fail("expressions are not supported");
      if ("refId" in node || "p" in node && typeof node.p === "string") fail("external references are not supported");
    });
  }
  return { width: doc.w, height: doc.h, fps: doc.fr, durationSeconds: (doc.op - doc.ip) / doc.fr, layers: doc.layers.length, shapesOnly: true };
}

if (require.main === module) {
  const input = process.argv[2] || path.join(__dirname, "original-shape-pilot.json");
  const doc = JSON.parse(fs.readFileSync(input, "utf8"));
  console.log(JSON.stringify(validateLottie(doc), null, 2));
}
module.exports = { validateLottie };
