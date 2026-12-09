import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas" / "asset_manifest.schema.json").read_text(encoding="utf-8"))

VALID = {
    "schema_version": "1.0.0",
    "manifest_id": "demo-assets-v1",
    "channel": "sanskar-root-kids",
    "assets": [{
        "asset_id": "rabbit-character",
        "version": "1.0.0",
        "asset_type": "vector",
        "title": "Synthetic rabbit character",
        "description": "Synthetic sample metadata only.",
        "tags": ["character", "sample"],
        "source_type": "synthetic_generated",
        "source_reference": "sample.synthetic.rabbit",
        "creator_or_rights_owner": "Sanskaroot demo",
        "license_basis": "Synthetic test fixture; no external rights claimed",
        "rights_status": "verified",
        "is_original_or_derived": "synthetic",
        "content_sha256": "a" * 64,
        "location_ref": "assetref.demo.rabbit.v1",
        "character_consistency_key": "rabbit.character.v1",
        "style_consistency_key": "panchatantra-inspired.original.v1",
        "approval_state": "approved",
        "rights_notes": "Fictional test metadata; no media file is included."
    }],
    "review_state": "approved"
}


class AssetManifestSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        Draft202012Validator.check_schema(SCHEMA)
        cls.validator = Draft202012Validator(SCHEMA)

    def test_valid_synthetic_manifest(self):
        self.assertEqual(list(self.validator.iter_errors(VALID)), [])

    def test_missing_required_manifest_id(self):
        sample = json.loads(json.dumps(VALID))
        del sample["manifest_id"]
        self.assertTrue(list(self.validator.iter_errors(sample)))

    def test_invalid_channel(self):
        sample = json.loads(json.dumps(VALID))
        sample["channel"] = "unknown-channel"
        self.assertTrue(list(self.validator.iter_errors(sample)))

    def test_invalid_asset_type(self):
        sample = json.loads(json.dumps(VALID))
        sample["assets"][0]["asset_type"] = "executable"
        self.assertTrue(list(self.validator.iter_errors(sample)))

    def test_invalid_sha256(self):
        sample = json.loads(json.dumps(VALID))
        sample["assets"][0]["content_sha256"] = "not-a-hash"
        self.assertTrue(list(self.validator.iter_errors(sample)))

    def test_missing_rights_basis(self):
        sample = json.loads(json.dumps(VALID))
        del sample["assets"][0]["license_basis"]
        self.assertTrue(list(self.validator.iter_errors(sample)))

    def test_unknown_root_property(self):
        sample = json.loads(json.dumps(VALID))
        sample["public_url"] = "https://example.invalid/private-asset"
        self.assertTrue(list(self.validator.iter_errors(sample)))

    def test_unknown_nested_property(self):
        sample = json.loads(json.dumps(VALID))
        sample["assets"][0]["filesystem_path"] = "/home/runner/secret"
        self.assertTrue(list(self.validator.iter_errors(sample)))

    def test_location_ref_rejects_url(self):
        sample = json.loads(json.dumps(VALID))
        sample["assets"][0]["location_ref"] = "https://example.com/file.mp4"
        self.assertTrue(list(self.validator.iter_errors(sample)))

    def test_location_ref_rejects_path(self):
        sample = json.loads(json.dumps(VALID))
        sample["assets"][0]["location_ref"] = "../private/audio.wav"
        self.assertTrue(list(self.validator.iter_errors(sample)))

    def test_invalid_approval_state(self):
        sample = json.loads(json.dumps(VALID))
        sample["assets"][0]["approval_state"] = "published"
        self.assertTrue(list(self.validator.iter_errors(sample)))


if __name__ == "__main__":
    unittest.main()
