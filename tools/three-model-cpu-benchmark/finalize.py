#!/usr/bin/env python3
"""Aggregate and verify the three independent CPU benchmark artifacts."""
import argparse
import hashlib
import json
from pathlib import Path
from PIL import Image

MODELS = ("sdxs", "turbo", "hyper_sdxl")
EXPECTED_SEEDS = (42, 43, 44, 45, 46)
SIZE = (512, 512)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    results = {}
    all_files = []
    complete = True

    for model in MODELS:
        manifest_path = args.input_dir / f"manifest-{model}.json"
        if not manifest_path.is_file():
            results[model] = {"status": "missing_manifest", "images": [], "images_generated": 0, "errors": ["Artifact manifest missing"]}
            complete = False
            continue

        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        checked = []
        for row in data.get("images", []):
            image_path = args.input_dir / row.get("file", "")
            try:
                if not image_path.is_file() or image_path.stat().st_size == 0:
                    raise ValueError("Image file missing or empty")
                with Image.open(image_path) as im:
                    im.verify()
                with Image.open(image_path) as im:
                    if im.format != "PNG" or im.size != SIZE:
                        raise ValueError(f"Unexpected image metadata: {im.format} {im.size}")
                actual_sha = sha256(image_path)
                if actual_sha != row.get("sha256"):
                    raise ValueError("SHA-256 mismatch")
                checked.append({
                    "seed": row["seed"],
                    "file": image_path.name,
                    "bytes": image_path.stat().st_size,
                    "sha256": actual_sha,
                    "inference_seconds": row.get("inference_seconds"),
                    "save_seconds": row.get("save_seconds"),
                    "qc": "PASS",
                })
                all_files.append(image_path)
            except Exception as exc:
                complete = False
                data.setdefault("errors", []).append({
                    "stage": "aggregate_qc",
                    "file": row.get("file"),
                    "message": str(exc),
                })

        seeds = sorted(x["seed"] for x in checked)
        model_ok = data.get("status") == "success" and seeds == list(EXPECTED_SEEDS) and len(checked) == 5
        if not model_ok:
            complete = False
        results[model] = {
            "status": "success" if model_ok else data.get("status", "partial"),
            "model_id": data.get("model_id"),
            "adapter_or_vae": data.get("adapter_or_vae"),
            "prompt": data.get("prompt"),
            "device": data.get("device"),
            "resolution": data.get("resolution"),
            "steps": data.get("steps"),
            "pipeline_load_seconds": data.get("pipeline_load_seconds"),
            "batch_generation_seconds": data.get("batch_generation_seconds"),
            "images_generated": len(checked),
            "images": checked,
            "errors": data.get("errors", []),
            "source_manifest": manifest_path.name,
        }

    total = sum(x["images_generated"] for x in results.values())
    summary = {
        "benchmark": "three-model-cpu-image-benchmark",
        "status": "GREEN" if complete and total == 15 else "PARTIAL",
        "expected_images": 15,
        "verified_images": total,
        "same_prompt_and_seed_set": False,
        "prompt_files": [f"prompt-{model}.txt" for model in MODELS],
        "seeds": list(EXPECTED_SEEDS),
        "resolution": "512x512",
        "device": "GitHub Actions standard CPU runner",
        "models": results,
    }
    (args.output_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Three-model CPU image benchmark",
        "",
        f"**Status:** {summary['status']}  ",
        f"**Verified images:** {total}/15  ",
        "**Prompts:** model-specific; see each prompt-<model>.txt file  ",
        "**Seeds:** 42, 43, 44, 45, 46  ",
        "**Resolution:** 512×512  ",
        "",
        "| Model | Result | Images | Model load (s) | Generation batch (s) |",
        "|---|---:|---:|---:|---:|",
    ]
    for model in MODELS:
        item = results[model]
        lines.append(
            f"| {model} | {item['status']} | {item['images_generated']}/5 | "
            f"{item.get('pipeline_load_seconds', '—')} | {item.get('batch_generation_seconds', '—')} |"
        )
    lines.extend(["", "## Model-specific prompts", ""])
    for model in MODELS:
        lines.append(f"- **{model}:** {results[model].get('prompt', 'Prompt not recorded')}")
    lines.extend(["", "## Per-image timing", "", "| Model | Seed | Inference (s) | Save (s) | File |", "|---|---:|---:|---:|---|"])
    for model in MODELS:
        for row in results[model]["images"]:
            lines.append(
                f"| {model} | {row['seed']} | {row.get('inference_seconds')} | "
                f"{row.get('save_seconds')} | {row['file']} |"
            )
    lines.extend(["", "## Failure details", ""])
    failures = []
    for model in MODELS:
        for error in results[model]["errors"]:
            failures.append(f"- **{model}:** {error}")
    lines.extend(failures or ["None."])
    (args.output_dir / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    checksum_lines = [f"{sha256(p)}  {p.name}" for p in sorted(all_files)]
    (args.output_dir / "sha256.txt").write_text("\n".join(checksum_lines) + ("\n" if checksum_lines else ""), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0 if complete and total == 15 else 1


if __name__ == "__main__":
    raise SystemExit(main())
