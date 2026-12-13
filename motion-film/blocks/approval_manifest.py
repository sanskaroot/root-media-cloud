#!/usr/bin/env python3
"""Fail-closed state transitions for the Shaurya Bhawan 27-block manifest."""
import argparse
import datetime as dt
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MANIFEST = ROOT / "production/shaura/manifest.json"

def utc_now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()

def load(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != 1 or len(data.get("blocks", [])) != 27:
        raise SystemExit("Manifest schema/27-block invariant failed")
    for index, block in enumerate(data["blocks"], 1):
        if block.get("block") != index:
            raise SystemExit("Manifest block ordering/index invariant failed")
    return data

def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

def record_render(args):
    qc = json.loads(Path(args.qc).read_text(encoding="utf-8"))
    if qc.get("block") != args.block or qc.get("result") != "PASS":
        raise SystemExit("QC does not PASS for the requested block")
    checks = qc.get("checks", {})
    if not checks or not all(value is True for value in checks.values()):
        raise SystemExit("Every automated QC check must be true")
    digest = qc.get("sha256", "")
    if not re.fullmatch(r"[0-9a-f]{64}", digest):
        raise SystemExit("QC SHA-256 is missing or malformed")
    data = load(Path(args.manifest))
    pending = [x["block"] for x in data["blocks"][:args.block-1] if x["status"] not in ("APPROVED", "RENDERED")]
    if pending:
        raise SystemExit(f"Serial gate blocked: approve earlier blocks first: {pending}")
    # A changed block can affect every later cut/transition. Invalidate this
    # block and all downstream approvals before recording the replacement.
    for downstream in data["blocks"][args.block - 1:]:
        downstream.update({"status":"PENDING","run_id":None,"artifact_name":None,"sha256":None,
            "render_duration_seconds":None,"rendered_commit":None,"rendered_at":None,
            "reviewed_by":None,"approved_at":None,"notes":"Reset because this block or an earlier block was re-rendered."})
    row = data["blocks"][args.block - 1]
    row.update({
        "status": "RENDERED",
        "run_id": args.run_id,
        "artifact_name": args.artifact_name,
        "sha256": digest,
        "render_duration_seconds": float(qc["probe"]["format"]["duration"]),
        "rendered_commit": args.commit,
        "rendered_at": utc_now(),
        "reviewed_by": None,
        "approved_at": None,
        "notes": "Automated QC passed; creative approval still required."
    })
    save(Path(args.manifest), data)
    print(json.dumps({"result":"RECORDED_RENDER","block":args.block,"status":"RENDERED","sha256":digest}))

def approve(args):
    if args.confirmation != "APPROVE":
        raise SystemExit('Explicit --confirmation APPROVE is required')
    if not args.reviewer.strip():
        raise SystemExit("Reviewer identity is required")
    data = load(Path(args.manifest))
    row = data["blocks"][args.block - 1]
    if row["status"] != "RENDERED":
        raise SystemExit("Only a RENDERED block can be approved")
    if row["run_id"] != args.run_id or row["sha256"] != args.sha256:
        raise SystemExit("Run ID/SHA do not match the currently registered render")
    if not re.fullmatch(r"[0-9a-f]{64}", args.sha256):
        raise SystemExit("Malformed SHA-256")
    row.update({"status":"APPROVED","reviewed_by":args.reviewer,"approved_at":utc_now(),
                "notes":"Explicit human creative review recorded separately from automated QC."})
    save(Path(args.manifest), data)
    print(json.dumps({"result":"APPROVED","block":args.block,"reviewed_by":args.reviewer}))

def check_next(args):
    data=load(Path(args.manifest))
    pending=[x["block"] for x in data["blocks"][:args.block-1] if x["status"] not in ("APPROVED","RENDERED")]
    if pending:
        raise SystemExit(f"Serial gate blocked: approve earlier blocks first: {pending}")
    print(json.dumps({"result":"PASS","next_block":args.block,"previous_blocks_approved":args.block-1}))

def validate_all(args):
    data = load(Path(args.manifest))
    pending = [x["block"] for x in data["blocks"] if x["status"] != "APPROVED"]
    missing = [x["block"] for x in data["blocks"] if not x.get("run_id") or not x.get("artifact_name") or not x.get("sha256")]
    if pending or missing:
        raise SystemExit(f"Assembly blocked: not approved={pending}; missing artifact metadata={missing}")
    print(json.dumps({"result":"PASS","approved_blocks":27,"source_duration_seconds":data["source_duration_seconds"]}))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--manifest",default=str(DEFAULT_MANIFEST))
    sub=p.add_subparsers(dest="command",required=True)
    r=sub.add_parser("record-render")
    r.add_argument("--block",type=int,required=True,choices=range(1,28))
    r.add_argument("--run-id",type=int,required=True)
    r.add_argument("--artifact-name",required=True)
    r.add_argument("--qc",required=True)
    r.add_argument("--commit",required=True)
    a=sub.add_parser("approve")
    a.add_argument("--block",type=int,required=True,choices=range(1,28))
    a.add_argument("--run-id",type=int,required=True)
    a.add_argument("--sha256",required=True)
    a.add_argument("--reviewer",required=True)
    a.add_argument("--confirmation",required=True)
    n=sub.add_parser("check-next")
    n.add_argument("--block",type=int,required=True,choices=range(1,28))
    v=sub.add_parser("validate-all")
    args=p.parse_args()
    if args.command=="record-render": record_render(args)
    elif args.command=="approve": approve(args)
    elif args.command=="check-next": check_next(args)
    else: validate_all(args)

if __name__=="__main__": main()
