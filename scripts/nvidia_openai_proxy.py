#!/usr/bin/env python3
"""Loopback-only, no-retry OpenAI-compatible NVIDIA NIM proxy with safe quota telemetry."""
from __future__ import annotations

import json
import os
import re
import threading
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

UPSTREAM = "https://integrate.api.nvidia.com/v1/chat/completions"
MODEL = "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning"
MAX_REQUESTS = int(os.environ.get("NVIDIA_MAX_REQUESTS_PER_RUN", "6"))
MAX_OUTPUT_TOKENS = int(os.environ.get("NVIDIA_MAX_OUTPUT_TOKENS_PER_REQUEST", "2048"))
UPSTREAM_TIMEOUT = int(os.environ.get("NVIDIA_UPSTREAM_TIMEOUT_SECONDS", "75"))
LOCK = threading.Lock()
STATS = {
    "provider": "NVIDIA NIM",
    "model": MODEL,
    "requests_total": 0,
    "requests_success": 0,
    "requests_failed": 0,
    "http_status_counts": {},
    "http_429_count": 0,
    "http_402_count": 0,
    "usage_total_tokens": 0,
    "usage_reported": False,
    "last_upstream_status": None,
    "last_error_category": None,
    "last_error_code": None,
    "last_error_type": None,
    "last_error_message": None,
    "retry_after": None,
    "rate_limit_headers": {},
    "budget_exhausted": False,
    "blocked": False,
    "local_rejected_count": 0,
}
RATE_HEADER_RE = re.compile(r"^(?:x-ratelimit-(?:limit|remaining|reset)-(?:requests|tokens)|ratelimit-(?:limit|remaining|reset)|retry-after)$", re.I)


def safe_text(value: object, api_key: str = "") -> str | None:
    if value is None:
        return None
    value = str(value)
    if api_key:
        value = value.replace(api_key, "[REDACTED]")
    value = re.sub(r"(?i)bearer\s+[A-Za-z0-9._~+/-]+=*", "Bearer [REDACTED]", value)
    value = re.sub(r"nvapi-[A-Za-z0-9_-]{8,}", "[REDACTED]", value)
    value = re.sub(r"[\r\n\t]+", " ", value)
    value = re.sub(r"[\x00-\x1f\x7f]", "", value)
    return value[:240]


def safe_rate_headers(headers) -> dict[str, str]:
    result = {}
    for name, value in headers.items():
        if RATE_HEADER_RE.match(name.strip()):
            result[name.lower()] = safe_text(value) or ""
    return result


def error_fields(body: bytes, api_key: str = "") -> tuple[str | None, str | None, str | None]:
    try:
        parsed = json.loads(body.decode("utf-8", errors="replace"))
    except (TypeError, ValueError):
        return None, None, "provider_error"
    err = parsed.get("error", parsed) if isinstance(parsed, dict) else {}
    if not isinstance(err, dict):
        return None, None, "provider_error"
    code = safe_text(err.get("code"))
    err_type = safe_text(err.get("type"))
    message = safe_text(err.get("message"), api_key)
    return code, err_type, message


def classify_status(status: int) -> str:
    if status == 429:
        return "rate_limit"
    if status == 402:
        return "insufficient_credits"
    if status in (401, 403):
        return "authentication_or_entitlement"
    if status in (408, 504):
        return "upstream_timeout"
    if status >= 500:
        return "provider_server_error"
    if status >= 400:
        return "provider_request_error"
    return "success"


def snapshot() -> dict:
    with LOCK:
        return json.loads(json.dumps(STATS))


class Handler(BaseHTTPRequestHandler):
    server_version = "NvidiaQuotaProxy/1.0"

    def log_message(self, *_args):
        return

    def _send(self, status: int, body: bytes, content_type: str = "application/json"):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/health":
            self._send(200, b'{"ok":true}')
            return
        if self.path == "/__status":
            self._send(200, json.dumps(snapshot(), separators=(",", ":")).encode())
            return
        self._send(404, b'{"error":{"message":"not_found"}}')

    def do_POST(self):
        if self.path != "/v1/chat/completions":
            self._send(404, b'{"error":{"message":"not_found"}}')
            return
        expected = os.environ.get("LOCAL_GATEWAY_KEY", "")
        supplied = self.headers.get("Authorization", "")
        if not expected or supplied != "Bearer " + expected:
            self._send(401, b'{"error":{"message":"local_gateway_auth_failed"}}')
            return
        api_key = os.environ.get("NVIDIA_API_KEY", "")
        if not api_key:
            self._send(503, b'{"error":{"message":"provider_secret_missing"}}')
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self._send(400, b'{"error":{"message":"invalid_content_length"}}')
            return
        if length <= 0 or length > 2_000_000:
            self._send(413, b'{"error":{"message":"request_size_out_of_bounds"}}')
            return
        raw = self.rfile.read(length)
        try:
            payload = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, ValueError):
            self._send(400, b'{"error":{"message":"invalid_json"}}')
            return
        if not isinstance(payload, dict):
            self._send(400, b'{"error":{"message":"invalid_request"}}')
            return
        payload["model"] = MODEL
        try:
            requested_tokens = int(payload.get("max_tokens", MAX_OUTPUT_TOKENS))
        except (ValueError, TypeError):
            requested_tokens = MAX_OUTPUT_TOKENS
        payload["max_tokens"] = max(1, min(requested_tokens, MAX_OUTPUT_TOKENS))
        payload["stream"] = False
        with LOCK:
            if STATS["blocked"]:
                STATS["local_rejected_count"] += 1
                self._send(429, b'{"error":{"type":"local_guard","code":"provider_failure_latched","message":"provider calls stopped after first upstream failure"}}')
                return
            if STATS["requests_total"] >= MAX_REQUESTS:
                STATS["budget_exhausted"] = True
                STATS["local_rejected_count"] += 1
                self._send(429, b'{"error":{"type":"local_budget","code":"run_request_cap","message":"per-run request budget exhausted"}}')
                return
            STATS["requests_total"] += 1
        request = Request(
            UPSTREAM,
            data=json.dumps(payload, separators=(",", ":")).encode(),
            headers={"Authorization": "Bearer " + api_key, "Content-Type": "application/json", "Accept": "application/json"},
            method="POST",
        )
        try:
            with urlopen(request, timeout=UPSTREAM_TIMEOUT) as response:
                status = response.status
                response_body = response.read()
                headers = response.headers
        except HTTPError as exc:
            status = exc.code
            response_body = exc.read(65536)
            headers = exc.headers
        except (URLError, TimeoutError, OSError):
            with LOCK:
                STATS["requests_failed"] += 1
                STATS["last_upstream_status"] = None
                STATS["last_error_category"] = "upstream_network_error"
            self._send(502, b'{"error":{"type":"proxy","code":"upstream_network_error","message":"upstream connection failed"}}')
            return

        rate_headers = safe_rate_headers(headers)
        usage = 0
        try:
            decoded = json.loads(response_body.decode("utf-8", errors="replace"))
            usage_obj = decoded.get("usage") if isinstance(decoded, dict) else None
            if isinstance(usage_obj, dict) and usage_obj.get("total_tokens") is not None:
                usage = int(usage_obj["total_tokens"])
                usage_reported = True
            else:
                usage = 0
                usage_reported = False
        except (ValueError, TypeError):
            usage = 0
            usage_reported = False
        category = classify_status(status)
        code, err_type, message = (None, None, None)
        if status >= 400:
            code, err_type, message = error_fields(response_body, api_key)
        with LOCK:
            STATS["http_status_counts"][str(status)] = STATS["http_status_counts"].get(str(status), 0) + 1
            STATS["usage_total_tokens"] += max(0, usage)
            STATS["usage_reported"] = STATS["usage_reported"] or usage_reported
            STATS["last_upstream_status"] = status
            STATS["rate_limit_headers"] = rate_headers
            STATS["retry_after"] = rate_headers.get("retry-after")
            if status < 400:
                STATS["requests_success"] += 1
                STATS["last_error_category"] = None
                STATS["last_error_code"] = None
                STATS["last_error_type"] = None
                STATS["last_error_message"] = None
            else:
                STATS["requests_failed"] += 1
                STATS["blocked"] = True
                STATS["last_error_category"] = category
                STATS["last_error_code"] = code
                STATS["last_error_type"] = err_type
                STATS["last_error_message"] = message
                if status == 429:
                    STATS["http_429_count"] += 1
                if status == 402:
                    STATS["http_402_count"] += 1
        content_type = headers.get("Content-Type", "application/json")
        self._send(status, response_body, content_type)


def main():
    if os.environ.get("NVIDIA_API_KEY", "") == "":
        raise SystemExit("NVIDIA_API_KEY missing")
    if os.environ.get("LOCAL_GATEWAY_KEY", "") == "":
        raise SystemExit("LOCAL_GATEWAY_KEY missing")
    server = ThreadingHTTPServer(("127.0.0.1", 4000), Handler)
    server.serve_forever()


if __name__ == "__main__":
    main()
