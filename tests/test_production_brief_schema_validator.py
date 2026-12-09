import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".github" / "scripts" / "validate_production_brief_schema.py"
SPEC = importlib.util.spec_from_file_location("production_brief_validator", SCRIPT)
validator = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(validator)

SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "additionalProperties": False,
    "required": sorted(validator.REQUIRED),
    "properties": {
        "schema_version": {"type": "string", "const": "1.0.0"},
        "channel": {"type": "string", "enum": ["sanskar-root-kids", "suraj-singh-gyaan"]},
        "audience": {"type": "object", "additionalProperties": False},
        "language": {"type": "string", "enum": ["hi-IN", "en-IN"]},
        "target_duration_seconds": {"type": "integer"},
        "topic": {"type": "string"},
        "learning_goal": {"type": "string"},
        "tone": {"type": "string"},
        "prohibited_content": {"type": "array"},
        "rights_declaration": {"type": "object", "additionalProperties": False},
        "approval_state": {"type": "string"},
    },
}

class ProductionBriefValidatorTests(unittest.TestCase):
    def test_accepts_minimal_valid_schema(self):
        self.assertTrue(validator.validate(json.dumps(SCHEMA)))

    def test_rejects_extra_root_properties(self):
        invalid = dict(SCHEMA)
        invalid["additionalProperties"] = True
        with self.assertRaises(ValueError):
            validator.validate(json.dumps(invalid))

    def test_rejects_missing_required_property(self):
        invalid = dict(SCHEMA)
        invalid["properties"] = dict(SCHEMA["properties"])
        invalid["properties"].pop("topic")
        with self.assertRaises(ValueError):
            validator.validate(json.dumps(invalid))

    def test_rejects_remote_refs(self):
        invalid = json.loads(json.dumps(SCHEMA))
        invalid["properties"]["topic"] = {"$ref": "https://example.invalid/schema.json"}
        with self.assertRaises(ValueError):
            validator.validate(json.dumps(invalid))

    def test_rejects_credential_like_content(self):
        with self.assertRaises(ValueError):
            validator.validate(json.dumps(SCHEMA) + "\\nGROQ_API_KEY=not-real")

    def test_rejects_oversize(self):
        with self.assertRaises(ValueError):
            validator.validate(b" " * (validator.MAX_BYTES + 1))

if __name__ == "__main__":
    unittest.main()
