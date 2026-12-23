"""Tests for the skill check scripts against a local fake of OSV.dev, Google DNS and a website."""
import json
import os
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

SK = Path(__file__).resolve().parents[1] / "skills"
SCRIPTS = {
    "deps": (SK / "04-code-quality-security/dependency-vulnerability-scanner/scripts/check_deps.py", "scan"),
    "email-dns": (SK / "05-marketing-growth/email-marketing/scripts/check_email_dns.py", "check"),
    "page": (SK / "05-marketing-growth/seo-specialist/scripts/check_site.py", "page"),
    "links": (SK / "05-marketing-growth/seo-specialist/scripts/check_site.py", "links"),
}


def argv(cmd, *rest):
    script, sub = SCRIPTS[cmd]
    return [sys.executable, str(script), "--json", sub, *rest]

GOOD_PAGE = """<!doctype html><html lang="en"><head>
<title>Billbird: invoicing for freelancers in India</title>
<meta name="description" content="Send GST-ready invoices in a minute, get paid by UPI or card, and see who owes you what at a glance.">
<meta name="viewport" content="width=device-width"><link rel="canonical" href="/">
<meta property="og:title" content="Billbird"><meta property="og:description" content="Invoices">
<meta property="og:image" content="/og.png"></head><body><h1>Invoices that get paid</h1>
<img src="a.png" alt="screenshot"><a href="/ok">ok</a><a href="/missing">broken</a></body></html>"""
BAD_PAGE = """<html><head><title>Hi</title><meta name="robots" content="noindex"></head>
<body><h1>a</h1><h1>b</h1><img src="x.png"></body></html>"""


class Fake(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body, ctype="application/json", headers=None):
        body = body if isinstance(body, bytes) else (body if isinstance(body, str) else json.dumps(body)).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        for k, v in (headers or {}).items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/osv/v1/querybatch":
            res = [{"vulns": [{"id": "GHSA-35jh-r3h4-6jhm"}, {"id": "CVE-2021-23337"}]}
                   if q["package"]["name"] == "lodash" and q["version"] == "4.17.20" else {}
                   for q in body["queries"]]
            return self.send(200, {"results": res})
        self.send(404, {})

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        q = dict(urllib.parse.parse_qsl(u.query))
        if u.path == "/dns":
            records = {
                ("good.test", "MX"): [{"type": 15, "data": "10 mx.good.test."}],
                ("good.test", "TXT"): [{"type": 16, "data": "\"v=spf1 include:_spf.google.com -all\""}],
                ("_dmarc.good.test", "TXT"): [{"type": 16, "data": "v=DMARC1; p=quarantine"}],
                ("s1._domainkey.good.test", "TXT"): [{"type": 16, "data": "v=DKIM1; k=rsa; p=MIIB"}],
                ("bad.test", "TXT"): [{"type": 16, "data": "v=spf1 +all"}, {"type": 16, "data": "v=spf1 -all"}],
            }
            return self.send(200, {"Status": 0, "Answer": records.get((q["name"], q["type"]), [])})
        if u.path == "/good":
            return self.send(200, GOOD_PAGE, "text/html", {
                "Strict-Transport-Security": "max-age=31536000", "Content-Security-Policy": "frame-ancestors 'none'",
                "X-Content-Type-Options": "nosniff", "Referrer-Policy": "strict-origin"})
        if u.path == "/bad":
            return self.send(200, BAD_PAGE, "text/html", {"Server": "Apache/2.4.1"})
        if u.path == "/ok":
            return self.send(200, "ok", "text/plain")
        self.send(404, "not found", "text/plain")


class VerifyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = HTTPServer(("127.0.0.1", 0), Fake)
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{cls.srv.server_port}"
        cls.env = {**os.environ, "VERIFY_OSV_URL": cls.base + "/osv", "VERIFY_DOH_URL": cls.base + "/dns", "AOS_ROOT": "/nonexistent"}

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def run_tool(self, *args):
        r = subprocess.run(argv(*args), capture_output=True,
                           text=True, env=self.env)
        self.assertIn(r.returncode, (0, 1), r.stderr)
        res = {}
        for rep in json.loads(r.stdout):
            for i in rep["results"]:
                res[i["check"]] = i
        return r.returncode, res

    def test_deps_from_lockfiles_and_args(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / "requirements.txt").write_text("requests==2.31.0\nflask[async]==3.0.0  # web\n")
            (Path(d) / "package-lock.json").write_text(json.dumps({"packages": {
                "": {}, "node_modules/lodash": {"version": "4.17.20"}, "node_modules/react": {"version": "18.2.0"}}}))
            code, res = self.run_tool("deps", f"{d}/requirements.txt", f"{d}/package-lock.json")
        self.assertEqual(code, 1)
        self.assertEqual(res["lodash@4.17.20"]["status"], "FAIL")
        self.assertIn("CVE-2021-23337", res["lodash@4.17.20"]["detail"])
        code, res = self.run_tool("deps", "PyPI:requests@2.31.0")
        self.assertEqual((code, res["all packages"]["status"]), (0, "PASS"))

    def test_email_dns(self):
        code, res = self.run_tool("email-dns", "good.test", "--dkim-selector", "s1")
        self.assertEqual(code, 0)
        for k in ["MX (receives mail)", "SPF", "DMARC", "DKIM (s1)"]:
            self.assertEqual(res[k]["status"], "PASS", k)
        code, res = self.run_tool("email-dns", "bad.test")
        self.assertEqual(code, 1)
        self.assertIn("more than one", res["SPF"]["detail"])
        self.assertEqual(res["DMARC"]["status"], "FAIL")

    def test_page_seo_and_security(self):
        code, res = self.run_tool("page", self.base + "/good")
        warns = [k for k, v in res.items() if v["status"] != "PASS"]
        self.assertIn("HTTPS", warns)  # the fake server is plain http
        for k in ["title (30-60 chars)", "meta description (70-160)", "one H1", "indexable", "HSTS",
                  "clickjacking protection", "social preview (Open Graph)"]:
            self.assertEqual(res[k]["status"], "PASS", k)
        code, res = self.run_tool("page", self.base + "/bad")
        self.assertEqual(res["indexable"]["status"], "FAIL")
        self.assertEqual(res["one H1"]["status"], "WARN")
        self.assertEqual(res["server version exposed"]["status"], "WARN")

    def test_links_in_page_and_file(self):
        code, res = self.run_tool("links", self.base + "/good")
        self.assertEqual(code, 1)
        self.assertIn("/missing", res["HTTP 404"]["detail"])
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
            f.write(f"See [ok]({self.base}/ok).\n")
        code, res = self.run_tool("links", f.name)
        self.assertEqual((code, res["all links"]["status"]), (0, "PASS"))


    def test_unreachable_source_is_unknown_not_guessed(self):
        env = {**self.env, "VERIFY_DOH_URL": "http://127.0.0.1:9/none"}
        r = subprocess.run(argv("email-dns", "good.test"), capture_output=True, text=True, env=env)
        item = json.loads(r.stdout)[0]["results"][0]
        self.assertEqual(item["status"], "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
