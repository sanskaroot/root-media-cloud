#!/usr/bin/env python3
"""Validate Chapter 03 source-to-board coverage metadata (stdlib only)."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CHAPTER = ROOT / "production" / "sanskaroot-kids" / "chapter-03"
SOURCE = CHAPTER / "source.md"
MANIFEST = CHAPTER / "coverage-manifest.json"
STORYBOARD = CHAPTER / "storyboard.md"


def git_blob_sha(text: str) -> str:
    payload = text.encode("utf-8")
    header = f"blob {len(payload)}\\0".encode("ascii")
    return hashlib.sha1(header + payload).hexdigest()


def parse_table_cells(lines: list[str]) -> list[tuple[int, int, str]]:
    found: list[tuple[int, int, str]] = []
    for line_no, raw in enumerate(lines, start=1):
        stripped = raw.strip()
        if not stripped.startswith("|") or "---" in stripped:
            continue
        cells = [cell.strip() for cell in stripped.split("|")[1:-1]]
        for column, value in enumerate(cells, start=1):
            found.append((line_no, column, value))
    return found


def storyboard_board_ids(text: str) -> set[str]:
    ids = set(re.findall(r"BRD-\\d{3}", text))
    for start, end in re.findall(r"BRD-(\\d{3})[–-]BRD-(\\d{3})", text):
        ids.update(f"BRD-{number:03d}" for number in range(int(start), int(end) + 1))
    return ids


def main() -> int:
    source_text = SOURCE.read_text(encoding="utf-8")
    source_lines = source_text.splitlines()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    storyboard_text = STORYBOARD.read_text(encoding="utf-8")

    errors: list[str] = []
    if git_blob_sha(source_text) != manifest.get("source_blob_sha"):
        errors.append("source.md Git blob SHA does not match manifest")

    expected = {
        number: raw
        for number, raw in enumerate(source_lines, start=1)
        if raw.strip() and not raw.startswith("> ")
    }
    inventory = manifest.get("inventory", [])
    by_line = {item.get("line"): item for item in inventory}

    if len(inventory) != len(by_line):
        errors.append("duplicate or missing source line numbers in inventory")
    if set(by_line) != set(expected):
        missing = sorted(set(expected) - set(by_line))
        extra = sorted(set(by_line) - set(expected))
        errors.append(f"source-line inventory mismatch; missing={missing}; extra={extra}")

    seen_ids: set[str] = set()
    board_ids = storyboard_board_ids(storyboard_text)
    for line_no, item in by_line.items():
        expected_id = f"SRC-L{line_no:03d}"
        if item.get("id") != expected_id:
            errors.append(f"line {line_no}: expected ID {expected_id}")
        if item.get("id") in seen_ids:
            errors.append(f"duplicate source ID {item.get('id')}")
        seen_ids.add(item.get("id"))
        if item.get("text") != expected.get(line_no):
            errors.append(f"line {line_no}: source text differs from manifest")
        if not item.get("board_ids"):
            errors.append(f"line {line_no}: no board mapping")
        if not item.get("narration_segment_ids"):
            errors.append(f"line {line_no}: no narration segment mapping")
        for board_id in item.get("board_ids", []):
            if board_id not in board_ids:
                errors.append(f"line {line_no}: board {board_id} is not declared in storyboard")

    actual_cells = parse_table_cells(source_lines)
    manifest_cells = manifest.get("table_cells", [])
    actual_signature = [(line, col, value) for line, col, value in actual_cells]
    manifest_signature = [
        (cell.get("source_line"), cell.get("column"), cell.get("value"))
        for cell in manifest_cells
    ]
    if actual_signature != manifest_signature:
        errors.append(
            f"table-cell inventory mismatch; source={len(actual_signature)}, "
            f"manifest={len(manifest_signature)}"
        )

    required_ranges = [(236, 240), (242, 247), (248, 253), (254, 262),
                       (264, 272), (273, 277), (281, 300)]
    for start, end in required_ranges:
        for line_no in range(start, end + 1):
            if line_no in expected and line_no not in by_line:
                errors.append(f"required MCQ/solution source line {line_no} is unmapped")

    if manifest.get("counts", {}).get("instructional_source_lines") != len(expected):
        errors.append("manifest instructional_source_lines count is stale")
    if manifest.get("counts", {}).get("table_cells") != len(actual_cells):
        errors.append("manifest table_cells count is stale")

    print(f"Source lines inventoried: {len(inventory)} / {len(expected)}")
    print(f"Table cells inventoried: {len(manifest_cells)} / {len(actual_cells)}")
    print(f"Storyboard board IDs referenced: {len(board_ids)}")
    if errors:
        print("COVERAGE VALIDATION: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("COVERAGE VALIDATION: PASS (mapping integrity only; no render/audio claim)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
