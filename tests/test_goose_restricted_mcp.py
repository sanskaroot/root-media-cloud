import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "goose_restricted_mcp.py"
SPEC = importlib.util.spec_from_file_location("goose_restricted_mcp", SCRIPT)
mcp = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(mcp)

VALID_HTML = """<!doctype html>
<html lang="hi"><head><meta charset="utf-8"><title>Seed</title></head>
<body><div id="root" data-composition-id="root" data-start="0" data-width="1280" data-height="720" data-duration="10"></div>
<script src="./node_modules/gsap/dist/gsap.min.js"></script><script>
const tl = gsap.timeline({paused:true}); window.__timelines = window.__timelines || {}; window.__timelines.root = tl;
</script></body></html>"""


class RestrictedMcpTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / ".github/goose/tasks").mkdir(parents=True)
        (self.root / ".github/goose/tasks/TASK.md").write_text("# TASK\n", encoding="utf-8")
        for relative in mcp.REFERENCE_PATHS.values():
            path = self.root / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# Reference\n", encoding="utf-8")
        self.patch = patch.object(mcp, "WORKSPACE_ROOT", self.root)
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        self.tmp.cleanup()

    def test_read_fixed_task(self):
        self.assertEqual(mcp.read_task(), "# TASK\n")

    def test_read_reference_allowlist_and_recent_register(self):
        self.assertIn("# Reference", mcp.read_reference("MASTER_PLAN"))
        with self.assertRaises(ValueError):
            mcp.read_reference("../../etc/passwd")

    def test_write_and_validate_scene(self):
        self.assertEqual(mcp.write_scene_source(VALID_HTML), "SCENE_SOURCE_WRITTEN")
        self.assertEqual(mcp.validate_scene_source(), "GOOSE_SCENE_SOURCE_VALID")
        self.assertTrue((self.root / mcp.SCENE_PATH).is_file())

    def test_refuses_overwrite(self):
        mcp.write_scene_source(VALID_HTML)
        with self.assertRaises(FileExistsError):
            mcp.write_scene_source(VALID_HTML)

    def test_rejects_missing_hyperframes_markers(self):
        with self.assertRaises(ValueError):
            mcp.write_scene_source("<html><body>no timeline</body></html>")

    def test_rejects_remote_resources_and_dynamic_network(self):
        for bad in (
            VALID_HTML.replace("</head>", '<script src="https://evil.invalid/x.js"></script></head>'),
            VALID_HTML.replace("</script>", "fetch('https://evil.invalid');</script>"),
            VALID_HTML.replace("</body>", "<iframe src='x'></iframe></body>"),
        ):
            with self.assertRaises(ValueError):
                mcp._validate_scene(bad)

    def test_rejects_credential_patterns_and_oversize(self):
        with self.assertRaises(ValueError):
            mcp._validate_scene(VALID_HTML + "\nGROQ_API_KEY=not-real")
        with self.assertRaises(ValueError):
            mcp._validate_scene(" " * (mcp.MAX_SCENE_BYTES + 1))

    def test_rejects_symlinked_task(self):
        source = self.root / "outside.md"
        source.write_text("outside", encoding="utf-8")
        target = self.root / mcp.TASK_PATH
        target.unlink()
        target.symlink_to(source)
        with self.assertRaises(ValueError):
            mcp.read_task()

    def test_tool_inventory_and_strict_arguments(self):
        response = mcp.handle_message({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
        names = {item["name"] for item in response["result"]["tools"]}
        self.assertEqual(names, {"read_task", "read_reference", "write_scene_source", "validate_scene_source"})
        bad = mcp.handle_message({
            "jsonrpc": "2.0", "id": 2, "method": "tools/call",
            "params": {"name": "write_scene_source", "arguments": {"path": "../../tmp/x", "content": VALID_HTML}},
        })
        self.assertTrue(bad["result"]["isError"])

    def test_server_has_no_process_network_or_environment_access(self):
        import ast
        tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        self.assertFalse(imported & {"subprocess", "socket", "urllib", "http", "requests"})
        self.assertNotIn("os.environ", SCRIPT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
