"""The browser-facing local HTTP service must reject foreign origins."""

import http.client
import json
import threading
import unittest
from http.server import ThreadingHTTPServer

from text_integrity.studio import StudioHandler


class StudioHttpTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), StudioHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def request(self, method, path, *, body=None, headers=None):
        connection = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=2)
        try:
            connection.request(method, path, body=body, headers=headers or {})
            response = connection.getresponse()
            response.read()
            return response.status
        finally:
            connection.close()

    def test_same_origin_ui_and_api_work(self):
        port = self.server.server_port
        self.assertEqual(self.request("GET", "/"), 200)
        self.assertEqual(self.request(
            "POST", "/api/inspect", body='{"text":"A"}',
            headers={"Origin": f"http://127.0.0.1:{port}", "Content-Type": "application/json"},
        ), 200)
        self.assertEqual(self.request(
            "POST", "/api/inspect", body='{"text":"A"}',
            headers={"Host": f"localhost:{port}", "Origin": f"http://localhost:{port}",
                     "Content-Type": "application/json"},
        ), 200)

    def test_foreign_host_is_rejected_on_get_and_post(self):
        port = self.server.server_port
        self.assertEqual(self.request("GET", "/", headers={"Host": "attacker.example"}), 403)
        self.assertEqual(self.request(
            "POST", "/api/inspect", body='{"text":"A"}',
            headers={"Host": "attacker.example", "Origin": f"http://127.0.0.1:{port}",
                     "Content-Type": "application/json"},
        ), 403)

    def test_foreign_or_missing_origin_is_rejected(self):
        self.assertEqual(self.request(
            "POST", "/api/inspect", body='{"text":"A"}',
            headers={"Origin": "https://attacker.example", "Content-Type": "application/json"},
        ), 403)
        self.assertEqual(self.request(
            "POST", "/api/inspect", body='{"text":"A"}',
            headers={"Content-Type": "application/json"},
        ), 403)

    def test_simple_cross_site_media_type_is_rejected(self):
        port = self.server.server_port
        self.assertEqual(self.request(
            "POST", "/api/inspect", body='{"text":"A"}',
            headers={"Origin": f"http://127.0.0.1:{port}", "Content-Type": "text/plain"},
        ), 415)

    def test_non_object_json_returns_client_error_without_stopping_server(self):
        port = self.server.server_port
        headers = {"Origin": f"http://127.0.0.1:{port}", "Content-Type": "application/json"}
        for body in ("[]", "null", '"text"'):
            with self.subTest(body=body):
                self.assertEqual(self.request("POST", "/api/inspect", body=body, headers=headers), 400)
        self.assertEqual(self.request("POST", "/api/inspect", body='{"text":"A"}', headers=headers), 200)

    def test_nested_integrity_exclusion_returns_client_error_without_stopping_server(self):
        port = self.server.server_port
        headers = {"Origin": f"http://127.0.0.1:{port}", "Content-Type": "application/json"}
        self.assertEqual(self.request(
            "POST", "/api/integrity", body='{"text":"A claim.","exclusions":[[]]}', headers=headers,
        ), 400)
        self.assertEqual(self.request(
            "POST", "/api/integrity", body='{"text":"A claim."}', headers=headers,
        ), 200)

    def test_repetitive_corpus_returns_client_error_without_stopping_server(self):
        port = self.server.server_port
        headers = {"Origin": f"http://127.0.0.1:{port}", "Content-Type": "application/json"}
        text = "word " * 1500
        body = json.dumps({"text": text, "comparison_sources": [{"name": "own.txt", "text": text}]})
        self.assertEqual(self.request("POST", "/api/integrity", body=body, headers=headers), 400)
        self.assertEqual(self.request(
            "POST", "/api/integrity", body='{"text":"A claim."}', headers=headers,
        ), 200)

    def test_non_text_audit_statement_returns_client_error_without_stopping_server(self):
        port = self.server.server_port
        headers = {"Origin": f"http://127.0.0.1:{port}", "Content-Type": "application/json"}
        payload = {"text": "A claim.",
                   "report": {"findings": [], "disclaimer": "Local integrity diagnostics", "metrics": {}},
                   "decisions": {}, "transparency_statement": []}
        self.assertEqual(self.request(
            "POST", "/api/integrity/audit", body=json.dumps(payload), headers=headers,
        ), 400)
        payload["transparency_statement"] = "The author verified the facts."
        self.assertEqual(self.request(
            "POST", "/api/integrity/audit", body=json.dumps(payload), headers=headers,
        ), 200)

    def test_negative_content_length_does_not_read_unbounded_data(self):
        port = self.server.server_port
        self.assertEqual(self.request(
            "POST", "/api/inspect",
            headers={"Origin": f"http://127.0.0.1:{port}", "Content-Type": "application/json",
                     "Content-Length": "-1"},
        ), 400)


if __name__ == "__main__":
    unittest.main()
