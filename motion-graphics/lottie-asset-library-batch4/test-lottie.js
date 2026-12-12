"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { validateLottie } = require("./validate-lottie");
const fixture = JSON.parse(fs.readFileSync(path.join(__dirname, "original-shape-pilot.json"), "utf8"));

const accepted = validateLottie(fixture);
assert.deepEqual(accepted, { width:1280, height:720, fps:24, durationSeconds:10, layers:2, shapesOnly:true });

const badSize = structuredClone(fixture); badSize.w = 4096;
assert.throws(() => validateLottie(badSize), /dimensions/);
const badFps = structuredClone(fixture); badFps.fr = 120;
assert.throws(() => validateLottie(badFps), /frame rate/);
const badDuration = structuredClone(fixture); badDuration.op = 2400;
assert.throws(() => validateLottie(badDuration), /duration/);
const externalAsset = structuredClone(fixture); externalAsset.assets = [{id:"image_0",p:"image.png"}];
assert.throws(() => validateLottie(externalAsset), /assets/);
const textLayer = structuredClone(fixture); textLayer.layers[0].ty = 5;
assert.throws(() => validateLottie(textLayer), /vector shape/);
const unsupportedShape = structuredClone(fixture); unsupportedShape.layers[0].shapes[0].it[0].ty = "sh";
assert.throws(() => validateLottie(unsupportedShape), /unsupported shape/);
const expression = structuredClone(fixture); expression.layers[0].shapes[0].x = "time*10";
assert.throws(() => validateLottie(expression), /expressions/);
const duplicateLayer = structuredClone(fixture); duplicateLayer.layers[1].ind = duplicateLayer.layers[0].ind;
assert.throws(() => validateLottie(duplicateLayer), /unique integers/);
const overlongLayer = structuredClone(fixture); overlongLayer.layers[0].op = 241;
assert.throws(() => validateLottie(overlongLayer), /timing/);
const emptyShapes = structuredClone(fixture); emptyShapes.layers[0].shapes = [];
assert.throws(() => validateLottie(emptyShapes), /must contain shapes/);
const unwrappedShapes = structuredClone(fixture); unwrappedShapes.layers[0].shapes = unwrappedShapes.layers[0].shapes[0].it;
assert.throws(() => validateLottie(unwrappedShapes), /standard shape groups/);
const missingGroupTransform = structuredClone(fixture); missingGroupTransform.layers[0].shapes[0].it.pop();
assert.throws(() => validateLottie(missingGroupTransform), /must end with a transform/);

console.log("Lottie asset contract tests: 12/12 PASS");
