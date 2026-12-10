import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_jungle_scene import validate

class LocalSceneValidationTests(unittest.TestCase):
    def test_committed_scene_passes(self):
        source = (ROOT / "motion-graphics/hyperframes-pilot/jungle-intro/index.html").read_text(encoding="utf-8")
        validate(source)

    def test_character_animation_uses_nested_motion_wrappers(self):
        source = (ROOT / "motion-graphics/hyperframes-pilot/jungle-intro/index.html").read_text(encoding="utf-8")
        self.assertIn('<g id="rabbit" transform="translate(390 420)"><g id="rabbit-motion">', source)
        self.assertIn('<g id="lion" transform="translate(875 420)"><g id="lion-motion">', source)
        self.assertIn('tl.from("#rabbit-motion"', source)
        self.assertIn('tl.from("#lion-motion"', source)

    def test_remote_fetch_is_rejected(self):
        with self.assertRaises(ValueError):
            validate('<!doctype html><script>fetch("https://example.invalid")</script>')

    def test_inline_event_handler_is_rejected(self):
        with self.assertRaises(ValueError):
            validate('<!doctype html><div onclick="alert(1)"></div>')

if __name__ == "__main__":
    unittest.main()
