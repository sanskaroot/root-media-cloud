import json
import tempfile
import unittest
from pathlib import Path
from tools.asset_library import validate, search

BASE = {
    "asset_id": "a1", "filename": "scene.png",
    "release_url": "https://github.com/sanskaroot/root-media-cloud/releases/download/v1/scene.png",
    "source_batch": "batch1", "source_video": "video1",
    "model": "stabilityai/sd-turbo", "status": "needs_review", "tags": ["cyber", "bank"]
}

class AssetLibraryTests(unittest.TestCase):
    def library(self, assets=None):
        assets = [dict(BASE)] if assets is None else assets
        return {"schema_version": "1.0.0", "asset_count": len(assets), "assets": assets}

    def test_valid_library(self):
        self.assertEqual(validate(self.library()), [])

    def test_duplicate_id_fails(self):
        self.assertTrue(any("duplicate asset_id" in e for e in validate(self.library([dict(BASE), dict(BASE)]))))

    def test_count_mismatch_fails(self):
        data = self.library()
        data["asset_count"] = 99
        self.assertTrue(any("asset_count mismatch" in e for e in validate(data)))

    def test_bad_url_fails(self):
        asset = dict(BASE, release_url="http://example.com/scene.png")
        self.assertTrue(any("HTTPS GitHub Release URL" in e for e in validate(self.library([asset]))))

    def test_missing_field_fails(self):
        asset = dict(BASE)
        del asset["model"]
        self.assertTrue(any("missing required fields" in e for e in validate(self.library([asset]))))

    def test_unsupported_status_fails(self):
        asset = dict(BASE, status="published")
        self.assertTrue(any("status is unsupported" in e for e in validate(self.library([asset]))))

    def test_search_requires_all_tags_and_is_sorted(self):
        a = dict(BASE, asset_id="b2", tags=["cyber", "bank"])
        b = dict(BASE, asset_id="a1", tags=["cyber", "bank", "india"])
        c = dict(BASE, asset_id="c3", tags=["cyber"])
        results = search(self.library([a, b, c]), tags=["cyber", "bank"])
        self.assertEqual([item["asset_id"] for item in results], ["a1", "b2"])

if __name__ == "__main__":
    unittest.main()
