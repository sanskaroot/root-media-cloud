import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "sya"))
from build_shaurya_45s import choose_excerpt, fmt_srt

class Shaurya45Tests(unittest.TestCase):
    def test_selects_complete_topic_excerpt_near_45_seconds(self):
        segments = [
            {"start": i * 7.5, "end": (i + 1) * 7.5,
             "text": ("शौर्य भवन भारतीय सेना का नया मुख्यालय है।" if i == 0 else f"यह एक सत्यापित वाक्य संख्या {i} है।")}
            for i in range(6)
        ]
        first, last, text, duration = choose_excerpt(segments)
        self.assertEqual(first["start"], 0)
        self.assertEqual(last["end"], 45)
        self.assertGreaterEqual(duration, 30)
        self.assertLessEqual(duration, 60)
        self.assertIn("शौर्य", text)

    def test_refuses_excerpt_without_topic_evidence(self):
        segments = [
            {"start": i * 8, "end": (i + 1) * 8, "text": f"यह सामान्य वाक्य संख्या {i} है।"}
            for i in range(5)
        ]
        with self.assertRaises(RuntimeError):
            choose_excerpt(segments)

    def test_refuses_incomplete_sentence_end(self):
        segments = [
            {"start": i * 8, "end": (i + 1) * 8,
             "text": "शौर्य भवन का परिचय" if i == 4 else "यह एक वाक्य है।"}
            for i in range(5)
        ]
        with self.assertRaises(RuntimeError):
            choose_excerpt(segments)

    def test_srt_timestamp_format(self):
        self.assertEqual(fmt_srt(3661.234), "01:01:01,234")

if __name__ == "__main__":
    unittest.main()
