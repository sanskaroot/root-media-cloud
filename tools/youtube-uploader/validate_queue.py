#!/usr/bin/env python3
"""Validate scheduled YouTube queue and emit a GitHub Actions matrix."""
import json, os, re, sys
from datetime import datetime, timezone
from pathlib import Path

p = Path("config/youtube-queue.json")
data = json.loads(p.read_text(encoding="utf-8"))
if data.get("schema_version") != 1 or data.get("timezone") != "Asia/Kolkata":
    raise SystemExit("Unsupported queue schema or timezone")
items = data.get("items")
if not isinstance(items, list):
    raise SystemExit("items must be a list")
seen = set()
out = []
for i, item in enumerate(items):
    required = ("release_tag", "asset_name", "request_id", "title", "description", "publish_at")
    if not isinstance(item, dict) or any(not isinstance(item.get(k), str) or not item[k].strip() for k in required):
        raise SystemExit(f"Queue item {i}: missing required string field")
    rid = item["request_id"]
    if not re.fullmatch(r"[A-Za-z0-9-]{8,64}", rid) or rid in seen:
        raise SystemExit(f"Queue item {i}: invalid or duplicate request_id")
    seen.add(rid)
    if not re.fullmatch(r"[^/\\]+\.mp4", item["asset_name"], re.I):
        raise SystemExit(f"Queue item {i}: asset_name must be an exact MP4 filename")
    if len(item["title"]) > 100:
        raise SystemExit(f"Queue item {i}: title exceeds 100 characters")
    try:
        dt = datetime.fromisoformat(item["publish_at"].replace("Z", "+00:00"))
    except ValueError:
        raise SystemExit(f"Queue item {i}: publish_at must be RFC3339/ISO-8601")
    if dt.tzinfo is None:
        raise SystemExit(f"Queue item {i}: publish_at must include a timezone")
    if dt <= datetime.now(timezone.utc):
        print(f"QUEUE_EXPIRED_SKIPPED: {rid} publish_at has passed; update or remove this queue entry")
        continue
    if item.get("approve_public_publish") is not True:
        raise SystemExit(f"Queue item {i}: explicit approve_public_publish=true required")
    tags = item.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(x, str) for x in tags):
        raise SystemExit(f"Queue item {i}: tags must be an array of strings")
    item.setdefault("tags", [])
    item.setdefault("category_id", "27")
    item.setdefault("made_for_kids", False)
    out.append(item)
with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
    f.write("matrix=" + json.dumps({"include": out}, separators=(",", ":")) + "\n")
    f.write(f"has_items={'true' if out else 'false'}\n")
print(f"QUEUE_VALID: {len(out)} item(s)")
