#!/usr/bin/env python3
"""Validate a local, synthetic production package before any render consumer uses it.

This module deliberately does not resolve opaque references to URLs or filesystem paths,
fetch assets, invoke renderers, or execute commands.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = {
    "brief": ROOT / "schemas/production_brief.schema.json",
    "script": ROOT / "schemas/script.schema.json",
    "scene_plan": ROOT / "schemas/scene_plan.schema.json",
    "asset_manifest": ROOT / "schemas/asset_manifest.schema.json",
    "render_task": ROOT / "schemas/render_task.schema.json",
    "qc_report": ROOT / "schemas/qc_report.schema.json",
}
OPAQUE_REF = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{2,99}$")


class PackageValidationError(ValueError):
    """Raised when package documents are individually valid but inconsistent."""


def _load_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise PackageValidationError(f"{path.name}: document root must be an object")
    return value


def _schema_validate(name: str, document: dict[str, Any]) -> list[str]:
    schema = json.loads(SCHEMAS[name].read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(document), key=lambda e: list(map(str, e.absolute_path)))
    return [f"{name}{''.join(f'[{p}]' for p in e.absolute_path)}: {e.message}" for e in errors]


def validate_package(package: dict[str, Any]) -> list[str]:
    """Return all validation errors; an empty list means the package is internally consistent."""
    errors: list[str] = []
    required_docs = ("brief", "script", "scene_plan", "asset_manifest", "render_task", "qc_report")
    for key in required_docs:
        if not isinstance(package.get(key), dict):
            errors.append(f"missing document object: {key}")
    if errors:
        return errors

    docs = {key: package[key] for key in required_docs}
    for key, doc in docs.items():
        errors.extend(_schema_validate(key, doc))

    refs = package.get("document_refs")
    if not isinstance(refs, dict):
        errors.append("document_refs must map brief, script, scene_plan, asset_manifest to opaque IDs")
        return errors
    for key in ("brief", "script", "scene_plan", "asset_manifest"):
        ref = refs.get(key)
        if not isinstance(ref, str) or not OPAQUE_REF.fullmatch(ref):
            errors.append(f"document_refs.{key} must be an opaque identifier, not a URL or path")

    if errors:
        return errors

    brief, script, plan, manifest, task, qc = (docs[k] for k in required_docs)

    if brief["approval_state"] != "approved":
        errors.append("brief must be approved")
    if script["review_state"] != "approved":
        errors.append("script must be approved")
    if plan["review_state"] != "approved":
        errors.append("scene_plan must be approved")
    if manifest["review_state"] != "approved":
        errors.append("asset_manifest must be approved")
    if task["approval_state"] != "approved":
        errors.append("render_task must be approved")

    for name, doc in (("script", script), ("scene_plan", plan), ("asset_manifest", manifest), ("render_task", task)):
        if doc["channel"] != brief["channel"]:
            errors.append(f"{name} channel does not match brief channel")
    if script["language"] != brief["language"]:
        errors.append("script language does not match brief language")
    if script["audience"] != brief["audience"]:
        errors.append("script audience does not match brief audience")
    if script["learning_goal"] != brief["learning_goal"]:
        errors.append("script learning_goal does not match brief")
    if script["target_duration_seconds"] != brief["target_duration_seconds"]:
        errors.append("script target duration does not match brief")

    if script["rights_declaration"]["script_is_original_or_licensed"] is not True:
        errors.append("script rights declaration is not cleared")
    if script["rights_declaration"]["audio_visual_assets_rights_cleared"] is not True:
        errors.append("script audio/visual rights declaration is not cleared")
    if brief["rights_declaration"]["script_is_original"] is not True:
        errors.append("brief script rights declaration is not cleared")
    if brief["rights_declaration"]["all_assets_rights_cleared"] is not True:
        errors.append("brief asset rights declaration is not cleared")
    if plan["rights_declaration"]["all_referenced_assets_rights_cleared"] is not True:
        errors.append("scene plan asset rights declaration is not cleared")

    task_ref_fields = {
        "script": "source_script_ref",
        "scene_plan": "scene_plan_ref",
        "asset_manifest": "asset_manifest_ref",
    }
    for field, task_field in task_ref_fields.items():
        if task[task_field] != refs[field]:
            errors.append(f"render_task {task_field} does not match document_refs.{field}")
    if task["asset_manifest_ref"] != manifest["manifest_id"]:
        errors.append("render_task asset_manifest_ref does not match asset manifest ID")
    if plan["source_script_version"] != script["schema_version"]:
        errors.append("scene plan source_script_version does not match script schema_version")

    if brief["audience"]["age_min"] > brief["audience"]["age_max"]:
        errors.append("brief audience age_min must be <= age_max")
    if script["audience"]["age_min"] > script["audience"]["age_max"]:
        errors.append("script audience age_min must be <= age_max")

    script_scenes = script["scenes"]
    plan_scenes = plan["scenes"]
    expected_scene_numbers = list(range(1, len(script_scenes) + 1))
    actual_script_numbers = [s["scene_number"] for s in script_scenes]
    actual_plan_numbers = [s["scene_number"] for s in plan_scenes]
    if actual_script_numbers != expected_scene_numbers:
        errors.append("script scene_number values must be contiguous and ordered from 1")
    if actual_plan_numbers != list(range(1, len(plan_scenes) + 1)):
        errors.append("scene plan scene_number values must be contiguous and ordered from 1")
    if len(script_scenes) != len(plan_scenes):
        errors.append("script and scene plan scene counts differ")
    if len(script_scenes) == len(plan_scenes):
        for index, (source, planned) in enumerate(zip(script_scenes, plan_scenes), start=1):
            if source["scene_number"] != planned["scene_number"]:
                errors.append(f"scene {index} number does not align between script and plan")
            if source["duration_seconds"] != sum(shot["duration_seconds"] for shot in planned["shots"]):
                errors.append(f"scene {index} shot durations do not reconcile to script scene duration")
    script_total = sum(s["duration_seconds"] for s in script_scenes)
    plan_total = sum(shot["duration_seconds"] for scene in plan_scenes for shot in scene["shots"])
    if script_total != brief["target_duration_seconds"]:
        errors.append("script scene durations do not reconcile to brief target duration")
    if plan_total != task["limits"]["max_duration_seconds"] and plan_total > task["limits"]["max_duration_seconds"]:
        errors.append("scene plan duration exceeds render task max_duration_seconds")
    if plan_total > brief["target_duration_seconds"]:
        errors.append("scene plan duration exceeds brief target duration")

    assets = manifest["assets"]
    asset_ids = [asset["asset_id"] for asset in assets]
    if len(asset_ids) != len(set(asset_ids)):
        errors.append("asset manifest contains duplicate asset_id values")
    approved_assets = {
        asset["asset_id"]: asset
        for asset in assets
        if asset["approval_state"] == "approved"
        and asset["rights_status"] == "verified"
    }
    for scene in plan_scenes:
        for shot in scene["shots"]:
            for asset_ref in shot["visual_asset_refs"]:
                if asset_ref not in approved_assets:
                    errors.append(f"shot {shot['shot_id']} references missing or unapproved asset: {asset_ref}")
    shot_ids = [shot["shot_id"] for scene in plan_scenes for shot in scene["shots"]]
    if len(shot_ids) != len(set(shot_ids)):
        errors.append("scene plan contains duplicate shot_id values")

    profile = task["render_profile"]
    if profile != plan["render_profile"]:
        errors.append("render task profile does not exactly match scene plan render_profile")
    if profile["worker_count"] != 1:
        errors.append("render task must use exactly one worker")

    if qc["task_id"] != task["task_id"]:
        errors.append("QC task_id does not match render task")
    check_results = [check["result"] for check in qc["checks"]]
    has_fail = "fail" in check_results
    has_critical = any(issue["severity"] in ("error", "critical") for issue in qc["issues"])
    if qc["status"] == "passed" and (has_fail or has_critical or qc["artifact_sha256"] is None):
        errors.append("QC status passed contradicts failed checks, error/critical issues, or missing artifact hash")
    if qc["status"] == "failed" and not (has_fail or has_critical):
        errors.append("QC status failed requires a failed check or error/critical issue")
    if qc["status"] == "passed" and any(result in ("warning", "skipped") for result in check_results):
        errors.append("QC status passed cannot include warning or skipped checks")
    if qc["status"] == "not_run" and qc["artifact_sha256"] is not None:
        errors.append("QC status not_run cannot claim an artifact hash")
    if qc["review_state"] == "approved" and qc["status"] != "passed":
        errors.append("QC cannot be approved unless status is passed")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path, help="path to a local package JSON document")
    args = parser.parse_args(argv)
    try:
        package = _load_json(args.package)
        errors = validate_package(package)
    except (OSError, json.JSONDecodeError, PackageValidationError) as exc:
        print(f"PACKAGE_VALIDATION: FAIL: {exc}", file=sys.stderr)
        return 2
    if errors:
        print("PACKAGE_VALIDATION: FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PACKAGE_VALIDATION: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
