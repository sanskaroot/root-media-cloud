import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github/workflows/goose-gemini-20s-jungle-intro.yml"


class WorkflowQuotaSafetyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = WORKFLOW.read_text(encoding="utf-8")

    def test_provider_opt_in_defaults_false(self):
        self.assertIn("allow_gemini_call:", self.source)
        self.assertIn("default: false", self.source)

    def test_issue_event_cannot_start_provider_job(self):
        import re
        match = re.search(r"(?ms)^  goose-render:\n(.*?)(?=^  [a-z][a-z0-9_-]*:\s*$|\Z)", self.source)
        self.assertIsNotNone(match)
        job = match.group(1)
        self.assertIn("github.event_name == 'workflow_dispatch'", job)
        self.assertIn("inputs.allow_gemini_call == true", job)

    def test_no_standalone_gemini_smoke_call(self):
        self.assertNotIn("Verify Gemini native function calling", self.source)
        self.assertIn("No standalone Gemini smoke-test call", self.source)

    def test_provider_retries_disabled_and_turns_bounded(self):
        self.assertIn("num_retries: 0", self.source)
        self.assertIn('"--max-turns","3"', self.source)
        self.assertIn('"--max-tool-repetitions","1"', self.source)

    def test_dummy_gateway_key_is_ephemeral(self):
        self.assertIn('secrets.token_urlsafe(32)', self.source)
        self.assertNotIn("sk-root-media-cloud-jungle-goose-only", self.source)


if __name__ == "__main__":
    unittest.main()
