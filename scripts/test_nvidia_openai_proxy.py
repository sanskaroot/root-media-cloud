import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODULE = ROOT / "scripts" / "nvidia_openai_proxy.py"
spec = importlib.util.spec_from_file_location("nvidia_openai_proxy", MODULE)
proxy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(proxy)


class NvidiaProxyOfflineTests(unittest.TestCase):
    def test_classifies_provider_statuses(self):
        self.assertEqual(proxy.classify_status(429), "rate_limit")
        self.assertEqual(proxy.classify_status(402), "insufficient_credits")
        self.assertEqual(proxy.classify_status(401), "authentication_or_entitlement")
        self.assertEqual(proxy.classify_status(200), "success")

    def test_extracts_safe_error_fields(self):
        body = json.dumps({"error": {
            "code": "rate_limit_exceeded",
            "type": "rate_limit_error",
            "message": "Limit exceeded; retry after 30s"
        }}).encode()
        self.assertEqual(
            proxy.error_fields(body),
            ("rate_limit_exceeded", "rate_limit_error", "Limit exceeded; retry after 30s")
        )

    def test_redacts_api_key_and_bearer(self):
        secret = "nvapi-THIS_IS_A_FAKE_SECRET_123456"
        body = json.dumps({"error": {"message": f"Bearer abcdefgh {secret} denied"}}).encode()
        _, _, message = proxy.error_fields(body, secret)
        self.assertNotIn(secret, message)
        self.assertNotIn("abcdefgh", message)
        self.assertIn("[REDACTED]", message)

    def test_only_allowlisted_rate_headers_are_exposed(self):
        class Headers(dict):
            pass
        got = proxy.safe_rate_headers(Headers({
            "Retry-After": "30",
            "X-RateLimit-Remaining-Requests": "4",
            "Authorization": "Bearer do-not-show",
            "Set-Cookie": "secret=value",
        }))
        self.assertEqual(got, {
            "retry-after": "30",
            "x-ratelimit-remaining-requests": "4",
        })

    def test_request_and_token_budgets_are_bounded_in_source(self):
        source = MODULE.read_text(encoding="utf-8")
        self.assertIn('NVIDIA_MAX_REQUESTS_PER_RUN', source)
        self.assertIn('NVIDIA_MAX_OUTPUT_TOKENS_PER_REQUEST', source)
        self.assertIn('STATS["requests_total"] >= MAX_REQUESTS', source)
        self.assertIn('if STATS["blocked"]:', source)
        self.assertIn('STATS["blocked"] = True', source)
        self.assertEqual(source.count("urlopen("), 1)


if __name__ == "__main__":
    unittest.main()
