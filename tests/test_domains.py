"""Tests for the RDAP domain checker against a fake Verisign + IANA bootstrap server."""
import json
import os
import subprocess
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "skills/02-product-creative-design/brand-name-generator/scripts/check_domains.py"
TAKEN = {"example.com", "billbird.net", "taken.in"}


class FakeRDAP(BaseHTTPRequestHandler):
    hits = []

    def log_message(self, *a):
        pass

    def _json(self, code, data):
        body = json.dumps(data).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/rdap+json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        FakeRDAP.hits.append(self.path)
        port = self.server.server_port
        if self.path == "/bootstrap.json":
            return self._json(200, {"services": [
                [["in"], [f"http://127.0.0.1:{port}/in-registry/"]],
                [["ai", "io"], [f"http://127.0.0.1:{port}/ai-registry/"]]]})
        domain = self.path.rsplit("/domain/", 1)[-1]
        if "/domain/" not in self.path:
            return self._json(404, {})
        if domain in TAKEN:
            return self._json(200, {
                "objectClassName": "domain", "ldhName": domain.upper(),
                "status": ["client transfer prohibited"],
                "events": [{"eventAction": "registration", "eventDate": "1995-08-14T04:00:00Z"},
                           {"eventAction": "expiration", "eventDate": "2027-08-13T04:00:00Z"}],
                "entities": [{"roles": ["registrar"], "vcardArray": ["vcard", [
                    ["version", {}, "text", "4.0"], ["fn", {}, "text", "Example Registrar, Inc."]]]}]})
        return self._json(404, {"errorCode": 404, "title": "Not Found"})


class DomainsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), FakeRDAP)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{cls.server.server_port}"
        cls.env = {**os.environ, "RDAP_VERISIGN_BASE": base,
                   "RDAP_BOOTSTRAP_URL": base + "/bootstrap.json", "AOS_ROOT": "/nonexistent"}

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def setUp(self):
        FakeRDAP.hits.clear()

    def run_tool(self, *args):
        r = subprocess.run([sys.executable, str(TOOL), *args, "--delay", "0"],
                           capture_output=True, text=True, env=self.env)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout

    def rows(self, *args):
        return {r["domain"]: r for r in json.loads(self.run_tool(*args, "--json"))}

    def test_com_and_net_go_to_verisign(self):
        rows = self.rows("example", "billbird", "--tlds", "com,net")
        self.assertIn("/com/v1/domain/example.com", FakeRDAP.hits)
        self.assertIn("/net/v1/domain/billbird.net", FakeRDAP.hits)
        self.assertEqual(rows["example.com"]["status"], "taken")
        self.assertEqual(rows["example.com"]["registrar"], "Example Registrar, Inc.")
        self.assertEqual(rows["example.com"]["created"], "1995-08-14")
        self.assertEqual(rows["billbird.com"]["status"], "not registered")
        self.assertEqual(rows["billbird.net"]["status"], "taken")

    def test_other_tlds_use_bootstrap(self):
        rows = self.rows("taken.in", "billbird.in", "billbird.ai")
        self.assertIn("/in-registry/domain/taken.in", FakeRDAP.hits)
        self.assertEqual(rows["taken.in"]["status"], "taken")
        self.assertEqual(rows["billbird.in"]["status"], "not registered")
        self.assertIn("premium or reserved", rows["billbird.ai"]["note"])

    def test_tld_without_rdap_is_unknown(self):
        rows = self.rows("billbird.xyzzy")
        self.assertEqual(rows["billbird.xyzzy"]["status"], "unknown")
        self.assertIn("no public RDAP", rows["billbird.xyzzy"]["note"])

    def test_variants_and_table_output(self):
        rows = self.rows("billbird", "--tlds", "com", "--variants")
        for d in ["billbird.com", "getbillbird.com", "billbirdapp.com", "billbirdhq.com"]:
            self.assertIn(d, rows)
        out = self.run_tool("example.com")
        self.assertIn("TAKEN", out)
        self.assertIn("Verisign", out)


if __name__ == "__main__":
    unittest.main()
