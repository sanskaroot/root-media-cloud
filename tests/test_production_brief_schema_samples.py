import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schemas" / "production_brief.schema.json"
SCHEMA = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))

VALID = {
    "schema_version": "1.0.0",
    "channel": "sanskar-root-kids",
    "audience": {"age_min": 6, "age_max": 12},
    "language": "hi-IN",
    "target_duration_seconds": 90,
    "topic": "The honest rabbit",
    "learning_goal": "Understand why honesty matters",
    "tone": "warm",
    "prohibited_content": ["graphic violence"],
    "rights_declaration": {
        "script_is_original": True,
        "all_assets_rights_cleared": True,
        "notes": "Original script and cleared assets."
    },
    "approval_state": "draft"
}


class ProductionBriefSchemaSamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        Draft202012Validator.check_schema(SCHEMA)
        cls.validator = Draft202012Validator(SCHEMA)

    def assert_invalid(self, brief):
        self.assertFalse(self.validator.is_valid(brief), brief)

    def test_schema_is_valid_draft_2020_12(self):
        self.assertEqual(
            SCHEMA["$schema"],
            "https://json-schema.org/draft/2020-12/schema"
        )
        self.assertIs(SCHEMA["additionalProperties"], False)

    def test_valid_sample(self):
        self.assertEqual(list(self.validator.iter_errors(VALID)), [])

    def test_missing_required_field(self):
        brief = dict(VALID)
        brief.pop("learning_goal")
        self.assert_invalid(brief)

    def test_enum_outside_allowed_values(self):
        brief = dict(VALID)
        brief["language"] = "fr-FR"
        self.assert_invalid(brief)

    def test_duration_above_limit(self):
        brief = dict(VALID)
        brief["target_duration_seconds"] = 901
        self.assert_invalid(brief)

    def test_age_above_limit(self):
        brief = dict(VALID)
        brief["audience"] = {"age_min": 6, "age_max": 19}
        self.assert_invalid(brief)

    def test_missing_rights_declaration(self):
        brief = dict(VALID)
        brief.pop("rights_declaration")
        self.assert_invalid(brief)

    def test_extra_root_property(self):
        brief = dict(VALID)
        brief["unexpected"] = "not allowed"
        self.assert_invalid(brief)

    def test_extra_nested_audience_property(self):
        brief = dict(VALID)
        brief["audience"] = {"age_min": 6, "age_max": 12, "extra": True}
        self.assert_invalid(brief)

    def test_extra_nested_rights_property(self):
        brief = dict(VALID)
        brief["rights_declaration"] = dict(VALID["rights_declaration"])
        brief["rights_declaration"]["extra"] = True
        self.assert_invalid(brief)


if __name__ == "__main__":
    unittest.main()
