# Film Studio LLM adapters — Batch 2

- `adapter.js`: replaceable structured-output interface.
- `manual-import.js`: explicit no-install fallback that accepts structured data already supplied to the process in memory. It does not pretend GitHub Actions can call the ChatGPT model.
- `llama-cpp.js`: optional local CPU adapter. It requires a preinstalled llama.cpp CLI and a model file path + exact SHA-256; it uses one CPU thread by default, asks for schema-constrained JSON and validates output before returning. It does not download models or call external APIs.

No production LLM is selected in Batch 2 until a real Hindi quality/resource/license bakeoff passes. Qwen2.5-0.5B GGUF remains a candidate only.
