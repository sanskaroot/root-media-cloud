import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".github" / "scripts" / "goose_scoped_coding_mcp.py"
SPEC = importlib.util.spec_from_file_location("goose_scoped_coding_mcp", SCRIPT)
mcp = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(mcp)

VALID = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "additionalProperties": False,
    "required": sorted(mcp.REQUIRED),
    "properties": {
        key: {"type": "string", "description": "Synthetic test field"}
        for key in mcp.REQUIRED
    },
}
VALID["properties"]["audience"] = {
    "type": "object", "additionalProperties": False,
    "required": ["age_min", "age_max"],
    "properties": {"age_min": {"type": "integer"}, "age_max": {"type": "integer"}},
}
VALID["properties"]["rights_declaration"] = {
    "type": "object", "additionalProperties": False,
    "required": ["script_is_original", "all_assets_rights_cleared", "notes"],
    "properties": {
        "script_is_original": {"type": "boolean"},
        "all_assets_rights_cleared": {"type": "boolean"},
        "notes": {"type": "string"},
    },
}

class ScopedCodingMcpTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "register").mkdir()
        (self.root / "register" / "GOOSE_PRODUCTION_BRIEF_SCHEMA_TASK.md").write_text(
            "# Small scoped task\\n", encoding="utf-8"
        )
        self.patch = patch.object(mcp, "WORKSPACE_ROOT", self.root)
        self.patch.start()

    def tearDown(self):
        self.patch.stop()
        self.tmp.cleanup()

    def test_read_only_fixed_task_context(self):
        self.assertEqual(mcp.read_task_context(), "# Small scoped task\\n")

    def test_write_and_validate_fixed_schema(self):
        text = json.dumps(VALID)
        self.assertEqual(mcp.write_task_output(text), "TASK_OUTPUT_WRITTEN")
        self.assertEqual(mcp.validate_task_output(), "PRODUCTION_BRIEF_SCHEMA_VALID")
        self.assertTrue((self.root / mcp.OUTPUT_PATH).is_file())

    def test_refuses_overwrite(self):
        self.assertEqual(mcp.write_task_output(json.dumps(VALID)), "TASK_OUTPUT_WRITTEN")
        with self.assertRaises(FileExistsError):
            mcp.write_task_output(json.dumps(VALID))

    def test_rejects_missing_required_field(self):
        invalid = dict(VALID)
        invalid["required"] = ["channel"]
        with self.assertRaises(ValueError):
            mcp._validate_schema_text(json.dumps(invalid))

    def test_rejects_remote_refs(self):
        invalid = json.loads(json.dumps(VALID))
        invalid["properties"]["topic"] = {"$ref": "https://example.invalid/schema.json"}
        with self.assertRaises(ValueError):
            mcp._validate_schema_text(json.dumps(invalid))

    def test_rejects_credentials_and_oversize(self):
        with self.assertRaises(ValueError):
            mcp._validate_schema_text(json.dumps(VALID) + "\\nGROQ_API_KEY=not-real")
        with self.assertRaises(ValueError):
            mcp._validate_schema_text(" " * (mcp.MAX_OUTPUT_BYTES + 1))

    def test_rejects_symlinked_task_context(self):
        source = self.root / "register" / "outside.md"
        source.write_text("outside", encoding="utf-8")
        target = self.root / mcp.TASK_CONTEXT
        target.unlink()
        target.symlink_to(source)
        with self.assertRaises(ValueError):
            mcp.read_task_context()

    def test_exact_tool_inventory_and_no_extra_path_args(self):
        tools = mcp.handle_message({"jsonrpc": "2.0", "id": 1, "method": "tools/list"})
        names = {x["name"] for x in tools["result"]["tools"]}
        self.assertEqual(names, {"read_task_context", "write_task_output", "validate_task_output"})
        writer = next(x for x in tools["result"]["tools"] if x["name"] == "write_task_output")
        self.assertEqual(writer["inputSchema"]["required"], ["schema"])
        self.assertEqual(writer["inputSchema"]["properties"]["schema"]["type"], "object")
        good = mcp.handle_message({
            "jsonrpc": "2.0", "id": 3, "method": "tools/call",
            "params": {"name": "write_task_output", "arguments": {"schema": VALID}},
        })
        self.assertFalse(good["result"].get("isError", False))
        bad = mcp.handle_message({
            "jsonrpc": "2.0", "id": 2, "method": "tools/call",
            "params": {"name": "write_task_output", "arguments": {"path": "../../tmp/x", "content": "{}"}},
        })
        self.assertTrue(bad["result"]["isError"])

    def test_server_has_no_network_or_process_imports(self):
        import ast
        source = SCRIPT.read_text(encoding="utf-8")
        tree = ast.parse(source)
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        self.assertFalse(imported & {"subprocess", "socket", "urllib", "http", "requests"})
        self.assertNotIn("os.environ", source)

if __name__ == "__main__":
    unittest.main()
