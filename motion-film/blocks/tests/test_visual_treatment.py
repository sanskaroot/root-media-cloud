import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "render_blocks.py"
SPEC = importlib.util.spec_from_file_location("render_blocks", SCRIPT)
render_blocks = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(render_blocks)


class ShauryaVisualTreatmentTests(unittest.TestCase):
    def test_block_uses_dark_green_gold_saffron_palette_and_word_reveal(self):
        block = (1, 0.0, 10.0, "Opening", "radial", "push", "hyperframes", "crossfade")
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "block-01.html"
            render_blocks.composition(block, 10.6, target)
            html = target.read_text(encoding="utf-8")
        self.assertIn("radial-gradient(ellipse at 50% 44%,#172b22", html)
        self.assertIn("#e7a15b", html)
        self.assertIn("#e7cb70", html)
        self.assertIn("#b2c69a", html)
        self.assertIn('class="word word-', html)
        self.assertIn("stagger:.12", html)
        self.assertIn("power3.out", html)
        self.assertIn("SHAURYA BHAWAN / 01", html)
        self.assertIn("accent-rule", html)

    def test_all_27_editorial_titles_are_available(self):
        self.assertEqual(set(render_blocks.HINDI), set(range(1, 28)))
        for title in render_blocks.HINDI.values():
            self.assertTrue(title.strip())


if __name__ == "__main__":
    unittest.main()
