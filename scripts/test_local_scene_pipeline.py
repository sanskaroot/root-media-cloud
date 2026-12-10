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

    def test_remote_fetch_is_rejected(self):
        with self.assertRaises(ValueError):
            validate('<!doctype html><script>fetch("https://example.invalid")</script>')

    def test_inline_event_handler_is_rejected(self):
        with self.assertRaises(ValueError):
            validate('<!doctype html><div onclick="alert(1)"></div>')

if __name__ == "__main__":
    unittest.main()
