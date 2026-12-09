import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas" / "scene_plan.schema.json").read_text(encoding="utf-8"))
VALID = {
    "schema_version": "1.0.0",
    "source_script_version": "1.0.0",
    "channel": "sanskar-root-kids",
    "render_profile": {"width": 1280, "height": 720, "fps": 24, "video_codec": "h264", "pixel_format": "yuv420p", "worker_count": 1},
    "scenes": [{
        "scene_number": 1, "scene_id": "scene-01",
        "shots": [{
            "shot_number": 1, "shot_id": "shot-001", "duration_seconds": 8,
            "setting": "Forest clearing", "composition": "wide", "camera_movement": "push_in",
            "character_actions": [{"character_id": "rabbit-main", "action": "Walks toward the fallen basket", "expression": "curious"}],
            "visual_asset_refs": ["characters/rabbit-main/v1", "backgrounds/forest-clearing/v1"],
            "on_screen_text": ["जंगल की सीख"],
            "audio_cues": [{"kind": "sfx", "description": "Soft forest ambience"}],
            "transition": "dissolve"
        }]
    }],
    "rights_declaration": {"all_referenced_assets_rights_cleared": True, "notes": "Original or licensed assets only."},
    "review_state": "draft"
}

class ScenePlanSchemaSamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        Draft202012Validator.check_schema(SCHEMA)
        cls.validator = Draft202012Validator(SCHEMA)

    def assert_invalid(self, value):
        self.assertFalse(self.validator.is_valid(value), value)

    def test_schema_is_valid_draft_2020_12(self):
        self.assertEqual(SCHEMA["$schema"], "https://json-schema.org/draft/2020-12/schema")

    def test_valid_sample(self):
        self.assertEqual(list(self.validator.iter_errors(VALID)), [])

    def test_missing_scenes(self):
        value = dict(VALID)
        value.pop("scenes")
        self.assert_invalid(value)

    def test_invalid_channel(self):
        value = dict(VALID)
        value["channel"] = "other"
        self.assert_invalid(value)

    def test_invalid_render_profile(self):
        value = dict(VALID)
        value["render_profile"] = dict(VALID["render_profile"], worker_count=2)
        self.assert_invalid(value)

    def test_shot_duration_over_limit(self):
        value = json.loads(json.dumps(VALID))
        value["scenes"][0]["shots"][0]["duration_seconds"] = 181
        self.assert_invalid(value)

    def test_invalid_camera_movement(self):
        value = json.loads(json.dumps(VALID))
        value["scenes"][0]["shots"][0]["camera_movement"] = "orbit"
        self.assert_invalid(value)

    def test_missing_asset_rights(self):
        value = dict(VALID)
        value.pop("rights_declaration")
        self.assert_invalid(value)

    def test_unknown_root_property(self):
        value = dict(VALID)
        value["extra"] = True
        self.assert_invalid(value)

    def test_unknown_nested_shot_property(self):
        value = json.loads(json.dumps(VALID))
        value["scenes"][0]["shots"][0]["extra"] = True
        self.assert_invalid(value)

    def test_invalid_character_expression(self):
        value = json.loads(json.dumps(VALID))
        value["scenes"][0]["shots"][0]["character_actions"][0]["expression"] = "ecstatic"
        self.assert_invalid(value)

if __name__ == "__main__":
    unittest.main()
