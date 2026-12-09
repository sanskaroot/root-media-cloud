#!/usr/bin/env python3
"""Independent trusted-job validator for the untrusted Production Brief schema artifact."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

ARTIFACT = Path("candidate/production_brief.schema.json")
MAX_BYTES = 12_000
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


def validate(data: bytes | str) -> dict[str, Any]:
    if isinstance(data, str):
        text = data
        raw = data.encode("utf-8")
    elif isinstance(data, bytes):
        raw = data
        text = data.decode("utf-8")
    else:
        raise ValueError("artifact must be UTF-8 bytes or text")
    if not raw or len(raw) > MAX_BYTES:
        raise ValueError("artifact size outside allowed range")
    if any(pattern.search(text) for pattern in SECRET_PATTERNS):
        raise ValueError("credential-like content rejected")
    schema = json.loads(text)
    if not isinstance(schema, dict):
        raise ValueError("schema root must be object")
    if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        raise ValueError("wrong JSON Schema draft")
    if schema.get("type") != "object" or schema.get("additionalProperties") is not False:
        raise ValueError("root must be strict object")
    props = schema.get("properties")
    req = schema.get("required")
    if not isinstance(props, dict) or not REQUIRED.issubset(props):
        raise ValueError("missing required schema properties")
    if not isinstance(req, list) or not REQUIRED.issubset(set(req)):
        raise ValueError("missing required fields")
    if props["schema_version"].get("const") != "1.0.0":
        raise ValueError("schema_version must be 1.0.0")
    if props["channel"].get("enum") != ["sanskar-root-kids", "suraj-singh-gyaan"]:
        raise ValueError("channel enum mismatch")
    if props["language"].get("enum") != ["hi-IN", "en-IN"]:
        raise ValueError("language enum mismatch")
    if props["audience"].get("type") != "object" or props["audience"].get("additionalProperties") is not False:
        raise ValueError("audience must be strict object")
    if props["rights_declaration"].get("type") != "object" or props["rights_declaration"].get("additionalProperties") is not False:
        raise ValueError("rights_declaration must be strict object")
    def no_remote_refs(value: Any) -> None:
        if isinstance(value, dict):
            if "$ref" in value and (not isinstance(value["$ref"], str) or not value["$ref"].startswith("#/")):
                raise ValueError("remote $ref forbidden")
            for child in value.values():
                no_remote_refs(child)
        elif isinstance(value, list):
            for child in value:
                no_remote_refs(child)
    no_remote_refs(schema)
    return schema


def main() -> int:
    data = ARTIFACT.read_bytes()
    validate(data)
    digest = hashlib.sha256(data).hexdigest()
    print("PRODUCTION_BRIEF_SCHEMA_VALID")
    print("SCHEMA_SHA256: " + digest)
    print("SCHEMA_BYTES: " + str(len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
