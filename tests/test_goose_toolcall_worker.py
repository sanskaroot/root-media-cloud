import importlib.util, json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT=Path(__file__).resolve().parents[1]/".github/scripts/goose_toolcall_mcp.py"
SPEC=importlib.util.spec_from_file_location("goose_toolcall_mcp",SCRIPT)
worker=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(worker)

class GooseToolcallWorkerTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory()
  self.patch=patch.object(worker,"ROOT",Path(self.tmp.name)); self.patch.start()
 def tearDown(self):
  self.patch.stop(); self.tmp.cleanup()
 def test_only_two_fixed_tools_are_exposed(self):
  self.assertEqual({t["name"] for t in worker.TOOLS},{"create_marker_file","run_fixed_tests"})
 def test_create_then_fixed_tests(self):
  self.assertEqual(worker.call("create_marker_file",{"content":worker.EXPECTED}),"FIXED_MARKER_FILE_CREATED")
  self.assertEqual(worker.call("run_fixed_tests",{}),"FIXED_TESTS_PASS:3/3")
 def test_overwrite_is_refused(self):
  worker.call("create_marker_file",{"content":worker.EXPECTED})
  with self.assertRaises(FileExistsError): worker.call("create_marker_file",{"content":worker.EXPECTED})
 def test_rejects_wrong_content_and_arbitrary_arguments(self):
  with self.assertRaises(ValueError): worker.call("create_marker_file",{"content":"other"})
  with self.assertRaises(ValueError): worker.call("create_marker_file",{"content":worker.EXPECTED,"path":"../../x"})
  with self.assertRaises(ValueError): worker.call("run_fixed_tests",{"command":"bash"})
 def test_jsonrpc_tool_call_roundtrip(self):
  created=worker.handle({"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"create_marker_file","arguments":{"content":worker.EXPECTED}}})
  tested=worker.handle({"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"run_fixed_tests","arguments":{}}})
  self.assertIn("FIXED_MARKER_FILE_CREATED",created["result"]["content"][0]["text"])
  self.assertIn("FIXED_TESTS_PASS:3/3",tested["result"]["content"][0]["text"])
 def test_rejects_symlink(self):
  outside=Path(self.tmp.name)/"outside"; outside.write_text(worker.EXPECTED+"\n")
  target=Path(self.tmp.name)/worker.TARGET; target.symlink_to(outside)
  with self.assertRaises(ValueError): worker.run_fixed_tests()

if __name__=="__main__": unittest.main()
