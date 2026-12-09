#!/usr/bin/env python3
"""Single-task MCP writer for the Production Brief JSON Schema task.

No shell, subprocess, network, Git, environment, or arbitrary path capability.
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
MAX_CONTEXT_BYTES = 6_000
MAX_OUTPUT_BYTES = 12_000
TASK_CONTEXT = Path("register/GOOSE_PRODUCTION_BRIEF_SCHEMA_TASK.md")
OUTPUT_PATH = Path("schemas/production_brief.schema.json")
REQUIRED = {
    "schema_version", "channel", "audience", "language",
    "target_duration_seconds", "topic", "learning_goal", "tone",
    "prohibited_content", "rights_declaration", "approval_state",
}
SECRET_PATTERNS = (
    re.compile(r"(?i)\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"(?i)\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    re.compile(r"(?i)\bgsk_[A-Za-z0-9]{16,}\b"),
    re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/-]{16,}"),
    re.compile(r"(?i)GROQ_API_KEY\s*[:=]"),
)


def _safe_path(path: Path, must_exist: bool) -> Path:
    root = WORKSPACE_ROOT
    if root.is_symlink() or not root.is_dir():
        raise ValueError("workspace root unavailable")
    candidate = root / path
    current = root
    for part in path.parts:
        if part in ("", ".", ".."):
            raise ValueError("invalid fixed path")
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


def read_task_context() -> str:
    path = _safe_path(TASK_CONTEXT, True)
    data = path.read_bytes()
    if len(data) > MAX_CONTEXT_BYTES:
        raise ValueError("task context exceeds size limit")
    return data.decode("utf-8")


def _validate_schema_text(content: str) -> dict[str, Any]:
    if not isinstance(content, str) or not content.strip():
        raise ValueError("schema must be non-empty JSON text")
    raw = content.encode("utf-8")
    if len(raw) > MAX_OUTPUT_BYTES:
        raise ValueError("schema exceeds size limit")
    if any(pattern.search(content) for pattern in SECRET_PATTERNS):
        raise ValueError("credential-like content rejected")
    schema = json.loads(content)
    if not isinstance(schema, dict):
        raise ValueError("schema root must be an object")
    if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        raise ValueError("JSON Schema Draft 2020-12 is required")
    if schema.get("type") != "object" or schema.get("additionalProperties") is not False:
        raise ValueError("root object must reject additional properties")
    required = schema.get("required")
    properties = schema.get("properties")
    if not isinstance(required, list) or not REQUIRED.issubset(set(required)):
        raise ValueError("required fields are incomplete")
    if not isinstance(properties, dict) or not REQUIRED.issubset(set(properties)):
        raise ValueError("schema properties are incomplete")
    audience = properties.get("audience")
    rights = properties.get("rights_declaration")
    if not isinstance(audience, dict) or audience.get("type") != "object" or audience.get("additionalProperties") is not False:
        raise ValueError("audience object must be strict")
    if not isinstance(rights, dict) or rights.get("type") != "object" or rights.get("additionalProperties") is not False:
        raise ValueError("rights_declaration object must be strict")
    def check_refs(value: Any) -> None:
        if isinstance(value, dict):
            if "$ref" in value and (not isinstance(value["$ref"], str) or not value["$ref"].startswith("#/")):
                raise ValueError("remote schema references are forbidden")
            for child in value.values():
                check_refs(child)
        elif isinstance(value, list):
            for child in value:
                check_refs(child)
    check_refs(schema)
    return schema


def write_task_output(content: str) -> str:
    _validate_schema_text(content)
    target = _safe_path(OUTPUT_PATH, False)
    target.parent.mkdir(parents=True, exist_ok=True)
    target = _safe_path(OUTPUT_PATH, False)
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(target, flags, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(content.rstrip() + "\n")
        stream.flush()
        os.fsync(stream.fileno())
    return "TASK_OUTPUT_WRITTEN"


def validate_task_output() -> str:
    path = _safe_path(OUTPUT_PATH, True)
    content = path.read_text(encoding="utf-8")
    _validate_schema_text(content)
    return "PRODUCTION_BRIEF_SCHEMA_VALID"


TOOLS = [
    {
        "name": "read_task_context",
        "description": "Read the one fixed Production Brief schema task. No arbitrary paths.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
    {
        "name": "write_task_output",
        "description": "Create only schemas/production_brief.schema.json once. Pass the complete JSON Schema as a structured object in the schema argument; do not stringify it. No path argument is accepted.",
        "inputSchema": {
            "type": "object",
            "properties": {"schema": {"type": "object", "additionalProperties": True}},
            "required": ["schema"],
            "additionalProperties": False,
        },
    },
    {
        "name": "validate_task_output",
        "description": "Validate the fixed Production Brief schema output. Executes no commands.",
        "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
    },
]


def _tool_call(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(args, dict):
        raise ValueError("arguments must be an object")
    if name == "read_task_context" and not args:
        result = read_task_context()
    elif name == "write_task_output" and set(args) == {"schema"} and isinstance(args["schema"], dict):
        result = write_task_output(json.dumps(args["schema"], ensure_ascii=False, separators=(",", ":")) )
    elif name == "validate_task_output" and not args:
        result = validate_task_output()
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
            "jsonrpc": "2.0", "id": request_id,
            "result": {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}},
                       "serverInfo": {"name": "root-media-cloud-scoped-coding-worker", "version": "1.0.0"}},
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": request_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = message.get("params") or {}
        try:
            result = _tool_call(params.get("name"), params.get("arguments") or {})
            return {"jsonrpc": "2.0", "id": request_id, "result": result}
        except FileExistsError:
            error = "task output already exists; overwrite refused"
        except (ValueError, json.JSONDecodeError) as exc:
            error = str(exc)
        except Exception:
            error = "restricted task operation failed"
        return {"jsonrpc": "2.0", "id": request_id,
                "result": {"isError": True, "content": [{"type": "text", "text": error}]}}
    if request_id is not None:
        return {"jsonrpc": "2.0", "id": request_id,
                "error": {"code": -32601, "message": "Method not found"}}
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
