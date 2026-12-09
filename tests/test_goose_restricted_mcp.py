import ast
import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
MCP_PATH = ROOT / ".github" / "scripts" / "goose_restricted_mcp.py"
SPEC = importlib.util.spec_from_file_location("goose_restricted_mcp", MCP_PATH)
mcp = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(mcp)


class RestrictedMcpTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "register").mkdir()
        (self.root / "register" / "GOOSE_DOCUMENTATION_PILOT_BRIEF.md").write_text(
            "# Compact pilot brief\n", encoding="utf-8"
        )
        self.patch_root = patch.object(mcp, "WORKSPACE_ROOT", self.root)
        self.patch_root.start()

    def tearDown(self):
        self.patch_root.stop()
        self.temp.cleanup()

    def test_only_named_context_files_are_readable(self):
        expected = "# Compact pilot brief\n"
        self.assertEqual(mcp.read_context_file("PILOT_BRIEF"), expected)
        self.assertEqual(mcp.read_context_file("MASTER_PLAN"), expected)
        self.assertEqual(mcp.read_context_file("WORKER_TASK"), expected)
        self.assertEqual(mcp.read_context_file("master_plan"), expected)
        with self.assertRaises(ValueError):
            mcp.read_context_file("../../etc/passwd")
        with self.assertRaises(ValueError):
            mcp.read_context_file("REGISTER")

    def test_context_symlink_is_rejected(self):
        source = self.root / "register" / "outside.md"
        source.write_text("# Outside\n", encoding="utf-8")
        link = self.root / "register" / "GOOSE_DOCUMENTATION_PILOT_BRIEF.md"
        link.unlink()
        link.symlink_to(source)
        with self.assertRaises(ValueError):
            mcp.read_context_file("PILOT_BRIEF")

    def test_write_is_limited_to_fixed_pilot_file(self):
        note = (
            "# Goose Worker Pilot Note\n\n"
            "## Purpose\nA harmless documentation-only pilot.\n\n"
            "## Allowed Capabilities\nRead two context files and write this note.\n\n"
            "## Safety Boundaries\nNo shell, network, Git or credentials.\n\n"
            "## Verification\nValidation is deterministic and local.\n"
        )
        self.assertEqual(mcp.write_pilot_note(note), "PILOT_NOTE_WRITTEN")
        target = self.root / mcp.PILOT_RELATIVE_PATH
        self.assertTrue(target.is_file())
        self.assertEqual(target.read_text(encoding="utf-8"), note)

    def test_write_refuses_to_overwrite_existing_pilot(self):
        target = self.root / mcp.PILOT_RELATIVE_PATH
        target.parent.mkdir(parents=True)
        target.write_text("existing content", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            mcp.write_pilot_note("# Goose Worker Pilot Note")
        self.assertEqual(target.read_text(encoding="utf-8"), "existing content")

    def test_write_rejects_oversize_and_credential_like_content(self):
        with self.assertRaises(ValueError):
            mcp.write_pilot_note("x" * (mcp.MAX_NOTE_BYTES + 1))
        with self.assertRaises(ValueError):
            mcp.write_pilot_note("# Note\nGROQ_API_KEY=not-a-real-key")

    def test_write_rejects_symlinked_parent(self):
        (self.root / "docs").mkdir()
        outside = self.root / "outside"
        outside.mkdir()
        (self.root / "docs" / "goose-worker-pilot").symlink_to(outside, target_is_directory=True)
        with self.assertRaises(ValueError):
            mcp.write_pilot_note("# Goose Worker Pilot Note")

    def test_validation_requires_all_headings_and_rejects_script_markup(self):
        with self.assertRaises(ValueError):
            mcp.validate_pilot_note()
        note = (
            "# Goose Worker Pilot Note\n"
            "## Purpose\n"
            "## Allowed Capabilities\n"
            "## Safety Boundaries\n"
            "## Verification\n"
        )
        mcp.write_pilot_note(note)
        self.assertEqual(mcp.validate_pilot_note(), "GOOSE_PILOT_VALIDATION_PASS")
        (self.root / mcp.PILOT_RELATIVE_PATH).unlink()
        mcp.write_pilot_note(note + "<script>alert(1)</script>\n")
        with self.assertRaises(ValueError):
            mcp.validate_pilot_note()

    def test_mcp_initialize_and_tool_inventory(self):
        init = mcp.handle_message({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
        self.assertEqual(init["result"]["protocolVersion"], "2024-11-05")
        tools = mcp.handle_message({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        names = {tool["name"] for tool in tools["result"]["tools"]}
        self.assertEqual(names, {"read_context_file", "write_pilot_note", "validate_pilot_note"})

    def test_mcp_rejects_unknown_tool_and_extra_arguments(self):
        unknown = mcp.handle_message({
            "jsonrpc": "2.0", "id": 3, "method": "tools/call",
            "params": {"name": "shell", "arguments": {"command": "id"}},
        })
        self.assertTrue(unknown["result"]["isError"])
        extra = mcp.handle_message({
            "jsonrpc": "2.0", "id": 4, "method": "tools/call",
            "params": {"name": "validate_pilot_note", "arguments": {"path": "/etc/passwd"}},
        })
        self.assertTrue(extra["result"]["isError"])

    def test_tool_errors_do_not_leak_filesystem_paths(self):
        target = self.root / mcp.PILOT_RELATIVE_PATH
        target.parent.mkdir(parents=True)
        target.write_text("existing", encoding="utf-8")
        result = mcp.handle_message({
            "jsonrpc": "2.0", "id": 5, "method": "tools/call",
            "params": {"name": "write_pilot_note", "arguments": {"content": "# New note"}},
        })
        rendered = result["result"]["content"][0]["text"]
        self.assertIn("overwrite refused", rendered)
        self.assertNotIn(str(self.root), rendered)
        self.assertNotIn("/workspace", rendered)

    def test_protocol_notifications_do_not_emit_responses(self):
        self.assertIsNone(mcp.handle_message({
            "jsonrpc": "2.0", "method": "notifications/initialized"
        }))

    def test_server_has_no_process_or_network_imports(self):
        source = Path(mcp.__file__).read_text(encoding="utf-8")
        tree = ast.parse(source)
        imported = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        self.assertFalse(imported & {"subprocess", "socket", "urllib", "http", "requests"})

    def test_server_does_not_read_environment(self):
        source = Path(mcp.__file__).read_text(encoding="utf-8")
        self.assertNotIn("os.environ", source)
        self.assertNotIn("getenv(", source)


if __name__ == "__main__":
    unittest.main()
