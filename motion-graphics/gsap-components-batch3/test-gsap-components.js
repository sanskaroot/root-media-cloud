"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const source = fs.readFileSync(__dirname + "/gsap-components.js", "utf8");
const context = { console };
vm.runInNewContext(source, context);
const api = context.RootMotion;
const calls = [];
const timeline = {
  fromTo: (...args) => { calls.push(["fromTo", ...args]); return timeline; },
  to: (...args) => { calls.push(["to", ...args]); return timeline; },
  progress: (value) => { calls.push(["progress", value]); return timeline; },
  pause: () => { calls.push(["pause"]); return timeline; }
};

api.addHindiSafeTextReveal(timeline, "#hindi", { at: 1, duration: 0.8 });
assert.equal(calls[0][1], "#hindi");
assert.equal(calls[0][2].autoAlpha, 0);
assert.equal(calls[0][3].autoAlpha, 1);
assert.equal(calls[0][4], 1);
assert.equal("splitText" in api, false);

api.addStaggerEntrance(timeline, ["#a", "#b", "#c"], { at: 2, stagger: 0.2 });
const staggerCalls = calls.filter(c => c[0] === "fromTo" && ["#a", "#b", "#c"].includes(c[1]));
assert.deepEqual(staggerCalls.map(c => c[4]), [2, 2.2, 2.4]);
assert.throws(() => api.addStaggerEntrance(timeline, ["#a", "#a"]), /unique/);

api.addCameraMove(timeline, "#camera-inner", "#svg-root", { x: 900, y: -500, scale: 9, duration: 1 });
const camera = calls.find(c => c[0] === "to" && c[1] === "#camera-inner");
assert.equal(camera[2].x, 640);
assert.equal(camera[2].y, -360);
assert.equal(camera[2].scale, 2);
assert.equal(camera[2].duration, 1);
assert.throws(() => api.addCameraMove(timeline, "#svg-root", "#svg-root"), /nested camera wrapper/);

api.addSceneTransition(timeline, "#scene", { type: "slide", at: 4 });
assert.throws(() => api.addSceneTransition(timeline, "#scene", { type: "wipe" }), /fade or slide/);
const reduced = api.applyReducedMotion(timeline, true);
assert.equal(reduced, "static-final-frame");
assert.ok(calls.some(c => c[0] === "progress" && c[1] === 1));
assert.ok(calls.some(c => c[0] === "pause"));

for (const c of calls) {
  if (c[0] === "fromTo") {
    assert.ok(c[4] >= 0 && c[4] <= 30, "timeline start must be bounded");
    assert.ok(c[3].duration >= 0.05 && c[3].duration <= 4, "duration must be bounded");
  }
}
console.log("GSAP component contract tests: PASS (bounds, ownership, transitions, reduced motion)");
