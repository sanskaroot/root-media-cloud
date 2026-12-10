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

VALID_HTML = """<!doctype html><html lang="hi"><head><meta charset="utf-8"></head>
<body><div id="root" data-composition-id="root" data-start="0" data-width="1280" data-height="720" data-duration="10"></div>
<script src="./node_modules/gsap/dist/gsap.min.js"></script><script>
const tl=gsap.timeline({paused:true});window.__timelines=window.__timelines||{};window.__timelines.root=tl;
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
            if relative.name.endswith(".json"):
                path.write_text(json.dumps({"$schema":"https://json-schema.org/draft/2020-12/schema","type":"object","additionalProperties":False,"required":["x"],"properties":{"x":{"type":"string","description":"sample"}}}), encoding="utf-8")
            else:
                path.write_text("# Reference\n", encoding="utf-8")
        self.patch = patch.object(mcp, "WORKSPACE_ROOT", self.root)
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        self.tmp.cleanup()

    def test_read_task(self):
        self.assertEqual(mcp.read_task(), "# TASK\n")

    def test_reference_allowlist_and_compact_summaries(self):
        self.assertIn("# Reference", mcp.read_reference("MASTER_PLAN"))
        self.assertIn('"required":["x"]', mcp.read_reference("SCENE_PLAN_SCHEMA"))
        with self.assertRaises(ValueError):
            mcp.read_reference("../../etc/passwd")

    def test_write_validate_and_no_overwrite(self):
        self.assertEqual(mcp.write_scene_source(VALID_HTML), "SCENE_SOURCE_WRITTEN")
        self.assertEqual(mcp.validate_scene_source(), "GOOSE_SCENE_SOURCE_VALID")
        with self.assertRaises(FileExistsError):
            mcp.write_scene_source(VALID_HTML)

    def test_rejects_invalid_or_remote_source(self):
        for bad in (
            "<html>no contract</html>",
            VALID_HTML.replace("</head>", '<script src="https://evil.invalid/x.js"></script></head>'),
            VALID_HTML.replace("</script>", "fetch('https://evil.invalid');</script>"),
            VALID_HTML.replace("</body>", "<iframe src='x'></iframe></body>"),
            VALID_HTML + "\nGROQ_API_KEY=not-real",
            " " * (mcp.MAX_SCENE_BYTES + 1),
        ):
            with self.assertRaises(ValueError):
                mcp._validate_scene(bad)

    def test_rejects_symlinked_task(self):
        source = self.root / "outside.md"
        source.write_text("outside", encoding="utf-8")
        target = self.root / mcp.TASK_PATH
        target.unlink()
        target.symlink_to(source)
        with self.assertRaises(ValueError):
            mcp.read_task()

    def test_exact_tool_inventory_and_no_arbitrary_path(self):
        response = mcp.handle_message({"jsonrpc":"2.0","id":1,"method":"tools/list"})
        self.assertEqual({x["name"] for x in response["result"]["tools"]},
                         {"read_task","read_reference","write_scene_source","validate_scene_source"})
        reader = mcp.handle_message({"jsonrpc":"2.0","id":2,"method":"tools/call",
            "params":{"name":"read_task","arguments":{"task_id":"root-media-cloud-10s-v1"}}})
        self.assertFalse(reader["result"].get("isError", False))
        validator = mcp.handle_message({"jsonrpc":"2.0","id":3,"method":"tools/call",
            "params":{"name":"validate_scene_source","arguments":{"task_id":"root-media-cloud-10s-v1"}}})
        self.assertTrue(validator["result"]["isError"])
        bad = mcp.handle_message({"jsonrpc":"2.0","id":4,"method":"tools/call",
            "params":{"name":"write_scene_source","arguments":{"path":"../../tmp/x","content":VALID_HTML}}})
        self.assertTrue(bad["result"]["isError"])

    def test_recipe_uses_goose_model_facing_tool_names(self):
        recipe_path = SCRIPT.parents[2] / ".github" / "goose" / "worker-pilot.yaml"
        task_path = SCRIPT.parents[2] / ".github" / "goose" / "tasks" / "TASK.md"
        recipe = recipe_path.read_text(encoding="utf-8")
        task = task_path.read_text(encoding="utf-8")
        for name in (
            "restricted_worker__read_task",
            "restricted_worker__read_reference",
            "restricted_worker__write_scene_source",
            "restricted_worker__validate_scene_source",
        ):
            self.assertIn(name, recipe)
            self.assertIn(name, task)

    def test_no_process_network_or_environment_access(self):
        import ast
        source = SCRIPT.read_text(encoding="utf-8")
        tree = ast.parse(source)
        imports = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports.add(node.module.split(".")[0])
            elif isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
                self.assertFalse(node.value.id == "os" and node.attr == "environ")
        self.assertFalse(imports & {"subprocess","socket","urllib","http","requests"})


if __name__ == "__main__":
    unittest.main()
