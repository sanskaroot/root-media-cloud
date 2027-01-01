# ComfyUI word-PNG pipeline — Howrah Bridge + Gutkha

This repository-owned runner sends one prompt per exact word occurrence to the user's already-running ComfyUI server. It does not install models, download checkpoints, start a GPU runtime, or call a paid provider.

## Required once on the ComfyUI machine

1. Start the user's own ComfyUI fork and confirm its local API responds at http://127.0.0.1:8188/system_stats.
2. Load the intended image workflow in ComfyUI, choose a locally installed checkpoint/model, and export it as **API format** JSON.
3. The workflow must contain a positive prompt node with an `inputs.text` field and a final SaveImage node. For the target deliverable, it must produce a true RGBA PNG with transparent background at exactly 1080×1920.
4. Copy the API workflow JSON into the Root Media Cloud working tree (do not commit large model files or credentials).

## 3-word pilot

From the Root Media Cloud repository root:

```bash
python -m pip install requests pillow
python scripts/comfyui-word-png-batch.py \
  --workflow path/to/your-api-workflow.json \
  --prompt-node YOUR_POSITIVE_PROMPT_NODE_ID \
  --output-node YOUR_SAVE_IMAGE_NODE_ID \
  --base-url http://127.0.0.1:8188 \
  --limit 3 --require-alpha
```

The default pilot selects the first three canonical inventory entries. It writes individual files under `assets/comfyui/gutkha/words/` and a report. It fails closed on missing nodes, timeouts, non-PNG output, wrong dimensions, or missing alpha.

If the chosen model/workflow cannot emit transparency, run a clearly labelled opaque visual test only with `--allow-opaque`; those files are not accepted as final transparent PNGs. Do not silently treat opaque images as transparent.

## Scale-up

After manually reviewing all three pilot images for realistic premium quality and scene relevance, run with `--limit 245`. Do not run the full batch before the pilot passes. Keep the workflow JSON and model files local unless they are explicitly approved for repository storage.
