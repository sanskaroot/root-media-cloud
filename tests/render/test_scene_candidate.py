import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCENE = ROOT / "motion-graphics" / "hyperframes-pilot" / "vertical-slice" / "index.html"


@unittest.skipUnless(SCENE.is_file(), "Goose-generated scene is added by the manual render task")
class SceneCandidateTests(unittest.TestCase):
    def test_scene_source_exists_and_is_bounded(self):
        self.assertTrue(SCENE.is_file(), "Goose candidate index.html is missing")
        self.assertGreater(SCENE.stat().st_size, 500)
        self.assertLessEqual(SCENE.stat().st_size, 18_000)

    def test_hyperframes_composition_contract(self):
        source = SCENE.read_text(encoding="utf-8")
        for marker in (
            'id="root"', 'data-composition-id="root"', 'data-start="0"',
            'data-width="1280"', 'data-height="720"', 'data-duration="10"',
            './node_modules/gsap/dist/gsap.min.js', 'gsap.timeline',
            'window.__timelines.root',
        ):
            self.assertIn(marker, source)

    def test_no_external_or_unsafe_capabilities(self):
        source = SCENE.read_text(encoding="utf-8")
        forbidden = (
            r"(?i)https?://", r"(?i)@import\s", r"(?i)\bfetch\s*\(",
            r"(?i)\bXMLHttpRequest\b", r"(?i)\bWebSocket\b",
            r"(?i)\beval\s*\(", r"(?i)<\s*(iframe|object|embed)\b",
            r"(?i)\bon[a-z]+\s*=", r"(?i)\bgsk_[A-Za-z0-9]{16,}\b",
        )
        for pattern in forbidden:
            self.assertIsNone(re.search(pattern, source), pattern)


if __name__ == "__main__":
    unittest.main()
