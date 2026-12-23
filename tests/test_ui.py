"""Tests for the dashboard server (aos ui): token, live state, approvals, file access."""
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path

AOS = Path(__file__).resolve().parents[1] / "orchestration" / "bin" / "aos"


class UiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.env = {**os.environ, "AOS_ROOT": cls.tmp.name}
        cls.env.pop("CLAUDE_PROJECT_DIR", None)
        run = lambda *a: subprocess.run([sys.executable, str(AOS), *a], env=cls.env, capture_output=True, text=True)
        run("init")
        cls.run_id = run("run", "feature-build", "--goal", "Add dark mode").stdout.strip()
        art = Path(cls.tmp.name, "workspace/runs", cls.run_id, "deliverables/prd/prd.md")
        art.parent.mkdir(parents=True, exist_ok=True)
        art.write_text("# PRD\nDark mode for web.\n")
        run("handoff", "prd", "--run", cls.run_id, "--summary", "PRD ready", "--artifacts", str(art.relative_to(cls.tmp.name)))
        cls.proc = subprocess.Popen([sys.executable, "-u", str(AOS), "ui", "--no-open", "--port", "0"],
                                    env=cls.env, stdout=subprocess.PIPE, text=True)
        line = cls.proc.stdout.readline()
        cls.base = re.search(r"(http://127\.0\.0\.1:\d+)/", line).group(1)
        page = urllib.request.urlopen(cls.base + "/").read().decode()
        cls.token = re.search(r'const TOKEN = "([^"]+)"', page).group(1)

    @classmethod
    def tearDownClass(cls):
        cls.proc.terminate()
        cls.proc.wait(5)
        cls.tmp.cleanup()

    def call(self, path, body=None, token=True):
        req = urllib.request.Request(self.base + path, data=json.dumps(body).encode() if body is not None else None,
                                     method="POST" if body is not None else "GET",
                                     headers={"X-AOS-Token": self.token if token else "nope", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    def test_token_required(self):
        self.assertEqual(self.call("/api/state", token=False)[0], 403)
        self.assertEqual(self.call("/api/approve", {"run": self.run_id, "step": "prd"}, token=False)[0], 403)

    def test_state_shows_agents_runs_and_approvals(self):
        code, s = self.call("/api/state")
        self.assertEqual(code, 200)
        self.assertEqual(len(s["agents"]), 17)
        self.assertEqual(s["runs"][0]["id"], self.run_id)
        self.assertTrue(any(a["step"] == "prd" for a in s["approvals"]))
        prod = next(a for a in s["agents"] if a["name"] == "product-agent")
        self.assertEqual(prod["state"], "waiting")
        self.assertIn("steps", s["active"][0])
        self.assertTrue(s["runs"][0]["folder"].startswith("workspace/projects/"))
        self.assertTrue(all("done" in a for a in s["agents"]))

    def test_files_limited_to_workspace(self):
        code, f = self.call(f"/api/file?path=workspace/runs/{self.run_id}/deliverables/prd/prd.md")
        self.assertEqual(code, 200)
        self.assertIn("Dark mode", f["text"])
        self.assertEqual(self.call("/api/file?path=../../etc/passwd")[0], 404)
        self.assertEqual(self.call("/api/file?path=workspace/../../secret")[0], 404)

    def test_y_pause_and_resume_from_dashboard(self):
        code, r = self.call("/api/pause", {"reason": "quota"})
        self.assertEqual(code, 200, r)
        self.assertEqual(self.call("/api/state")[1]["paused"]["reason"], "quota")
        code, r = self.call("/api/resume", {})
        self.assertEqual(code, 200, r)
        self.assertIsNone(self.call("/api/state")[1]["paused"])

    def test_zz_reject_needs_reason_then_approve_moves_on(self):
        code, r = self.call("/api/reject", {"run": self.run_id, "step": "prd", "reason": ""})
        self.assertEqual(code, 400)
        code, r = self.call("/api/approve", {"run": self.run_id, "step": "prd", "note": "ok"})
        self.assertEqual(code, 200, r)
        time.sleep(0.1)
        _, run = self.call(f"/api/run?id={self.run_id}")
        self.assertEqual({s["id"]: s["status"] for s in run["steps"]}["prd"], "done")
        code, r = self.call("/api/approve", {"run": self.run_id, "step": "prd"})
        self.assertEqual(code, 409)
        self.assertIn("not waiting for approval", r["message"])


if __name__ == "__main__":
    unittest.main()
