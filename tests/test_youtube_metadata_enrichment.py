import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

from tools.youtube_audit.enrich_public_metadata import (
    MAX_LIMIT,
    enrich_rows,
    find_inventory_json,
    select_slice,
)


class FakeYDL:
    def __init__(self, options, infos=None, errors=None):
        self.options = options
        self.infos = infos or {}
        self.errors = errors or {}
        self.calls = []

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def extract_info(self, url, download=False):
        self.calls.append((url, download))
        video_id = url.rsplit("=", 1)[-1]
        if video_id in self.errors:
            raise self.errors[video_id]
        return self.infos.get(video_id)


class MetadataEnrichmentTests(unittest.TestCase):
    def test_inventory_discovery_excludes_companion_manifest(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            primary = root / "public-uploads-20261229T141231Z.json"
            manifest = root / "public-uploads-20261229T141231Z.manifest.json"
            primary.write_text("{}", encoding="utf-8")
            manifest.write_text("{}", encoding="utf-8")
            self.assertEqual(find_inventory_json(root), primary)
            (root / "public-uploads-extra.json").write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "found 2"):
                find_inventory_json(root)

    def test_slice_and_hard_cap(self):
        rows = [{"video_id": str(i)} for i in range(100)]
        self.assertEqual(len(select_slice(rows, 10, 50)), 50)
        self.assertEqual(select_slice(rows, 98, 50), rows[98:])
        with self.assertRaises(ValueError):
            select_slice(rows, 0, MAX_LIMIT + 1)
        with self.assertRaises(ValueError):
            select_slice(rows, -1, 10)

    def test_preserves_rows_and_records_errors(self):
        rows = [
            {"video_id": "abcdefghijk", "title": "first"},
            {"video_id": "lmnopqrstuv", "title": "second"},
            {"video_id": "bad", "title": "invalid"},
        ]
        made = {}

        def factory(options):
            made["options"] = options
            made["ydl"] = FakeYDL(
                options,
                infos={"abcdefghijk": {"upload_date": "20261201", "duration": 90, "view_count": 123}},
                errors={"lmnopqrstuv": RuntimeError("private response omitted")},
            )
            return made["ydl"]

        sleeps = []
        result = enrich_rows(rows, factory, sleep_fn=sleeps.append, delay_seconds=1.5)
        self.assertEqual(len(result), 3)
        self.assertEqual(result[0]["enrichment_status"], "success")
        self.assertEqual(result[0]["upload_date"], "20261201")
        self.assertEqual(result[0]["duration_seconds"], 90)
        self.assertEqual(result[1]["enrichment_status"], "error")
        self.assertEqual(result[1]["error_type"], "RuntimeError")
        self.assertEqual(result[2]["enrichment_status"], "invalid_video_id")
        self.assertEqual(len(made["ydl"].calls), 2)
        self.assertEqual(sleeps, [1.5, 1.5])
        self.assertTrue(made["options"]["skip_download"])
        self.assertTrue(made["options"]["simulate"])
        self.assertEqual(made["options"]["fragment_retries"], 0)
        self.assertTrue(all(download is False for _, download in made["ydl"].calls))


if __name__ == "__main__":
    unittest.main()
