import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).with_name("goose_jungle_mcp.py")
spec = importlib.util.spec_from_file_location("goose_jungle_mcp", MODULE_PATH)
worker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(worker)

VALID_HTML = """<!doctype html>
<html><head><script src="./node_modules/gsap/dist/gsap.min.js"></script></head>
<body><main id="root" data-composition-id="root" data-start="0" data-width="1280" data-height="720" data-duration="20"></main>
<script>window.__timelines = {}; window.__timelines.root = gsap.timeline();</script>
</body></html>"""


class GooseWorkerOfflineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.old_root = worker.WORKSPACE_ROOT
        worker.WORKSPACE_ROOT = Path(self.temp.name)
        (worker.WORKSPACE_ROOT / ".github/goose/tasks").mkdir(parents=True)
        (worker.WORKSPACE_ROOT / ".github/goose/tasks/JUNGLE_INTRO_TASK.md").write_text("Offline task", encoding="utf-8")

    def tearDown(self):
        worker.WORKSPACE_ROOT = self.old_root
        self.temp.cleanup()

    def test_read_fixed_task_offline(self):
        self.assertEqual(worker.read_task(), "Offline task")

    def test_write_then_validate_scene_offline(self):
        self.assertEqual(worker.write_scene_source(VALID_HTML), "SCENE_SOURCE_WRITTEN")
        self.assertEqual(worker.validate_scene_source(), "GOOSE_SCENE_SOURCE_VALID")

    def test_scene_is_create_once_no_overwrite(self):
        worker.write_scene_source(VALID_HTML)
        with self.assertRaises(FileExistsError):
            worker.write_scene_source(VALID_HTML)

    def test_rejects_remote_network_source(self):
        with self.assertRaises(ValueError):
            worker.write_scene_source(VALID_HTML.replace("</body>", '<img src="https://example.invalid/x"></body>'))

    def test_rejects_incomplete_scene(self):
        with self.assertRaises(ValueError):
            worker.write_scene_source("<!doctype html><html></html>")

    def test_rpc_tool_call_returns_success(self):
        response = worker.handle_message({
            "jsonrpc": "2.0", "id": 1, "method": "tools/call",
            "params": {"name": "read_task", "arguments": {"task_id": "root-media-cloud-jungle-intro-20s-v1"}}
        })
        self.assertEqual(response["result"]["content"][0]["text"], "Offline task")

    def test_restricted_worker_has_no_network_or_process_imports(self):
        import ast
        tree = ast.parse(MODULE_PATH.read_text(encoding="utf-8"))
        roots = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                roots.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                roots.add(node.module.split(".")[0])
        self.assertFalse(roots.intersection({"subprocess", "socket", "urllib", "http", "requests"}))


if __name__ == "__main__":
    unittest.main()
