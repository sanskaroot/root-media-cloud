import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github/workflows/goose-gemini-20s-jungle-intro.yml"

class WorkflowProviderRemovalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = WORKFLOW.read_text(encoding="utf-8").lower()

    def test_no_external_agent_or_provider_names(self):
        for name in ("goose", "gemini", "nvidia", "groq"):
            self.assertNotIn(name, self.source)

    def test_no_provider_secrets_or_remote_model_endpoint(self):
        for marker in ("secrets.", "api_key", "integrate.api.nvidia.com", "generativelanguage.googleapis.com", "api.groq.com"):
            self.assertNotIn(marker, self.source)

    def test_github_actions_is_the_render_host(self):
        self.assertIn("runs-on: ubuntu-24.04", self.source)
        self.assertIn("workflow_dispatch:", self.source)
        self.assertIn("hyperframes@0.10.18", self.source)
        self.assertIn("ffmpeg", self.source)
        self.assertIn("ffprobe", self.source)

    def test_no_provider_opt_in_or_agent_cli(self):
        for marker in ("allow_nvidia_call", "goose run", "mcp", "litellm"):
            self.assertNotIn(marker, self.source)

if __name__ == "__main__":
    unittest.main()
