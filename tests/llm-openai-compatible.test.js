"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const { resolveEndpoint, createOpenAICompatibleAdapter } = require("../src/llm/openai-compatible");

function response(content, status = 200) {
  return new Response(JSON.stringify({ choices: [{ message: { content } }] }), {
    status,
    headers: { "content-type": "application/json" },
  });
}

test("resolves an OpenAI-compatible chat completions endpoint", () => {
  assert.equal(resolveEndpoint("https://route.example/v1/"), "https://route.example/v1/chat/completions");
});

test("rejects credentials and query strings in base URL", () => {
  assert.throws(() => resolveEndpoint("https://user:pass@route.example/v1"), /must not contain credentials/);
  assert.throws(() => resolveEndpoint("https://route.example/v1?token=x"), /must not contain credentials/);
});

test("sends schema-constrained request and parses JSON object", async () => {
  let captured;
  const adapter = createOpenAICompatibleAdapter({
    baseUrl: "https://route.example/v1",
    apiKey: "test-secret",
    models: { script: "test-model" },
    fetchImpl: async (url, options) => {
      captured = { url, options, body: JSON.parse(options.body) };
      return response('{"title":"नमस्कार","scenes":[]}');
    },
  });
  const result = await adapter.generateStructured({
    task: "script",
    prompt: "Create a short Hindi script",
    schema: { type: "object" },
    maxTokens: 500,
  });
  assert.deepEqual(result, { title: "नमस्कार", scenes: [] });
  assert.equal(captured.url, "https://route.example/v1/chat/completions");
  assert.equal(captured.options.headers.Authorization, "Bearer test-secret");
  assert.equal(captured.body.model, "test-model");
  assert.deepEqual(captured.body.response_format, { type: "json_object" });
  assert.match(captured.body.messages[0].content, /JSON Schema/);
});

test("fails closed when model is not configured", async () => {
  const adapter = createOpenAICompatibleAdapter({
    baseUrl: "https://route.example/v1",
    apiKey: "test-secret",
    models: {},
    fetchImpl: async () => response("{}"),
  });
  await assert.rejects(
    adapter.generateStructured({ task: "script", prompt: "x" }),
    /No model configured/,
  );
});

test("rejects non-JSON model output", async () => {
  const adapter = createOpenAICompatibleAdapter({
    baseUrl: "https://route.example/v1",
    apiKey: "test-secret",
    models: { script: "test-model" },
    fetchImpl: async () => response("not json"),
  });
  await assert.rejects(
    adapter.generateStructured({ task: "script", prompt: "x" }),
    /not valid JSON/,
  );
});

test("requires API key and HTTPS in GitHub Actions", () => {
  assert.throws(() => createOpenAICompatibleAdapter({
    baseUrl: "https://route.example/v1", apiKey: "", models: {},
  }), /OMNIROUTE_API_KEY is required/);
  const previous = process.env.GITHUB_ACTIONS;
  process.env.GITHUB_ACTIONS = "true";
  try {
    assert.throws(() => resolveEndpoint("http://127.0.0.1:20128/v1"), /must use HTTPS/);
  } finally {
    if (previous === undefined) delete process.env.GITHUB_ACTIONS;
    else process.env.GITHUB_ACTIONS = previous;
  }
});
