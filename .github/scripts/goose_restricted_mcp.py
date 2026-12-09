#!/usr/bin/env python3
"""Restricted stdio MCP server for the Root Media Cloud Goose pilot.

No shell, subprocess, network, environment, Git, or credential access is exposed.
The server is intended to run inside a network-disabled Docker container.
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
MAX_CONTEXT_BYTES = 32_000
MAX_NOTE_BYTES = 6_000
PILOT_RELATIVE_PATH = Path("docs/goose-worker-pilot/AGENT_PILOT.md")

CONTEXT_FILE = Path("register/GOOSE_DOCUMENTATION_PILOT_BRIEF.md")
CONTEXT_NAMES = {"PILOT_BRIEF", "MASTER_PLAN", "WORKER_TASK"}

SECRET_PATTERNS = (
    re.compile(r"(?i)\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"(?i)\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    re.compile(r"(?i)\bsk-[A-Za-z0-9_-]{20,}\b"),
    re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._~+/-]{16,}"),
    re.compile(r"(?i)GROQ_API_KEY\s*[:=]"),
)


def _safe_regular_file(path: Path, *, must_exist: bool) -> Path:
    root = WORKSPACE_ROOT
    if root.is_symlink() or not root.is_dir():
        raise ValueError("workspace root is unavailable")
    candidate = root / path
    current = root
    for part in path.parts:
        if part in ("", ".", ".."):
            raise ValueError("invalid path component")
        current = current / part
        try:
            mode = current.lstat().st_mode
        except FileNotFoundError:
            if must_exist:
                raise ValueError("file not found")
            continue
        if stat.S_ISLNK(mode):
            raise ValueError("symlinks are not allowed")
    resolved = candidate.resolve(strict=must_exist)
    if not resolved.is_relative_to(root.resolve()):
        raise ValueError("path escapes workspace")
    if must_exist and not resolved.is_file():
        raise ValueError("not a regular file")
    return candidate


def read_context_file(name: str) -> str:
    if not isinstance(name, str) or name.strip().upper() not in CONTEXT_NAMES:
        raise ValueError("context file is not allowlisted")
    # Legacy labels are aliases only; every accepted name resolves to this one
    # compact brief. Full master-plan and worker-register paths are never read.
    path = _safe_regular_file(CONTEXT_FILE, must_exist=True)
    data = path.read_bytes()
    if len(data) > MAX_CONTEXT_BYTES:
        raise ValueError("context file exceeds size limit")
    return data.decode("utf-8")


def write_pilot_note(content: str) -> str:
    if not isinstance(content, str) or not content.strip():
        raise ValueError("content must be non-empty text")
    encoded = content.encode("utf-8")
    if len(encoded) > MAX_NOTE_BYTES:
        raise ValueError("note exceeds size limit")
    if any(pattern.search(content) for pattern in SECRET_PATTERNS):
        raise ValueError("content resembles a credential; write rejected")
    target = _safe_regular_file(PILOT_RELATIVE_PATH, must_exist=False)
    target.parent.mkdir(parents=True, exist_ok=True)
    # Re-check every path component after directory creation and use O_NOFOLLOW.
    target = _safe_regular_file(PILOT_RELATIVE_PATH, must_exist=False)
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(target, flags, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(content.rstrip() + "\n")
        stream.flush()
        os.fsync(stream.fileno())
    return "PILOT_NOTE_WRITTEN"


def validate_pilot_note() -> str:
    path = _safe_regular_file(PILOT_RELATIVE_PATH, must_exist=True)
    content = path.read_text(encoding="utf-8")
    if len(content.encode("utf-8")) > MAX_NOTE_BYTES:
        raise ValueError("note exceeds size limit")
    required = (
        "# Goose Worker Pilot Note",
        "## Purpose",
        "## Allowed Capabilities",
        "## Safety Boundaries",
        "## Verification",
    )
    missing = [heading for heading in required if heading not in content]
    if missing:
        raise ValueError("required headings are missing")
    if any(pattern.search(content) for pattern in SECRET_PATTERNS):
        raise ValueError("credential-like content detected")
    if "<script" in content.lower():
        raise ValueError("HTML script content is not allowed")
    return "GOOSE_PILOT_VALIDATION_PASS"


TOOLS = [
    {
        "name": "read_context_file",
        "description": "Read the one fixed compact pilot brief. PILOT_BRIEF, MASTER_PLAN and WORKER_TASK are aliases for this same file; no other paths are accepted.",
        "inputSchema": {
            "type": "object",
            "properties": {"name": {"type": "string", "enum": ["MASTER_PLAN", "WORKER_TASK"]}},
            "required": ["name"],
            "additionalProperties": False,
        },
    },
    {
        "name": "write_pilot_note",
        "description": "Create only the fixed documentation pilot file; existing files are never overwritten. Content is limited to 6000 UTF-8 bytes and credential-like strings are rejected.",
        "inputSchema": {
            "type": "object",
            "properties": {"content": {"type": "string", "maxLength": 6000}},
            "required": ["content"],
            "additionalProperties": False,
        },
    },
    {
        "name": "validate_pilot_note",
        "description": "Validate the fixed pilot Markdown file for required headings, size and basic secret/script patterns. Executes no commands.",
        "inputSchema": {
            "type": "object",
            "properties": {},
            "additionalProperties": False,
        },
    },
]


def _tool_call(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(arguments, dict):
        raise ValueError("tool arguments must be an object")
    if name == "read_context_file":
        if set(arguments) != {"name"}:
            raise ValueError("unexpected arguments")
        result = read_context_file(arguments["name"])
    elif name == "write_pilot_note":
        if set(arguments) != {"content"}:
            raise ValueError("unexpected arguments")
        result = write_pilot_note(arguments["content"])
    elif name == "validate_pilot_note":
        if arguments:
            raise ValueError("unexpected arguments")
        result = validate_pilot_note()
    else:
        raise ValueError("unknown tool")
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
                "serverInfo": {"name": "root-media-cloud-restricted-worker", "version": "1.0.0"},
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
            error_text = "pilot note already exists; overwrite refused"
        except ValueError as exc:
            # These messages are fixed by this module and contain no user paths.
            error_text = str(exc)
        except Exception:
            # Never return exception strings, stack traces, paths or environment details.
            error_text = "restricted tool operation failed"
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {"isError": True, "content": [{"type": "text", "text": error_text}]},
        }
    if request_id is not None:
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {"code": -32601, "message": "Method not found"},
        }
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
            # Protocol errors are intentionally silent; never echo untrusted input.
            continue
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
