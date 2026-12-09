import ast,unittest
from pathlib import Path
SOURCE=Path(".github/scripts/groq_credential_proxy.py").read_text()
TREE=ast.parse(SOURCE)
class ProxyStaticTests(unittest.TestCase):
 def test_loopback_only(self): self.assertIn('HOST="127.0.0.1"',SOURCE)
 def test_fixed_upstream(self): self.assertIn('UPSTREAM="api.groq.com"',SOURCE); self.assertIn('UP_PATH="/openai/v1/chat/completions"',SOURCE)
 def test_dummy_auth_and_fixed_model(self): self.assertIn('DUMMY="root-media-cloud-goose-proxy-dummy-token-v1"',SOURCE); self.assertIn('obj.get("model")!=MODEL',SOURCE)
 def test_body_limit(self): self.assertIn('LIMIT=1000000',SOURCE)
 def test_no_request_logging(self): self.assertIn('def log_message(self,*a): pass',SOURCE)
 def test_secret_not_hardcoded(self): self.assertIn('os.environ.get("GROQ_API_KEY","")',SOURCE); self.assertNotIn('gsk_live_',SOURCE)
if __name__=="__main__": unittest.main()
