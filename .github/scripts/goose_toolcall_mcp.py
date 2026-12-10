#!/usr/bin/env python3
"""Two-tool, fixed-path Goose acceptance worker. No shell, network, env or arbitrary paths."""
from __future__ import annotations
import json, os, stat, sys, unittest, io
from pathlib import Path

ROOT = Path("/workspace")
TARGET = Path(".goose-toolcall-proof.txt")
EXPECTED = "GOOSE_TOOLCALL_FILE_CREATED_V1"
MAX_LINE = 65536

def _target(must_exist=False):
    if ROOT.is_symlink() or not ROOT.is_dir():
        raise ValueError("workspace unavailable")
    p = ROOT / TARGET
    if p.parent.resolve() != ROOT.resolve():
        raise ValueError("fixed path invalid")
    try:
        mode = p.lstat().st_mode
        if stat.S_ISLNK(mode) or not stat.S_ISREG(mode):
            raise ValueError("target must be a regular file")
    except FileNotFoundError:
        if must_exist:
            raise ValueError("marker file missing")
    return p

def create_marker_file(content):
    if content != EXPECTED:
        raise ValueError("only the fixed synthetic marker is accepted")
    p = _target()
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    fd = os.open(p, flags, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXPECTED + "\n")
        f.flush()
        os.fsync(f.fileno())
    return "FIXED_MARKER_FILE_CREATED"

class MarkerAcceptanceTests(unittest.TestCase):
    def test_file_exists(self):
        self.assertTrue(_target(must_exist=True).is_file())
    def test_exact_content(self):
        self.assertEqual(_target(must_exist=True).read_text(encoding="utf-8"), EXPECTED + "\n")
    def test_no_extra_content(self):
        self.assertEqual(_target(must_exist=True).stat().st_size, len((EXPECTED + "\n").encode()))

def run_fixed_tests():
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(MarkerAcceptanceTests)
    output = io.StringIO()
    result = unittest.TextTestRunner(stream=output, verbosity=0).run(suite)
    if not result.wasSuccessful():
        raise ValueError("fixed test suite failed")
    return "FIXED_TESTS_PASS:3/3"

TOOLS = [
 {"name":"create_marker_file","description":"Create exactly one fixed synthetic proof file. Required content must equal GOOSE_TOOLCALL_FILE_CREATED_V1. No path argument.","inputSchema":{"type":"object","properties":{"content":{"type":"string","enum":[EXPECTED]}},"required":["content"],"additionalProperties":False}},
 {"name":"run_fixed_tests","description":"Run the fixed three-test acceptance suite against the marker file. No command or path arguments.","inputSchema":{"type":"object","properties":{},"additionalProperties":False}}
]

def call(name,args):
    if not isinstance(args,dict): raise ValueError("arguments must be an object")
    if name=="create_marker_file" and set(args)=={"content"}:
        return create_marker_file(args["content"])
    if name=="run_fixed_tests" and not args:
        return run_fixed_tests()
    raise ValueError("unknown tool or invalid arguments")

def handle(m):
    if not isinstance(m,dict) or m.get("jsonrpc")!="2.0": return None
    method=m.get("method"); rid=m.get("id")
    if method=="notifications/initialized": return None
    if method=="ping": return {"jsonrpc":"2.0","id":rid,"result":{}}
    if method=="initialize":
        return {"jsonrpc":"2.0","id":rid,"result":{"protocolVersion":"2024-11-05","capabilities":{"tools":{}},"serverInfo":{"name":"root-media-cloud-goose-toolcall-worker","version":"1.0.0"}}}
    if method=="tools/list": return {"jsonrpc":"2.0","id":rid,"result":{"tools":TOOLS}}
    if method=="tools/call":
        p=m.get("params") or {}
        try:
            value=call(p.get("name"),p.get("arguments") or {})
            return {"jsonrpc":"2.0","id":rid,"result":{"content":[{"type":"text","text":value}]}}
        except FileExistsError: error="marker already exists; overwrite refused"
        except Exception as exc: error=str(exc) if isinstance(exc,ValueError) else "restricted operation failed"
        return {"jsonrpc":"2.0","id":rid,"result":{"isError":True,"content":[{"type":"text","text":error}]}}
    if rid is not None: return {"jsonrpc":"2.0","id":rid,"error":{"code":-32601,"message":"Method not found"}}
    return None

def main():
    for raw in sys.stdin.buffer:
        if len(raw)>MAX_LINE: continue
        try:
            response=handle(json.loads(raw.decode("utf-8")))
            if response is not None:
                sys.stdout.write(json.dumps(response,separators=(",",":"))+"\n"); sys.stdout.flush()
        except Exception: continue
    return 0

if __name__=="__main__": raise SystemExit(main())
