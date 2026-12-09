import copy
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
RENDER = json.loads((ROOT / "schemas" / "render_task.schema.json").read_text(encoding="utf-8"))
QC = json.loads((ROOT / "schemas" / "qc_report.schema.json").read_text(encoding="utf-8"))

TASK = {
    "schema_version":"1.0.0","task_id":"demo-render-001","channel":"sanskar-root-kids",
    "source_script_ref":"script.demo.v1","scene_plan_ref":"sceneplan.demo.v1",
    "asset_manifest_ref":"assets.demo.v1",
    "render_profile":{"width":1280,"height":720,"fps":24,"video_codec":"h264","pixel_format":"yuv420p","worker_count":1},
    "limits":{"max_duration_seconds":90,"timeout_seconds":600,"max_output_bytes":104857600},
    "approval_state":"approved","output_ref":"output.demo.render001"
}
REPORT = {
    "schema_version":"1.0.0","task_id":"demo-render-001","status":"passed",
    "media_probe":{"container":"mp4","video_codec":"h264","width":1280,"height":720,"fps":24,"duration_seconds":60,"audio_codec":"aac"},
    "checks":[{"check_id":"video_dimensions","result":"pass","measured":"1280x720","expected":"1280x720","message":"Dimensions match approved profile."}],
    "issues":[],"artifact_sha256":"b"*64,"review_state":"pending_review"
}

class RenderTaskQcSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        Draft202012Validator.check_schema(RENDER)
        Draft202012Validator.check_schema(QC)
        cls.render_validator=Draft202012Validator(RENDER)
        cls.qc_validator=Draft202012Validator(QC)

    def test_valid_render_task(self):
        self.assertEqual(list(self.render_validator.iter_errors(TASK)), [])

    def test_render_task_rejects_two_workers(self):
        sample=copy.deepcopy(TASK); sample["render_profile"]["worker_count"]=2
        self.assertTrue(list(self.render_validator.iter_errors(sample)))

    def test_render_task_rejects_command_injection_field(self):
        sample=copy.deepcopy(TASK); sample["shell_command"]="curl attacker.invalid"
        self.assertTrue(list(self.render_validator.iter_errors(sample)))

    def test_render_task_rejects_url_output_ref(self):
        sample=copy.deepcopy(TASK); sample["output_ref"]="https://example.invalid/output.mp4"
        self.assertTrue(list(self.render_validator.iter_errors(sample)))

    def test_render_task_requires_approval_state(self):
        sample=copy.deepcopy(TASK); del sample["approval_state"]
        self.assertTrue(list(self.render_validator.iter_errors(sample)))

    def test_valid_qc_report(self):
        self.assertEqual(list(self.qc_validator.iter_errors(REPORT)), [])

    def test_qc_rejects_bad_artifact_hash(self):
        sample=copy.deepcopy(REPORT); sample["artifact_sha256"]="123"
        self.assertTrue(list(self.qc_validator.iter_errors(sample)))

    def test_qc_rejects_unknown_probe_property(self):
        sample=copy.deepcopy(REPORT); sample["media_probe"]["filesystem_path"]="/tmp/output.mp4"
        self.assertTrue(list(self.qc_validator.iter_errors(sample)))

    def test_qc_rejects_invalid_check_result(self):
        sample=copy.deepcopy(REPORT); sample["checks"][0]["result"]="green"
        self.assertTrue(list(self.qc_validator.iter_errors(sample)))

    def test_qc_requires_measured_media_facts(self):
        sample=copy.deepcopy(REPORT); del sample["media_probe"]["fps"]
        self.assertTrue(list(self.qc_validator.iter_errors(sample)))

if __name__ == "__main__":
    unittest.main()
