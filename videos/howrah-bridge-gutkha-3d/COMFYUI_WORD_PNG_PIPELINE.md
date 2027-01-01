# ComfyUI word-PNG pipeline — Howrah Bridge + Gutkha

## Locked output target

- **720×1280 portrait (9:16)**, individual transparent RGBA PNG per word occurrence.
- 245 manifest entries, IDs GUTKHA-W001 through GUTKHA-W245.
- This 720p target supersedes the earlier 1080×1920 target.
- Blender remains the final scene renderer; these are independent compositing assets, not a slideshow.

## CPU-first GitHub execution boundary

The first feasibility attempt is restricted to GitHub-hosted CPU runners. Do not start RunPod, Comfy API, any paid GPU, or any other billed service. GitHub CPU availability does not guarantee that a diffusion checkpoint can generate premium images within runner time/RAM limits. No model weights or workflow JSON are committed to this repository by this runner.

## Runner contract

scripts/comfyui-word-png-batch.py connects to an already-running ComfyUI API server and runs the first three inventory entries by default. The API workflow must contain:

1. A positive prompt node with inputs.text.
2. A SaveImage output node.
3. A model/workflow configured to render at exactly 720×1280 and produce real transparency (not a fake checkerboard).

Example invocation from the Root Media Cloud repository root:

```bash
python -m pip install requests pillow
python scripts/comfyui-word-png-batch.py \\
  --workflow path/to/api-workflow.json \\
  --prompt-node YOUR_POSITIVE_PROMPT_NODE_ID \\
  --output-node YOUR_SAVE_IMAGE_NODE_ID \\
  --base-url http://127.0.0.1:8188 \\
  --width 720 --height 1280 --limit 3 --require-alpha
```

The runner verifies PNG decode, exact dimensions, an alpha channel with at least one transparent pixel, and records only files actually returned by ComfyUI. It fails closed on missing nodes, timeouts, non-PNG output, wrong dimensions, or missing/fully opaque alpha.

## Pilot and scale-up

- Generate exactly 3 pilot files first.
- Review all three for spelling/word fidelity, scene relevance, realistic premium visual quality, transparent edges, and no clipping.
- Only after pilot approval run --limit 245.
- If CPU inference cannot finish within the GitHub runner limits, stop and report measured failure. Do not substitute placeholder art or claim PNGs exist.
