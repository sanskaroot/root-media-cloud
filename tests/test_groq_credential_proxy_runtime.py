import importlib.util
import json
import os
import socket
import threading
import urllib.error
import urllib.request
import unittest
from pathlib import Path
from unittest.mock import patch
from http.server import ThreadingHTTPServer as RealThreadingHTTPServer

MODULE_PATH = Path(".github/scripts/groq_credential_proxy.py")
SPEC = importlib.util.spec_from_file_location("groq_proxy_runtime_under_test", MODULE_PATH)

class FakeResponse:
    def __init__(self, status=200, content_type="application/json", chunks=None):
        self.status = status
        self._content_type = content_type
        self._chunks = list(chunks if chunks is not None else [b'{"ok":true}'])
    def getheader(self, name, default=None):
        return self._content_type if name.lower() == "content-type" else default
    def read(self, amount=-1):
        raise AssertionError("proxy should use incremental read1 for streaming")
    def read1(self, amount=-1):
        return self._chunks.pop(0) if self._chunks else b""

class FakeHTTPSConnection:
    calls = []
    response = FakeResponse()
    def __init__(self, host, timeout=None):
        self.host = host
        self.timeout = timeout
    def request(self, method, path, body=None, headers=None):
        type(self).calls.append((self.host, self.timeout, method, path, body, dict(headers or {})))
    def getresponse(self):
        return type(self).response
    def close(self):
        pass

# Import the production handler without opening its fixed-port listener.
with patch.dict(os.environ, {"GROQ_API_KEY": "gsk_test_runtime"}):
    with patch("http.server.ThreadingHTTPServer") as server_factory:
        server_factory.return_value.serve_forever.return_value = None
        MODULE = SPEC.loader.load_module()

class ProxyRuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = RealThreadingHTTPServer(("127.0.0.1", 0), MODULE.H)
        cls.server.daemon_threads = True
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = "http://127.0.0.1:%d" % cls.server.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def setUp(self):
        FakeHTTPSConnection.calls = []
        FakeHTTPSConnection.response = FakeResponse()
        self.connection_patch = patch.object(MODULE, "HTTPSConnection", FakeHTTPSConnection)
        self.connection_patch.start()

    def tearDown(self):
        self.connection_patch.stop()

    def post(self, path="/v1/chat/completions", token=MODULE.DUMMY, body=None):
        payload = body if body is not None else {"model": MODULE.MODEL, "messages": [{"role": "user", "content": "synthetic test"}]}
        request = urllib.request.Request(
            self.base + path,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"},
            method="POST",
        )
        try:
            return urllib.request.urlopen(request, timeout=3)
        except urllib.error.HTTPError as error:
            return error

    def test_health_endpoint_is_healthy_without_upstream(self):
        with urllib.request.urlopen(self.base + "/healthz", timeout=3) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(response.read(), b"ok")
        self.assertEqual(FakeHTTPSConnection.calls, [])

    def test_rejects_wrong_dummy_token_before_upstream(self):
        response = self.post(token="wrong-token")
        self.assertEqual(response.code, 401)
        self.assertEqual(FakeHTTPSConnection.calls, [])

    def test_rejects_unapproved_path(self):
        response = self.post(path="/v1/other")
        self.assertEqual(response.code, 400)
        self.assertEqual(FakeHTTPSConnection.calls, [])

    def test_rejects_unapproved_model(self):
        response = self.post(body={"model": "other-model", "messages": []})
        self.assertEqual(response.code, 400)
        self.assertEqual(FakeHTTPSConnection.calls, [])

    def test_forwards_only_fixed_upstream_and_replaces_auth(self):
        FakeHTTPSConnection.response = FakeResponse(chunks=[b'{"choices":[]}'])
        response = self.post()
        self.assertEqual(response.status, 200)
        self.assertEqual(response.read(), b'{"choices":[]}')
        self.assertEqual(len(FakeHTTPSConnection.calls), 1)
        host, timeout, method, path, raw, headers = FakeHTTPSConnection.calls[0]
        self.assertEqual(host, "api.groq.com")
        self.assertEqual(method, "POST")
        self.assertEqual(path, "/openai/v1/chat/completions")
        self.assertEqual(headers["Authorization"], "Bearer gsk_test_runtime")
        self.assertEqual(json.loads(raw)["model"], MODULE.MODEL)
        self.assertEqual(headers["Accept"], "application/json")

    def test_strips_reasoning_content_but_preserves_message_and_tool_fields(self):
        payload = {
            "model": MODULE.MODEL,
            "messages": [{
                "role": "assistant",
                "content": "synthetic answer",
                "reasoning_content": "synthetic hidden reasoning",
                "tool_calls": [{"id": "call_test", "type": "function", "function": {"name": "read_context_file", "arguments": "{}"}}],
            }],
            "temperature": 0.2,
        }
        response = self.post(body=payload)
        self.assertEqual(response.status, 200)
        forwarded = json.loads(FakeHTTPSConnection.calls[0][4])
        message = forwarded["messages"][0]
        self.assertNotIn("reasoning_content", message)
        self.assertEqual(message["role"], "assistant")
        self.assertEqual(message["content"], "synthetic answer")
        self.assertEqual(message["tool_calls"], payload["messages"][0]["tool_calls"])
        self.assertEqual(forwarded["temperature"], 0.2)
    def test_streaming_response_is_forwarded_as_sse(self):
        FakeHTTPSConnection.response = FakeResponse(
            content_type="text/event-stream",
            chunks=[b"data: delta\n\n", b"data: [DONE]\n\n"],
        )
        response = self.post(body={"model": MODULE.MODEL, "messages": [], "stream": True})
        body = response.read()
        self.assertEqual(response.status, 200)
        self.assertIn(b"data: [DONE]", body)
        self.assertEqual(FakeHTTPSConnection.calls[0][5]["Accept"], "text/event-stream")
        self.assertEqual(response.headers.get("Content-Type"), "text/event-stream")

    def test_oversized_request_is_rejected_before_upstream(self):
        with socket.create_connection(("127.0.0.1", self.server.server_address[1]), timeout=3) as client:
            client.sendall(
                ("POST /v1/chat/completions HTTP/1.1\r\n"
                 "Host: localhost\r\n"
                 "Authorization: Bearer " + MODULE.DUMMY + "\r\n"
                 "Content-Type: application/json\r\n"
                 "Content-Length: " + str(MODULE.LIMIT + 1) + "\r\n"
                 "Connection: close\r\n\r\n").encode("ascii")
            )
            response = client.recv(4096)
        self.assertIn(b"413", response.split(b"\r\n", 1)[0])
        self.assertEqual(FakeHTTPSConnection.calls, [])

if __name__ == "__main__":
    unittest.main()
