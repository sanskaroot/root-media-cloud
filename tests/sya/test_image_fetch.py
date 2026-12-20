import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[2] / "tools" / "sya" / "image_fetch.py"
spec = importlib.util.spec_from_file_location("image_fetch", MODULE_PATH)
image_fetch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(image_fetch)


class ImageFetchContractTests(unittest.TestCase):
    def test_prompt_length_guard(self):
        with self.assertRaises(ValueError):
            image_fetch.fetch_image("x" * 1001, Path("unused"))

    def test_rate_limit_floor(self):
        with self.assertRaises(ValueError):
            image_fetch.generate(Path("unused.json"), Path("unused"), private_test_only=True, interval_seconds=44)

    def test_manifest_count_guard_before_network(self):
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            manifest = Path(directory) / "empty.json"
            manifest.write_text("[]", encoding="utf-8")
            with self.assertRaises(ValueError):
                image_fetch.generate(manifest, Path(directory) / "out", private_test_only=True)


if __name__ == "__main__":
    unittest.main()
