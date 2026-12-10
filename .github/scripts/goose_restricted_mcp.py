#!/usr/bin/env python3
"""Fixed-path MCP tools for the Root Media Cloud 10s Goose task.

No shell, subprocess, network, Git, environment inspection, or arbitrary path access.
"""
from __future__ import annotations

import json
import os
import re
import stat
import sys
from pathlib import Path
from typing import Any

WORKSPACE_ROOT = Path("/workspace")
MAX_LINE_BYTES = 1_000_000
MAX_TASK_BYTES = 16_000
MAX_REFERENCE_BYTES = 36_000
MAX_SCENE_BYTES = 18_000
TASK_PATH = Path(".github/goose/tasks/TASK.md")
SCENE_PATH = Path("motion-graphics/hyperframes-pilot/vertical-slice/index.html")
REFERENCE_PATHS = {
    "REGISTER_RECENT": Path("REGISTER.md"),
    "MASTER_PLAN": Path("register/SANSKAROOT_PRODUCTION_HOUSE_GOOSE_MASTER_PLAN.md"),
    "SCENE_PLAN_SCHEMA": Path("schemas/scene_plan.schema.json"),
    "ASSET_MANIFEST_SCHEMA": Path("schemas/asset_manifest.schema.json"),
    "RENDER_TASK_SCHEMA": Path("schemas/render_task.schema.json"),
    "QC_REPORT_SCHEMA": Path("schemas/qc_report.schema.json"),
    "HYPERFRAMES_BENCHMARK_README": Path("motion-graphics/hyperframes-benchmark-v2/README.md"),
    "HYPERFRAMES_BENCHMARK_SOURCE": Path("motion-graphics/hyperframes-benchmark-v2/index.html"),
    "HYPERFRAMES_BENCHMARK_WORKFLOW": Path(".github/workflows/hyperframes-motion-graphics-benchmark-v2.yml"),
}
SECRET_PATTERNS = (
    re.compile(r"(?i)\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"(?i)\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    re.compile(r"(?i)\bgsk_[A-Za-z0-9]{16,}\b"),
    re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/-]{16,}"),
    re.compile(r"(?i)GROQ_API_KEY\s*[:=]"),
)
FORBIDDEN_SOURCE_PATTERNS = (
    re.compile(r"(?i)https?://"),
    re.compile(r"(?i)@import\s"),
    re.compile(r"(?i)\bfetch\s*\("),
    re.compile(r"(?i)\bXMLHttpRequest\b"),
    re.compile(r"(?i)\bWebSocket\b"),
    re.compile(r"(?i)\beval\s*\("),
    re.compile(r"(?i)\bimport\s*\("),
    re.compile(r"(?i)<\s*(iframe|object|embed)\b"),
    re.compile(r"(?i)\bon[a-z]+\s*="),
    re.compile(r"(?i)javascript\s*:"),
)


def _safe_file(relative: Path, *, must_exist: bool) -> Path:
    root = WORKSPACE_ROOT
    if root.is_symlink() or not root.is_dir():
        raise ValueError("workspace root unavailable")
    if relative.is_absolute() or any(part in ("", ".", "..") for part in relative.parts):
        raise ValueError("invalid fixed path")
    candidate = root / relative
    current = root
    for part in relative.parts:
        current = current / part
        try:
            mode = current.lstat().st_mode
        except FileNotFoundError:
            if must_exist:
                raise ValueError("fixed file missing")
            continue
        if stat.S_ISLNK(mode):
            raise ValueError("symlink not allowed")
    resolved = candidate.resolve(strict=must_exist)
    if not resolved.is_relative_to(root.resolve()):
        raise ValueError("path escapes workspace")
    if must_exist and not resolved.is_file():
        raise ValueError("not a regular file")
    return candidate


def read_task() -> str:
    path = _safe_file(TASK_PATH, must_exist=True)
    data = path.read_bytes()
    if len(data) > MAX_TASK_BYTES:
        raise ValueError("task exceeds size limit")
    return data.decode("utf-8")


def read_reference(name: str) -> str:
    if not isinstance(name, str) or name not in REFERENCE_PATHS:
        raise ValueError("reference name is not allowlisted")
    path = _safe_file(REFERENCE_PATHS[name], must_exist=True)
    data = path.read_bytes()
    if name == "REGISTER_RECENT":
        text = data.decode("utf-8").splitlines()
        content = "\n".join(text[-100:]) + "\n"
    else:
        content = data.decode("utf-8")
    if len(content.encode("utf-8")) > MAX_REFERENCE_BYTES:
        raise ValueError("reference exceeds size limit")
    return content


def _validate_scene(content: str) -> None:
    if not isinstance(content, str) or not content.strip():
        raise ValueError("scene source must be non-empty text")
    raw = content.encode("utf-8")
    if len(raw) > MAX_SCENE_BYTES:
        raise ValueError("scene source exceeds size limit")
    if any(pattern.search(content) for pattern in SECRET_PATTERNS):
        raise ValueError("credential-like content rejected")
    if any(pattern.search(content) for pattern in FORBIDDEN_SOURCE_PATTERNS):
        raise ValueError("remote or executable capability is forbidden")
    required = (
        '<!doctype html',
        'id="root"',
        'data-composition-id="root"',
        'data-start="0"',
        'data-width="1280"',
        'data-height="720"',
        'data-duration="10"',
        './node_modules/gsap/dist/gsap.min.js',
        'gsap.timeline',
        'window.__timelines.root',
    )
    lowered = content.lower()
    missing = [item for item in required if item.lower() not in lowered]
    if missing:
        raise ValueError("required HyperFrames/GSAP markers missing")
    if "</html>" not in lowered or "</script>" not in lowered:
        raise ValueError("HTML document or script is incomplete")


def write_scene_source(content: str) -> str:
    _validate_scene(content)
    target = _safe_file(SCENE_PATH, must_exist=False)
    target.parent.mkdir(parents=True, exist_ok=True)
    target = _safe_file(SCENE_PATH, must_exist=False)
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(target, flags, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(content.rstrip() + "\n")
        stream.flush()
        os.fsync(stream.fileno())
    return "SCENE_SOURCE_WRITTEN"


def validate_scene_source() -> str:
    path = _safe_file(SCENE_PATH, must_exist=True)
    _validate_scene(path.read_text(encoding="utf-8"))
    return "GOOSE_SCENE_SOURCE_VALID"


TOOLS = [
    {
        "name": "read_task",
        "description": "Read the single fixed .github/goose/tasks/TASK.md file. No path argument is accepted.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "read_reference",
        "description": "Read one named, fixed repository reference from the allowlist. No arbitrary path is accepted.",
        "inputSchema": {
            "type": "object",
            "properties": {"name": {"type": "string", "enum": sorted(REFERENCE_PATHS)}},
            "required": ["name"],
            "additionalProperties": False,
        },
    },
    {
        "name": "write_scene_source",
        "description": "Create the one fixed HyperFrames index.html exactly once. Supply complete HTML in content; no path argument and no overwrite.",
        "inputSchema": {
            "type": "object",
            "properties": {"content": {"type": "string", "maxLength": MAX_SCENE_BYTES}},
            "required": ["content"],
            "additionalProperties": False,
        },
    },
    {
        "name": "validate_scene_source",
        "description": "Validate the fixed scene file's size, credential patterns, local-only dependencies and HyperFrames/GSAP markers. Runs no commands.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
]


def _tool_call(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(args, dict):
        raise ValueError("arguments must be an object")
    if name == "read_task" and not args:
        result = read_task()
    elif name == "read_reference" and set(args) == {"name"}:
        result = read_reference(args["name"])
    elif name == "write_scene_source" and set(args) == {"content"}:
        result = write_scene_source(args["content"])
    elif name == "validate_scene_source" and not args:
        result = validate_scene_source()
    else:
        raise ValueError("unknown tool or invalid arguments")
    return {"content": [{"type": "text", "text": result}]}


def handle_message(message: dict[str, Any]) -> dict[str, Any] | None:
    if not isinstance(message, dict) or message.get("jsonrpc") != "2.0":
        return None
    method = message.get("method")
    request_id = message.get("id")
    if method == "notifications/initialized":
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": request_id, "result": {}}
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "root-media-cloud-goose-render-worker", "version": "1.0.0"},
            },
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": request_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = message.get("params") or {}
        try:
            result = _tool_call(params.get("name"), params.get("arguments") or {})
            return {"jsonrpc": "2.0", "id": request_id, "result": result}
        except FileExistsError:
            error = "scene source already exists; overwrite refused"
        except (ValueError, json.JSONDecodeError) as exc:
            error = str(exc)
        except Exception:
            error = "restricted tool operation failed"
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {"isError": True, "content": [{"type": "text", "text": error}]},
        }
    if request_id is not None:
        return {"jsonrpc": "2.0", "id": request_id, "error": {"code": -32601, "message": "Method not found"}}
    return None


def main() -> int:
    for raw in sys.stdin.buffer:
        if len(raw) > MAX_LINE_BYTES:
            continue
        try:
            message = json.loads(raw.decode("utf-8"))
            response = handle_message(message)
            if response is not None:
                sys.stdout.write(json.dumps(response, ensure_ascii=False, separators=(",", ":")) + "\n")
                sys.stdout.flush()
        except Exception:
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
