#!/usr/bin/env python3
"""Validate and search Sanskaroot's reusable visual asset JSON library."""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ALLOWED_STATUS = {"needs_review", "approved", "rejected", "archived"}
REQUIRED = {"asset_id", "filename", "release_url", "source_batch", "source_video", "model", "status", "tags"}
SAFE_FILENAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]*\\.png$")


def load_library(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError("library root must be a JSON object")
    return data


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    if data.get("schema_version") != "1.0.0":
        errors.append("schema_version must be 1.0.0")
    assets = data.get("assets")
    if not isinstance(assets, list):
        return errors + ["assets must be an array"]
    if data.get("asset_count") != len(assets):
        errors.append(f"asset_count mismatch: declared {data.get('asset_count')}, actual {len(assets)}")
    seen: set[str] = set()
    for index, asset in enumerate(assets):
        prefix = f"assets[{index}]"
        if not isinstance(asset, dict):
            errors.append(f"{prefix} must be an object")
            continue
        missing = sorted(REQUIRED - set(asset))
        if missing:
            errors.append(f"{prefix} missing required fields: {', '.join(missing)}")
            continue
        asset_id = asset["asset_id"]
        if not isinstance(asset_id, str) or not asset_id.strip():
            errors.append(f"{prefix}.asset_id must be a non-empty string")
        elif asset_id in seen:
            errors.append(f"duplicate asset_id: {asset_id}")
        else:
            seen.add(asset_id)
        filename = asset["filename"]
        if not isinstance(filename, str) or not SAFE_FILENAME.fullmatch(filename):
            errors.append(f"{prefix}.filename must be a safe .png filename")
        url = asset["release_url"]
        parsed = urlparse(url) if isinstance(url, str) else None
        if not parsed or parsed.scheme != "https" or parsed.netloc != "github.com":
            errors.append(f"{prefix}.release_url must be an HTTPS GitHub Release URL")
        elif isinstance(filename, str) and not parsed.path.endswith("/" + filename):
            errors.append(f"{prefix}.release_url path must end with filename {filename}")
        if asset["status"] not in ALLOWED_STATUS:
            errors.append(f"{prefix}.status is unsupported: {asset['status']}")
        tags = asset["tags"]
        if not isinstance(tags, list) or not tags or any(not isinstance(t, str) or not t.strip() for t in tags):
            errors.append(f"{prefix}.tags must be a non-empty array of non-empty strings")
        for field in ("source_batch", "source_video", "model"):
            if not isinstance(asset[field], str) or not asset[field].strip():
                errors.append(f"{prefix}.{field} must be a non-empty string")
    return errors


def search(data: dict, tags: list[str] | None = None, status: str | None = None,
           batch: str | None = None) -> list[dict]:
    wanted = {tag.casefold() for tag in (tags or [])}
    matches = []
    for asset in data.get("assets", []):
        asset_tags = {tag.casefold() for tag in asset.get("tags", [])}
        if wanted and not wanted.issubset(asset_tags):
            continue
        if status and asset.get("status") != status:
            continue
        if batch and asset.get("source_batch") != batch:
            continue
        matches.append(asset)
    return sorted(matches, key=lambda item: item.get("asset_id", ""))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--library", type=Path, default=Path("library/assets/printing-again-v1.json"))
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate", help="validate catalogue structure and metadata")
    find = sub.add_parser("search", help="search assets by exact tags/status/source batch")
    find.add_argument("--tag", action="append", default=[])
    find.add_argument("--status", choices=sorted(ALLOWED_STATUS))
    find.add_argument("--batch")
    args = parser.parse_args(argv)
    try:
        data = load_library(args.library)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    errors = validate(data)
    if args.command == "validate":
        if errors:
            print("\\n".join(f"ERROR: {item}" for item in errors), file=sys.stderr)
            return 1
        print(f"VALID: {len(data['assets'])} assets; schema {data['schema_version']}")
        return 0
    if errors:
        print("ERROR: refusing search on invalid library: " + "; ".join(errors), file=sys.stderr)
        return 1
    results = search(data, args.tag, args.status, args.batch)
    print(json.dumps({"count": len(results), "assets": results}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
