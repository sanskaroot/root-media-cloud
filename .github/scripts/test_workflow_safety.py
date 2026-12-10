import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github/workflows/goose-gemini-20s-jungle-intro.yml"


class WorkflowQuotaSafetyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = WORKFLOW.read_text(encoding="utf-8")

    def test_provider_opt_in_defaults_false(self):
        self.assertIn("allow_nvidia_call:", self.source)
        self.assertIn("default: false", self.source)

    def test_issue_event_cannot_start_provider_job(self):
        start = self.source.index("  goose-render:")
        end = self.source.index("    runs-on:", start)
        job = self.source[start:end]
        self.assertIn("github.event_name == 'workflow_dispatch'", job)
        self.assertIn("inputs.allow_nvidia_call == true", job)

    def test_nvidia_only_provider_and_no_extra_smoke_call(self):
        self.assertIn("secrets.NVIDIA_API_KEY", self.source)
        self.assertNotIn("secrets.GEMINI_API_KEY", self.source)
        self.assertIn("No extra provider smoke request", self.source)
        self.assertIn("nvidia/nemotron-3-nano-omni-30b-a3b-reasoning", self.source)

    def test_provider_request_and_turn_budgets_are_bounded(self):
        self.assertIn("NVIDIA_MAX_REQUESTS_PER_RUN=6", self.source)
        self.assertIn("NVIDIA_MAX_OUTPUT_TOKENS_PER_REQUEST=2048", self.source)
        self.assertIn('"--max-turns","4"', self.source)
        self.assertIn('"--max-tool-repetitions","1"', self.source)

    def test_dummy_gateway_key_is_ephemeral(self):
        self.assertIn('secrets.token_urlsafe(32)', self.source)
        self.assertNotIn("sk-root-media-cloud-jungle-goose-only", self.source)


if __name__ == "__main__":
    unittest.main()
