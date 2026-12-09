import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas" / "script.schema.json").read_text(encoding="utf-8"))
VALID = json.loads(r'''{
    "schema_version": "1.0.0",
    "channel": "sanskar-root-kids",
    "title": "The Honest Rabbit",
    "logline": "A young rabbit learns that honesty builds trust after making a difficult choice.",
    "language": "hi-IN",
    "audience": {
        "age_min": 6,
        "age_max": 12
    },
    "target_duration_seconds": 90,
    "learning_goal": "Understand why telling the truth matters.",
    "scenes": [
        {
            "scene_number": 1,
            "duration_seconds": 45,
            "setting": "A peaceful forest clearing",
            "visual_direction": "Show an original stylized rabbit discovering a fallen fruit basket; use a slow camera push-in.",
            "narration": "एक दिन जंगल में एक खरगोश को फलों की टोकरी मिली।",
            "dialogue": [
                {
                    "speaker": "Rabbit",
                    "text": "यह टोकरी किसकी है?"
                }
            ],
            "on_screen_text": [
                "ईमानदारी सबसे अच्छी नीति है"
            ],
            "audio_cues": [
                {
                    "kind": "sfx",
                    "description": "Soft forest ambience"
                }
            ]
        },
        {
            "scene_number": 2,
            "duration_seconds": 45,
            "setting": "The forest path",
            "visual_direction": "The rabbit returns the basket to its owner; finish on a warm wide shot.",
            "narration": "खरगोश ने टोकरी उसके मालिक को लौटा दी।",
            "dialogue": [],
            "on_screen_text": [],
            "audio_cues": [
                {
                    "kind": "music",
                    "description": "Gentle uplifting instrumental"
                }
            ]
        }
    ],
    "rights_declaration": {
        "script_is_original_or_licensed": true,
        "audio_visual_assets_rights_cleared": true,
        "notes": "Original script and planned assets are cleared for use."
    },
    "review_state": "draft"
}''')

class ProductionScriptSchemaSamples(unittest.TestCase):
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

    def test_missing_required_field(self):
        value = dict(VALID)
        value.pop("scenes")
        self.assert_invalid(value)

    def test_invalid_channel(self):
        value = dict(VALID)
        value["channel"] = "unknown"
        self.assert_invalid(value)

    def test_duration_above_limit(self):
        value = dict(VALID)
        value["target_duration_seconds"] = 901
        self.assert_invalid(value)

    def test_scene_duration_above_limit(self):
        value = dict(VALID)
        value["scenes"] = [dict(VALID["scenes"][0], duration_seconds=181)]
        self.assert_invalid(value)

    def test_scene_missing_visual_direction(self):
        value = dict(VALID)
        scene = dict(VALID["scenes"][0])
        scene.pop("visual_direction")
        value["scenes"] = [scene]
        self.assert_invalid(value)

    def test_invalid_audio_cue_kind(self):
        value = dict(VALID)
        scene = dict(VALID["scenes"][0])
        scene["audio_cues"] = [{"kind": "unknown", "description": "Cue"}]
        value["scenes"] = [scene]
        self.assert_invalid(value)

    def test_extra_root_property(self):
        value = dict(VALID)
        value["unexpected"] = True
        self.assert_invalid(value)

    def test_extra_nested_scene_property(self):
        value = dict(VALID)
        scene = dict(VALID["scenes"][0], arbitrary=True)
        value["scenes"] = [scene]
        self.assert_invalid(value)

    def test_missing_rights_declaration(self):
        value = dict(VALID)
        value.pop("rights_declaration")
        self.assert_invalid(value)

if __name__ == "__main__":
    unittest.main()
