#!/usr/bin/env node
"use strict";

// Trusted post-agent step. This script reads one untrusted Markdown artifact,
// validates it as data, and uses the job-scoped GitHub token only to create a
// feature branch and PR. It never executes artifact content.

const fs = require("node:fs");
const path = require("node:path");

const REQUIRED_HEADINGS = [
  "# Goose Worker Pilot Note",
  "## Purpose",
  "## Allowed Capabilities",
  "## Safety Boundaries",
  "## Verification",
];
const MAX_BYTES = 6000;
const TARGET_PATH = "docs/goose-worker-pilot/AGENT_PILOT.md";

function fail(message) {
  process.stderr.write(message + "\n");
  process.exit(1);
}

function rejectArtifact(message) {
  throw new Error(message);
}

function validateArtifact(filePath) {
  const absolute = path.resolve(filePath);
  const stat = fs.lstatSync(absolute);
  if (!stat.isFile() || stat.isSymbolicLink()) rejectArtifact("Pilot artifact is not a regular file.");
  if (stat.size < 100 || stat.size > MAX_BYTES) rejectArtifact("Pilot artifact size is outside the permitted range.");
  const content = fs.readFileSync(absolute, "utf8");
  if (content.includes("\\0")) rejectArtifact("Pilot artifact contains invalid control data.");
  if (/[\\x00-\\x08\\x0B\\x0C\\x0E-\\x1F]/.test(content)) rejectArtifact("Pilot artifact contains unsupported control characters.");
  for (const heading of REQUIRED_HEADINGS) {
    if (!content.includes(heading)) rejectArtifact("Pilot artifact is missing a required heading.");
  }
  const forbidden = [
    /GROQ_API_KEY\\s*[:=]/i,
    /\\bgh[pousr]_[A-Za-z0-9]{20,}\\b/,
    /\\bgithub_pat_[A-Za-z0-9_]{20,}\\b/,
    /\\bgsk_[A-Za-z0-9]{20,}\\b/i,
    /Bearer\\s+[A-Za-z0-9._~+/-]{16,}/i,
    /https?:\\/\\//i,
    /<script/i,
    /!\\[[^\\]]*\\]\\(/,
    /\\[[^\\]]+\\]\\(/,
  ];
  if (forbidden.some((pattern) => pattern.test(content))) {
    rejectArtifact("Pilot artifact contains a disallowed link, markup or credential-like pattern.");
  }
  return content.endsWith("\\n") ? content : content + "\\n";
}

async function main() {
  const token = process.env.GITHUB_TOKEN;
  const repository = process.env.GITHUB_REPOSITORY;
  const runId = process.env.GITHUB_RUN_ID;
  const attempt = process.env.GITHUB_RUN_ATTEMPT || "1";
  const artifactPath = process.env.PILOT_FILE;
  if (!token || !repository || !/^\d+$/.test(runId || "") || !/^\d+$/.test(attempt) || !artifactPath) {
    fail("Trusted PR step is missing required workflow metadata.");
  }
  const [owner, repo] = repository.split("/");
  if (!owner || !repo || repository.split("/").length !== 2) fail("Repository metadata is invalid.");

  const content = validateArtifact(artifactPath);
  const apiBase = "https://api.github.com";
  async function api(method, endpoint, body) {
    const response = await fetch(apiBase + endpoint, {
      method,
      headers: {
        "Accept": "application/vnd.github+json",
        "Authorization": "Bearer " + token,
        "X-GitHub-Api-Version": "2022-11-28",
        "Content-Type": "application/json",
      },
      body: body === undefined ? undefined : JSON.stringify(body),
    });
    if (!response.ok) fail("GitHub API request failed (" + response.status + ") for " + method + " " + endpoint);
    return response.status === 204 ? {} : response.json();
  }

  const baseRef = await api("GET", `/repos/${owner}/${repo}/git/ref/heads/main`);
  const baseSha = baseRef.object && baseRef.object.sha;
  if (!baseSha) fail("Could not resolve main branch SHA.");
  const baseCommit = await api("GET", `/repos/${owner}/${repo}/git/commits/${baseSha}`);
  const baseTree = baseCommit.tree && baseCommit.tree.sha;
  if (!baseTree) fail("Could not resolve main tree SHA.");
  const treeSnapshot = await api("GET", `/repos/${owner}/${repo}/git/trees/${baseTree}?recursive=1`);
  if (treeSnapshot.truncated) fail("Main tree response was truncated; refusing to create a PR without a complete path check.");
  if ((treeSnapshot.tree || []).some((entry) => entry.path === TARGET_PATH)) {
    fail("The fixed pilot target already exists on main; refusing to overwrite it.");
  }

  const blob = await api("POST", `/repos/${owner}/${repo}/git/blobs`, {
    content,
    encoding: "utf-8",
  });
  const tree = await api("POST", `/repos/${owner}/${repo}/git/trees`, {
    base_tree: baseTree,
    tree: [{ path: TARGET_PATH, mode: "100644", type: "blob", sha: blob.sha }],
  });
  const commit = await api("POST", `/repos/${owner}/${repo}/git/commits`, {
    message: "Add Goose documentation-only worker pilot result",
    tree: tree.sha,
    parents: [baseSha],
  });
  const branch = `goose/worker-pilot-${runId}-${attempt}`;
  await api("POST", `/repos/${owner}/${repo}/git/refs`, {
    ref: "refs/heads/" + branch,
    sha: commit.sha,
  });
  const pr = await api("POST", `/repos/${owner}/${repo}/pulls`, {
    title: "Goose restricted worker — documentation-only pilot",
    head: branch,
    base: "main",
    body: [
      "## Summary",
      "Adds the single fixed Markdown output from the restricted Goose documentation-only pilot.",
      "",
      "## Safety",
      "- Agent ran in a network-disabled Docker container with a clean tracked-file workspace.",
      "- Goose received only the restricted stdio MCP tools; no shell, Git, network, or GitHub write token.",
      "- This PR was created by a separate trusted workflow job after strict artifact/path validation.",
      "- No workflow, security, register, or production files are changed.",
      "",
      "Human review required. This PR is not merged automatically.",
    ].join("\n"),
  });

  process.stdout.write("GOOSE_PILOT_PR_CREATED=true\n");
  process.stdout.write("PILOT_BRANCH=" + branch + "\n");
  process.stdout.write("PILOT_COMMIT_SHA=" + commit.sha + "\n");
  process.stdout.write("PILOT_PR_URL=" + pr.html_url + "\n");
}

module.exports = { validateArtifact };

if (require.main === module) {
  main().catch(() => fail("Trusted PR creation failed; sensitive response details were suppressed."));
}
