import copy
import unittest
from pathlib import Path

from scripts.validate_production_package import validate_package

def valid_package():
    brief = {
        "schema_version":"1.0.0","channel":"sanskar-root-kids",
        "audience":{"age_min":6,"age_max":12},"language":"hi-IN",
        "target_duration_seconds":15,"topic":"A forest friendship",
        "learning_goal":"Learn the value of helping others","tone":"warm",
        "prohibited_content":[],"rights_declaration":{
            "script_is_original":True,"all_assets_rights_cleared":True,"notes":"Synthetic test only"
        },"approval_state":"approved"
    }
    script = {
        "schema_version":"1.0.0","channel":"sanskar-root-kids","title":"The Helpful Rabbit",
        "logline":"A rabbit helps a friend cross a stream.","language":"hi-IN",
        "audience":{"age_min":6,"age_max":12},"target_duration_seconds":15,
        "learning_goal":"Learn the value of helping others",
        "scenes":[{"scene_number":1,"duration_seconds":15,"setting":"Forest stream",
            "visual_direction":"A rabbit approaches a gentle stream.",
            "narration":"एक खरगोश अपने मित्र की सहायता करता है।","dialogue":[],
            "on_screen_text":[],"audio_cues":[]}],
        "rights_declaration":{"script_is_original_or_licensed":True,
            "audio_visual_assets_rights_cleared":True,"notes":"Original synthetic fixture"},
        "review_state":"approved"
    }
    plan = {
        "schema_version":"1.0.0","source_script_version":"1.0.0","channel":"sanskar-root-kids",
        "render_profile":{"width":1280,"height":720,"fps":24,"video_codec":"h264",
            "pixel_format":"yuv420p","worker_count":1},
        "scenes":[{"scene_number":1,"scene_id":"scene-01","shots":[
            {"shot_number":1,"shot_id":"shot-001","duration_seconds":15,"setting":"Forest stream",
             "composition":"wide","camera_movement":"push_in","character_actions":[],
             "visual_asset_refs":["forest-bg-v1"],"on_screen_text":[],"audio_cues":[],
             "transition":"cut"}]}],
        "rights_declaration":{"all_referenced_assets_rights_cleared":True,"notes":"Cleared fixture"},
        "review_state":"approved"
    }
    manifest = {
        "schema_version":"1.0.0","manifest_id":"assets.demo.v1","channel":"sanskar-root-kids",
        "assets":[{"asset_id":"forest-bg-v1","version":"1.0.0","asset_type":"vector",
            "title":"Synthetic forest background","source_type":"synthetic_generated",
            "creator_or_rights_owner":"Test fixture","license_basis":"Original synthetic test",
            "rights_status":"verified","is_original_or_derived":"synthetic",
            "approval_state":"approved"}],"review_state":"approved"
    }
    task = {
        "schema_version":"1.0.0","task_id":"demo-render-001","channel":"sanskar-root-kids",
        "source_script_ref":"script.demo.v1","scene_plan_ref":"sceneplan.demo.v1",
        "asset_manifest_ref":"assets.demo.v1",
        "render_profile":copy.deepcopy(plan["render_profile"]),
        "limits":{"max_duration_seconds":30,"timeout_seconds":600,"max_output_bytes":104857600},
        "approval_state":"approved","output_ref":"output.demo.render001"
    }
    qc = {
        "schema_version":"1.0.0","task_id":"demo-render-001","status":"passed",
        "media_probe":{"container":"mp4","video_codec":"h264","width":1280,"height":720,
            "fps":24,"duration_seconds":15,"audio_codec":"aac"},
        "checks":[{"check_id":"dimensions","result":"pass","measured":"1280x720",
            "expected":"1280x720","message":"Dimensions match."}],
        "issues":[],"artifact_sha256":"b"*64,"review_state":"pending_review"
    }
    return {"brief":brief,"script":script,"scene_plan":plan,"asset_manifest":manifest,
        "render_task":task,"qc_report":qc,
        "document_refs":{"brief":"brief.demo.v1","script":"script.demo.v1",
            "scene_plan":"sceneplan.demo.v1","asset_manifest":"assets.demo.v1"}}

class ProductionPackageValidatorTests(unittest.TestCase):
    def test_valid_complete_package(self):
        self.assertEqual(validate_package(valid_package()), [])

    def test_rejects_unapproved_brief(self):
        p=valid_package(); p["brief"]["approval_state"]="pending_review"
        self.assertIn("brief must be approved", validate_package(p))

    def test_rejects_channel_mismatch(self):
        p=valid_package(); p["scene_plan"]["channel"]="suraj-singh-gyaan"
        self.assertTrue(any("scene_plan channel" in e for e in validate_package(p)))

    def test_rejects_document_reference_mismatch(self):
        p=valid_package(); p["render_task"]["source_script_ref"]="script.other.v1"
        self.assertTrue(any("source_script_ref" in e for e in validate_package(p)))

    def test_rejects_asset_manifest_reference_mismatch(self):
        p=valid_package(); p["render_task"]["asset_manifest_ref"]="assets.other.v1"
        self.assertTrue(any("asset_manifest_ref" in e for e in validate_package(p)))

    def test_rejects_duplicate_asset_ids(self):
        p=valid_package(); p["asset_manifest"]["assets"].append(copy.deepcopy(p["asset_manifest"]["assets"][0]))
        self.assertTrue(any("duplicate asset_id" in e for e in validate_package(p)))

    def test_rejects_unapproved_or_unverified_asset(self):
        p=valid_package(); p["asset_manifest"]["assets"][0]["approval_state"]="pending_review"
        self.assertTrue(any("missing or unapproved asset" in e for e in validate_package(p)))

    def test_rejects_missing_asset_reference(self):
        p=valid_package(); p["scene_plan"]["scenes"][0]["shots"][0]["visual_asset_refs"]=["unknown-asset"]
        self.assertTrue(any("missing or unapproved asset" in e for e in validate_package(p)))

    def test_rejects_non_contiguous_script_scenes(self):
        p=valid_package(); p["script"]["scenes"][0]["scene_number"]=2
        self.assertTrue(any("script scene_number" in e for e in validate_package(p)))

    def test_rejects_scene_duration_mismatch(self):
        p=valid_package(); p["scene_plan"]["scenes"][0]["shots"][0]["duration_seconds"]=14
        self.assertTrue(any("shot durations" in e for e in validate_package(p)))

    def test_rejects_brief_duration_mismatch(self):
        p=valid_package(); p["brief"]["target_duration_seconds"]=20
        self.assertTrue(any("target duration" in e for e in validate_package(p)))

    def test_rejects_profile_mismatch(self):
        p=valid_package(); p["render_task"]["render_profile"]["fps"]=30
        self.assertTrue(any("profile does not exactly match" in e for e in validate_package(p)))

    def test_rejects_two_workers(self):
        p=valid_package(); p["render_task"]["render_profile"]["worker_count"]=2
        self.assertTrue(any("worker_count" in e for e in validate_package(p)))

    def test_rejects_qc_false_pass_with_failed_check(self):
        p=valid_package(); p["qc_report"]["checks"][0]["result"]="fail"
        self.assertTrue(any("QC status passed contradicts" in e for e in validate_package(p)))

    def test_rejects_qc_false_pass_with_critical_issue(self):
        p=valid_package(); p["qc_report"]["issues"]=[{"severity":"critical","code":"BLACK_FRAMES",
            "message":"Black frames detected"}]
        self.assertTrue(any("QC status passed contradicts" in e for e in validate_package(p)))

    def test_rejects_approved_qc_without_pass(self):
        p=valid_package(); p["qc_report"]["status"]="partial"; p["qc_report"]["review_state"]="approved"
        self.assertTrue(any("QC cannot be approved" in e for e in validate_package(p)))

    def test_rejects_url_like_opaque_reference(self):
        p=valid_package(); p["document_refs"]["script"]="https://example.invalid/script.json"
        self.assertTrue(any("opaque identifier" in e for e in validate_package(p)))

    def test_rejects_path_like_opaque_reference(self):
        p=valid_package(); p["document_refs"]["script"]="../private/script.json"
        self.assertTrue(any("opaque identifier" in e for e in validate_package(p)))

    def test_rejects_unapproved_render_task(self):
        p=valid_package(); p["render_task"]["approval_state"]="pending_review"
        self.assertIn("render_task must be approved", validate_package(p))

    def test_rejects_qc_task_id_mismatch(self):
        p=valid_package(); p["qc_report"]["task_id"]="another-task"
        self.assertIn("QC task_id does not match render task", validate_package(p))

if __name__ == "__main__":
    unittest.main()
