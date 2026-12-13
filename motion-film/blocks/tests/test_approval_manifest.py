import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "approval_manifest.py"

class ApprovalManifestTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.manifest = self.root / "manifest.json"
        data = {"schema_version":1,"source_duration_seconds":268.458667,"blocks":[
            {"block":i,"status":"PENDING","run_id":None,"artifact_name":None,"sha256":None,
             "render_duration_seconds":None,"rendered_commit":None,"reviewed_by":None,"approved_at":None,"notes":""}
            for i in range(1,28)]}
        self.manifest.write_text(json.dumps(data),encoding="utf-8")
        self.qc = self.root / "qc.json"
        self.digest = "a"*64
        self.qc.write_text(json.dumps({"block":1,"result":"PASS","sha256":self.digest,
            "probe":{"format":{"duration":"10.6"}},
            "checks":{"video_stream":True,"duration":True,"silent_block":True}}),encoding="utf-8")

    def run_cli(self,*args,ok=True):
        result=subprocess.run([sys.executable,str(SCRIPT),"--manifest",str(self.manifest),*args],
            text=True,capture_output=True)
        self.assertEqual(result.returncode==0,ok,result.stdout+"\n"+result.stderr)
        return result

    def test_record_render_requires_all_qc_checks(self):
        self.run_cli("record-render","--block","1","--run-id","123","--artifact-name","shaurya-bhawan-block-1-review",
            "--qc",str(self.qc),"--commit","deadbeef")
        row=json.loads(self.manifest.read_text())["blocks"][0]
        self.assertEqual(row["status"],"RENDERED")
        self.assertEqual(row["sha256"],self.digest)

    def test_human_approval_requires_exact_run_and_sha(self):
        self.run_cli("record-render","--block","1","--run-id","123","--artifact-name","artifact",
            "--qc",str(self.qc),"--commit","deadbeef")
        self.run_cli("approve","--block","1","--run-id","123","--sha256",self.digest,
            "--reviewer","reviewer","--confirmation","APPROVE")
        row=json.loads(self.manifest.read_text())["blocks"][0]
        self.assertEqual(row["status"],"APPROVED")
        self.assertEqual(row["reviewed_by"],"reviewer")

    def test_wrong_sha_cannot_approve(self):
        self.run_cli("record-render","--block","1","--run-id","123","--artifact-name","artifact",
            "--qc",str(self.qc),"--commit","deadbeef")
        self.run_cli("approve","--block","1","--run-id","123","--sha256","b"*64,
            "--reviewer","reviewer","--confirmation","APPROVE",ok=False)

    def test_assembly_gate_requires_all_27_approved(self):
        self.run_cli("validate-all",ok=False)

    def test_serial_order_blocks_skipping_unapproved_predecessor(self):
        self.run_cli("check-next","--block","2",ok=False)
        self.run_cli("record-render","--block","2","--run-id","124","--artifact-name","artifact",
            "--qc",str(self.qc),"--commit","deadbeef",ok=False)

    def test_sequential_loop_advances_after_automated_qc_pass(self):
        self.run_cli("record-render","--block","1","--run-id","123","--artifact-name","block-1",
            "--qc",str(self.qc),"--commit","deadbeef")
        self.run_cli("check-next","--block","2")
        qc=json.loads(self.qc.read_text());qc["block"]=2
        self.qc.write_text(json.dumps(qc),encoding="utf-8")
        self.run_cli("record-render","--block","2","--run-id","123","--artifact-name","block-2",
            "--qc",str(self.qc),"--commit","deadbeef")
        rows=json.loads(self.manifest.read_text())["blocks"]
        self.assertEqual(rows[0]["status"],"RENDERED")
        self.assertEqual(rows[1]["status"],"RENDERED")
        self.run_cli("check-next","--block","3")

    def test_rerender_invalidates_downstream_approvals(self):
        data=json.loads(self.manifest.read_text())
        for row in data["blocks"][:3]:
            row.update({"status":"APPROVED","run_id":100+row["block"],
                "artifact_name":"old-artifact","sha256":"b"*64,
                "render_duration_seconds":10.6,"reviewed_by":"reviewer","approved_at":"yesterday"})
        self.manifest.write_text(json.dumps(data))
        qc=json.loads(self.qc.read_text());qc["block"]=2
        self.qc.write_text(json.dumps(qc))
        self.run_cli("record-render","--block","2","--run-id","124","--artifact-name","new-artifact",
            "--qc",str(self.qc),"--commit","deadbeef")
        rows=json.loads(self.manifest.read_text())["blocks"]
        self.assertEqual(rows[1]["status"],"RENDERED")
        self.assertEqual(rows[2]["status"],"PENDING")
        self.assertIsNone(rows[2]["sha256"])

    def test_render_qc_must_be_all_true(self):
        qc=json.loads(self.qc.read_text());qc["checks"]["motion"]=False
        self.qc.write_text(json.dumps(qc))
        self.run_cli("record-render","--block","1","--run-id","123","--artifact-name","artifact",
            "--qc",str(self.qc),"--commit","deadbeef",ok=False)

if __name__ == "__main__":
    unittest.main()
