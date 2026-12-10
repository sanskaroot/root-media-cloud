#!/usr/bin/env python3
"""Validate owner-authorized video Issues and prepare a bounded Goose task."""
from __future__ import annotations

import json
import os
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any

TASK_PATH = Path(".github/goose/tasks/JUNGLE_INTRO_TASK.md")
PLACEHOLDER = "{{VIDEO_TOPIC}}"
ALLOWED_PUNCTUATION = set(" ,.'-")


def validate_topic(topic: str) -> str:
    if not isinstance(topic, str):
        raise ValueError("topic must be text")
    value = topic.strip()
    if not 3 <= len(value) <= 100:
        raise ValueError("topic must be 3–100 characters")
    for char in value:
        category = unicodedata.category(char)
        if not (category.startswith("L") or category.startswith("N") or char in ALLOWED_PUNCTUATION):
            raise ValueError("topic contains unsupported characters")
    if not any(unicodedata.category(c).startswith("L") for c in value):
        raise ValueError("topic must contain letters")
    return value


def validate_issue_event(event: dict[str, Any], repository_owner: str) -> str:
    if not isinstance(event, dict) or not repository_owner:
        raise ValueError("invalid event context")
    if event.get("action") != "labeled":
        raise ValueError("only the labeled event is accepted")
    if ((event.get("label") or {}).get("name")) != "make-video":
        raise ValueError("only the make-video label event is accepted")
    sender = (event.get("sender") or {}).get("login")
    issue = event.get("issue") or {}
    author = (issue.get("user") or {}).get("login")
    if sender != repository_owner or author != repository_owner:
        raise ValueError("only an owner-authored Issue labeled by the owner is accepted")
    if "pull_request" in issue:
        raise ValueError("pull requests are not video requests")
    if issue.get("state") != "open":
        raise ValueError("only open Issues can request a video")
    labels = {item.get("name") for item in issue.get("labels", []) if isinstance(item, dict)}
    if "make-video" not in labels:
        raise ValueError("required make-video label is missing")
    if "video-attempted" in labels:
        raise ValueError("this Issue already has a video attempt claim")
    body = issue.get("body")
    if not isinstance(body, str):
        raise ValueError("Issue body is missing")
    topic_lines = [line for line in body.splitlines() if re.match(r"^\s*Topic\s*:", line, flags=re.IGNORECASE)]
    if len(topic_lines) != 1:
        raise ValueError("Issue body must contain exactly one Topic: line")
    match = re.fullmatch(r"\s*Topic\s*:\s*(.*?)\s*", topic_lines[0], flags=re.IGNORECASE)
    if not match:
        raise ValueError("Topic line is malformed")
    return validate_topic(match.group(1))


def prepare_task_file(path: Path, topic: str) -> None:
    value = validate_topic(topic)
    source = path.read_text(encoding="utf-8")
    if source.count(PLACEHOLDER) != 1:
        raise ValueError("task template must contain exactly one topic placeholder")
    rendered = source.replace(PLACEHOLDER, value)
    path.write_text(rendered, encoding="utf-8", newline="\n")


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("usage: issue_video_request.py validate-event|prepare-task")
    if sys.argv[1] == "validate-event":
        event_path = Path(os.environ["GITHUB_EVENT_PATH"])
        event = json.loads(event_path.read_text(encoding="utf-8"))
        topic = validate_issue_event(event, os.environ["GITHUB_REPOSITORY_OWNER"])
        output = Path(os.environ["GITHUB_OUTPUT"])
        with output.open("a", encoding="utf-8", newline="\n") as stream:
            stream.write(f"topic={topic}\n")
        print("OWNER_ISSUE_AUTHORIZATION: PASS")
        print("TOPIC_VALIDATION: PASS")
        return 0
    if sys.argv[1] == "prepare-task":
        topic = os.environ.get("VIDEO_TOPIC", "")
        prepare_task_file(TASK_PATH, topic)
        print("BOUNDED_GOOSE_TASK_PREPARED: PASS")
        return 0
    raise SystemExit("unknown operation")


if __name__ == "__main__":
    raise SystemExit(main())
