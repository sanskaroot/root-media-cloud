const assert = require("node:assert/strict");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const { validateArtifact } = require("../.github/scripts/create_pilot_pr.js");

const valid = [
  "# Goose Worker Pilot Note",
  "",
  "## Purpose",
  "A harmless documentation-only pilot.",
  "",
  "## Allowed Capabilities",
  "Read two fixed context documents and write one fixed note.",
  "",
  "## Safety Boundaries",
  "No shell, network, Git, credentials, deployment or publishing tools.",
  "",
  "## Verification",
  "The fixed note passed deterministic local validation.",
  "",
].join("\n");

const dir = fs.mkdtempSync(path.join(os.tmpdir(), "goose-pilot-validator-"));
const file = path.join(dir, "AGENT_PILOT.md");

try {
  fs.writeFileSync(file, valid);
  assert.equal(validateArtifact(file), valid);

  fs.writeFileSync(file, valid.replace("No shell", "GROQ_API_KEY=example; no shell"));
  assert.throws(() => validateArtifact(file), /disallowed link, markup or credential-like pattern/);

  fs.writeFileSync(file, valid.replace("No shell", "gsk_ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"));
  assert.throws(() => validateArtifact(file), /disallowed link, markup or credential-like pattern/);

  fs.writeFileSync(file, valid.replace("No shell", "No shell. See https://example.invalid"));
  assert.throws(() => validateArtifact(file), /disallowed link, markup or credential-like pattern/);

  fs.writeFileSync(file, "# Goose Worker Pilot Note\n" + "x".repeat(150));
  assert.throws(() => validateArtifact(file), /missing a required heading/);

  fs.writeFileSync(file, "x".repeat(6001));
  assert.throws(() => validateArtifact(file), /size is outside/);

  const link = path.join(dir, "symlink.md");
  fs.symlinkSync(file, link);
  assert.throws(() => validateArtifact(link), /not a regular file/);

  console.log("GOOSE_PILOT_PR_VALIDATOR_TESTS: PASS (6 assertions)");
} finally {
  fs.rmSync(dir, { recursive: true, force: true });
}
