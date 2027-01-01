import importlib.util
import unittest
import tempfile
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "tools" / "why-companies-printing-again" / "build_motion.py"
SPEC = importlib.util.spec_from_file_location("printing_again_builder", MODULE)
BUILDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILDER)


class SceneScheduleTests(unittest.TestCase):
    def test_close_opening_anchors_get_safe_windows(self):
        starts = BUILDER.schedule_starts([0.0, 0.18, 2.0, 4.0], 10.0)
        self.assertEqual(starts[0], 0.0)
        self.assertTrue(all(b - a >= 0.89 for a, b in zip(starts, starts[1:])))
        self.assertLess(starts[-1], 10.0)

    def test_dense_multi_image_targets_remain_monotonic_and_bounded(self):
        targets = [0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07]
        starts = BUILDER.schedule_starts(targets, 12.0)
        self.assertEqual(starts, sorted(starts))
        self.assertTrue(all(0 <= value < 12.0 for value in starts))
        self.assertTrue(all(b - a >= 0.89 for a, b in zip(starts, starts[1:])))

    def test_many_scenes_fit_short_audio_by_scaling_minimum(self):
        starts = BUILDER.schedule_starts([0.0] * 36, 8.0)
        self.assertEqual(len(starts), 36)
        self.assertEqual(starts[0], 0.0)
        self.assertTrue(all(b > a for a, b in zip(starts, starts[1:])))
        self.assertLess(starts[-1], 8.0)

    def test_malformed_timing_json_fails_closed(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.json"
            path.write_text('{"segments": []} trailing', encoding="utf-8")
            with self.assertRaises(ValueError):
                BUILDER.load_timing_words(path)

    def test_empty_timing_segments_fail_closed(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "empty.json"
            path.write_text('{"segments": []}', encoding="utf-8")
            with self.assertRaises(ValueError):
                BUILDER.load_timing_words(path)

    def test_missing_scene_asset_fails_closed(self):
        with tempfile.TemporaryDirectory() as folder:
            specs = [{"filename": "not-present.png"}]
            with self.assertRaises(FileNotFoundError):
                BUILDER.validate_scene_assets(specs, folder)

    def test_invalid_inputs_fail_closed(self):
        with self.assertRaises(ValueError):
            BUILDER.schedule_starts([], 10.0)
        with self.assertRaises(ValueError):
            BUILDER.schedule_starts([0.0], 0.0)
        with self.assertRaises(ValueError):
            BUILDER.schedule_starts([11.0], 10.0)


if __name__ == "__main__":
    unittest.main()
