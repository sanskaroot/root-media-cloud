"use strict";

/**
 * OpenAI-compatible structured-output adapter for OmniRoute.
 * Secrets and prompt bodies are never logged. The base URL must be configured
 * outside the repository; GitHub-hosted runs require HTTPS.
 */

function resolveEndpoint(baseUrl) {
  if (typeof baseUrl !== "string" || !baseUrl.trim()) {
    throw new Error("OMNIROUTE_BASE_URL is required");
  }
  let url;
  try {
    url = new URL(baseUrl);
  } catch {
    throw new Error("OMNIROUTE_BASE_URL is not a valid URL");
  }
  if (url.username || url.password || url.search || url.hash) {
    throw new Error("OMNIROUTE_BASE_URL must not contain credentials, query, or fragment");
  }
  if (process.env.GITHUB_ACTIONS === "true" && url.protocol !== "https:") {
    throw new Error("GitHub-hosted OmniRoute endpoints must use HTTPS");
  }
  if (!["https:", "http:"].includes(url.protocol)) {
    throw new Error("Only HTTP(S) OmniRoute endpoints are supported");
  }
  const path = url.pathname.replace(/\/+$/, "");
  url.pathname = path.endsWith("/chat/completions") ? path : path + "/chat/completions";
  return url.toString();
}

function createOpenAICompatibleAdapter({
  baseUrl,
  apiKey,
  models = {},
  fetchImpl = globalThis.fetch,
  timeoutMs = 90000,
}) {
  if (typeof apiKey !== "string" || !apiKey.trim()) {
    throw new Error("OMNIROUTE_API_KEY is required");
  }
  if (typeof fetchImpl !== "function") {
    throw new Error("A Fetch-compatible implementation is required");
  }
  const endpoint = resolveEndpoint(baseUrl);

  return Object.freeze({
    async generateStructured(request) {
      if (!request || typeof request.task !== "string" || typeof request.prompt !== "string") {
        throw new Error("Structured LLM request requires task and prompt");
      }
      const model = models[request.task] || models.default;
      if (typeof model !== "string" || !model.trim()) {
        throw new Error(`No model configured for task: ${request.task}`);
      }
      const schema = request.schema && typeof request.schema === "object"
        ? JSON.stringify(request.schema)
        : "Return one valid JSON object.";
      const body = {
        model,
        messages: [
          {
            role: "system",
            content: "Return exactly one JSON object matching this JSON Schema. Do not include markdown fences or commentary. Schema: " + schema,
          },
          { role: "user", content: request.prompt },
        ],
        response_format: { type: "json_object" },
        temperature: 0.2,
        max_tokens: Number.isInteger(request.maxTokens) ? Math.min(Math.max(request.maxTokens, 128), 8192) : 4096,
      };

      let response;
      try {
        response = await fetchImpl(endpoint, {
          method: "POST",
          headers: {
            Authorization: `Bearer ${apiKey}`,
            "Content-Type": "application/json",
            Accept: "application/json",
          },
          body: JSON.stringify(body),
          signal: AbortSignal.timeout(timeoutMs),
        });
      } catch (error) {
        const reason = error && error.name === "TimeoutError" ? "timed out" : "failed";
        throw new Error(`OmniRoute request ${reason}; check endpoint connectivity and retry policy`);
      }
      if (!response || !response.ok) {
        const status = response && Number.isInteger(response.status) ? response.status : "unknown";
        throw new Error(`OmniRoute returned HTTP ${status}`);
      }

      let payload;
      try {
        payload = await response.json();
      } catch {
        throw new Error("OmniRoute returned invalid JSON response envelope");
      }
      const content = payload && payload.choices && payload.choices[0]
        && payload.choices[0].message && payload.choices[0].message.content;
      if (typeof content !== "string" || !content.trim()) {
        throw new Error("OmniRoute response contained no structured content");
      }
      try {
        const parsed = JSON.parse(content);
        if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) {
          throw new Error("Expected a JSON object");
        }
        return parsed;
      } catch {
        throw new Error("OmniRoute model output was not valid JSON; refusing to continue");
      }
    },
  });
}

function createFromEnv(options = {}) {
  const models = {
    research: process.env.SYA_RESEARCH_MODEL,
    outline: process.env.SYA_SCRIPT_MODEL,
    script: process.env.SYA_SCRIPT_MODEL,
    seo: process.env.SYA_SEO_MODEL,
    default: process.env.SYA_DEFAULT_MODEL,
  };
  return createOpenAICompatibleAdapter({
    baseUrl: process.env.OMNIROUTE_BASE_URL,
    apiKey: process.env.OMNIROUTE_API_KEY,
    models,
    ...options,
  });
}

module.exports = { resolveEndpoint, createOpenAICompatibleAdapter, createFromEnv };
