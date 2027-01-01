# Existing fork capability audit — 2027-01-01

## REGISTER FIRST
Audit the user's already-forked visual tools before asking for a model filename or choosing a generation route. Scope: `sanskaroot/ComfyUI`, `sanskaroot/HyCanvas`, `sanskaroot/Graphite`, and `sanskaroot/opentempl`. Preserve the 245-entry Howrah Bridge + Gutkha inventory and 720×1280 transparent PNG target. No chat image generation, no new paid provider, no new credentials, no laptop/remote execution, and no destructive changes.

## Findings
- **ComfyUI:** correct native diffusion inference engine and API. Fork source includes model-management/runtime code and example blueprints, but no checkpoint weights were found in its repository tree; blueprints reference external checkpoint filenames. Existing CPU smoke only proves API boot. It is the only audited fork that directly supports the intended local diffusion-image generation pipeline, once a model checkpoint and API workflow are actually present.
- **HyCanvas:** includes an image-generation subsystem, separate image-provider configuration, model catalogue and MCP tool surface. Source shows bring-your-own-key provider architecture (OpenAI-compatible/Anthropic family; image-capable presets include OpenAI, Zhipu/CogView and Together/FLUX; provider catalog also includes OpenRouter). It is not a free local checkpoint runtime; generation requires a configured provider credential and may incur usage charges. Do not invoke or configure without explicit approval.
- **Graphite:** vector/procedural design editor and export engine. Useful for vector overlays and compositing, not a text-to-image diffusion model or painterly image inference runtime.
- **OpenTempl:** design/template MCP with create/edit/preview and asset search tools; live MCP discovery already returned 14 tools, with no explicit image-generation or PNG-export tool. Its editor export code exists, but no verified path to generate the requested premium painterly source imagery by itself.
- **Krita/Inkscape/Blender:** previously identified as creative/production tools, not independent text-to-image model runtimes. No corresponding `sanskaroot/krita`, `sanskaroot/inkscape`, or `sanskaroot/blender` repositories were found under those exact names in the earlier repository audit; do not claim they are present as user forks.

## Decision
Keep ComfyUI as the production image engine. Reuse Graphite/OpenTempl only downstream for vector/layout tasks where useful. HyCanvas is a conditional external-provider route only, not selected because it requires BYO credentials and can create metered usage. Do not start the 245 batch until a checkpoint and API workflow are present and a 3-image pilot passes real alpha/dimension/visual QC.

## Evidence
- Read live default branches and recursive trees for the four existing forks.
- Read `HyCanvas/backend/internal/ai/provider.go`, `image.go`, `registry.go`, `backend/internal/httpapi/mcp.go`, `backend/internal/aistudio/generate.go`.
- Read `Graphite/README.md`, `opentempl/api/mcp.ts`, `ComfyUI/app/model_manager.py`, and an included Hunyuan3D blueprint.
- ComfyUI tree contained blueprints and model-loader code, not actual model weight files.
- No generation jobs or model downloads were started.

## Status
PARTIAL — audit complete; actual PNG generation remains blocked on a real ComfyUI checkpoint + API workflow or explicit approval for a metered external provider.
