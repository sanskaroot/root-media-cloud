import unittest
from tools.youtube_audit.export_public_inventory import normalize_entries

class InventoryNormalizationTests(unittest.TestCase):
    def test_deduplicates_and_preserves_public_fields(self):
        entries = [
            {"id": "abc123", "title": "First", "view_count": 42, "duration": 60},
            {"id": "abc123", "title": "Duplicate"},
            {"id": "xyz789", "title": "Second"},
            {"title": "No ID"},
        ]
        rows, duplicates = normalize_entries(entries)
        self.assertEqual(len(rows), 2)
        self.assertEqual(duplicates, 1)
        self.assertEqual(rows[0]["video_id"], "abc123")
        self.assertEqual(rows[0]["view_count"], 42)
        self.assertTrue(rows[1]["url"].endswith("xyz789"))

if __name__ == "__main__":
    unittest.main()
