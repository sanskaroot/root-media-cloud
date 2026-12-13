import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("hybrid_scene_classifier", ROOT / "scripts" / "hybrid_scene_classifier.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
FIXTURE = json.loads((ROOT / "films" / "fixtures" / "hybrid-first-minute.json").read_text(encoding="utf-8"))

class HybridSceneClassifierTests(unittest.TestCase):
    def test_first_minute_fixture_validates_to_exact_60_seconds(self):
        result = MODULE.validate_film(FIXTURE)
        self.assertEqual(result["duration_frames"], 1440)
        self.assertEqual(result["duration_seconds"], 60)
        self.assertEqual(result["scene_count"], 6)

    def test_classifies_all_four_modes(self):
        result = MODULE.validate_film(FIXTURE)
        self.assertEqual(result["mode_counts"], {
            "blender_animation": 1, "hybrid": 1, "image_motion": 3, "still": 1
        })

    def test_duplicate_scene_id_rejected(self):
        value = copy.deepcopy(FIXTURE)
        value["scenes"][1]["scene_id"] = value["scenes"][0]["scene_id"]
        with self.assertRaisesRegex(ValueError, "duplicate scene_id"):
            MODULE.validate_film(value)

    def test_wrong_duration_total_rejected(self):
        value = copy.deepcopy(FIXTURE)
        value["scenes"][0]["duration_seconds"] = 9
        with self.assertRaisesRegex(ValueError, "1440 frames"):
            MODULE.validate_film(value)

    def test_non_integer_frame_duration_rejected(self):
        value = copy.deepcopy(FIXTURE)
        value["scenes"][0]["duration_seconds"] = 1.01
        with self.assertRaisesRegex(ValueError, "whole frame"):
            MODULE.validate_film(value)

    def test_unsupported_camera_move_rejected(self):
        value = copy.deepcopy(FIXTURE)
        value["scenes"][0]["camera_move"] = "orbit"
        with self.assertRaisesRegex(ValueError, "unsupported camera_move"):
            MODULE.validate_film(value)

    def test_missing_asset_hash_rejected(self):
        value = copy.deepcopy(FIXTURE)
        value["scenes"][0]["assets"][0]["sha256"] = "not-a-hash"
        with self.assertRaisesRegex(ValueError, "sha256"):
            MODULE.validate_film(value)

    def test_cache_key_changes_when_render_settings_change(self):
        scene = copy.deepcopy(FIXTURE["scenes"][0])
        a = MODULE.scene_cache_key(scene, {"fps": 24, "samples": 16})
        b = MODULE.scene_cache_key(scene, {"fps": 24, "samples": 48})
        self.assertNotEqual(a, b)

    def test_cache_key_is_deterministic(self):
        scene = copy.deepcopy(FIXTURE["scenes"][0])
        settings = {"fps": 24, "proxy": {"width": 854, "height": 480}}
        self.assertEqual(MODULE.scene_cache_key(scene, settings), MODULE.scene_cache_key(scene, settings))

    def test_missing_hindi_text_cue_rejected(self):
        value = copy.deepcopy(FIXTURE)
        for scene in value["scenes"]:
            scene["text"] = {"copy": [], "language": "none", "animated": False}
        with self.assertRaisesRegex(ValueError, "Hindi text cue"):
            MODULE.validate_film(value)

if __name__ == "__main__":
    unittest.main()
