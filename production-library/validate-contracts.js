"use strict";
const fs = require("node:fs");
const path = require("node:path");
const schema = JSON.parse(fs.readFileSync(path.join(__dirname, "contracts.v1.schema.json"), "utf8"));

function assert(condition, message) { if (!condition) throw new Error(message); }
function validate(doc) {
  assert(doc && typeof doc === "object" && !Array.isArray(doc), "contract must be an object");
  assert(doc.schema_version === "1.0.0", "unsupported schema_version");
  const defs = schema.$defs;
  const kind = doc.kind;
  assert(["project","scene","asset","job"].includes(kind), "unsupported contract kind");
  const def = defs[kind];
  for (const key of def.required) assert(Object.prototype.hasOwnProperty.call(doc,key), "missing " + key);
  for (const key of Object.keys(doc)) assert(Object.prototype.hasOwnProperty.call(def.properties,key), "unexpected property " + key);
  const checkId = value => typeof value === "string" && /^[a-z][a-z0-9_-]{2,63}$/.test(value);
  if (kind === "project") {
    assert(checkId(doc.project_id), "invalid project_id");
    assert(typeof doc.title === "string" && doc.title.length>0 && doc.title.length<=160, "invalid title");
    assert(typeof doc.language === "string" && /^[a-z]{2}(-[A-Z]{2})?$/.test(doc.language), "invalid language");
    const p=doc.profile;
    assert(p && p.width>=320 && p.width<=1920 && p.height>=240 && p.height<=1080, "invalid render profile");
    assert([24,25,30].includes(p.fps) && p.video_codec==="h264" && ["aac","none"].includes(p.audio_codec), "unsupported render profile");
    assert(doc.approval.before_render===true && doc.approval.before_publish===true, "human approval gates are mandatory");
  } else if (kind === "scene") {
    assert(checkId(doc.scene_id)&&checkId(doc.project_id), "invalid scene/project ID");
    assert(Number.isInteger(doc.sequence)&&doc.sequence>=0, "invalid sequence");
    assert(Number.isFinite(doc.duration_seconds)&&doc.duration_seconds>0&&doc.duration_seconds<=600, "invalid scene duration");
    assert(doc.owner==="hyperframes" && doc.motion_owner==="gsap", "scene/motion ownership conflict");
    assert(Array.isArray(doc.assets)&&new Set(doc.assets).size===doc.assets.length&&doc.assets.every(checkId), "invalid asset references");
    assert(Array.isArray(doc.text)&&doc.text.every(x=>typeof x==="string"), "text must remain complete strings");
  } else if (kind === "asset") {
    assert(checkId(doc.asset_id), "invalid asset_id");
    assert(["image/svg+xml","application/lottie+json","audio/wav","video/mp4","font/otf","font/ttf"].includes(doc.media_type), "unsupported media type");
    assert(/^[a-f0-9]{64}$/.test(doc.sha256), "invalid sha256");
    assert(typeof doc.source==="string"&&doc.source.length>0&&typeof doc.license==="string"&&doc.license.length>0, "asset provenance/license required");
    assert(typeof doc.commercial_use==="boolean"&&typeof doc.redistribution_allowed==="boolean", "asset rights must be explicit");
  } else if (kind === "job") {
    assert(checkId(doc.job_id), "invalid job_id");
    assert(typeof doc.idempotency_key==="string"&&doc.idempotency_key.length>=16&&doc.idempotency_key.length<=128, "invalid idempotency key");
    assert(["storyboard","scene_animation","audio_sync","caption","render","qc"].includes(doc.job_type), "unsupported job type");
    assert(Array.isArray(doc.dependencies)&&new Set(doc.dependencies).size===doc.dependencies.length&&doc.dependencies.every(checkId), "invalid job dependencies");
    assert(doc.concurrency===1, "concurrency must remain one");
    assert(Number.isInteger(doc.retry_limit)&&doc.retry_limit>=0&&doc.retry_limit<=3, "invalid retry limit");
    assert(typeof doc.checkpoint==="string"&&doc.checkpoint.length>0&&doc.approval_required===true, "resumable checkpoint and approval gate required");
  }
  return true;
}
module.exports={validate};
