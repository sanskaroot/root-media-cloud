# Film Studio LLM adapters — Batch 2

- `adapter.js`: replaceable structured-output interface.
- `manual-import.js`: explicit no-install fallback that accepts structured data already supplied to the process in memory. It does not pretend GitHub Actions can call the ChatGPT model.
- `llama-cpp.js`: optional local CPU adapter. It requires a preinstalled llama.cpp CLI and a model file path + exact SHA-256; it uses one CPU thread by default, asks for schema-constrained JSON and validates output before returning. It does not download models or call external APIs.

No production LLM is selected in Batch 2 until a real Hindi quality/resource/license bakeoff passes. Qwen2.5-0.5B GGUF remains a candidate only.


## OmniRoute adapter (SYA v1)
- `openai-compatible.js` implements the existing structured-output adapter contract over OpenAI-compatible `/chat/completions`.
- Runtime configuration is environment-only: `OMNIROUTE_BASE_URL`, `OMNIROUTE_API_KEY`, `SYA_RESEARCH_MODEL`, `SYA_SCRIPT_MODEL`, and optional `SYA_SEO_MODEL`.
- GitHub Actions requires a reachable HTTPS endpoint. A local `127.0.0.1` OmniRoute URL is not reachable from a GitHub-hosted runner; do not expose it with an unapproved tunnel or commit a key.
- Responses must be valid JSON objects; malformed output, missing models, HTTP errors and timeouts fail closed. The adapter never logs prompts or key values.
- Contract tests use a mocked Fetch response only. No live provider call or model-quality result is claimed.
