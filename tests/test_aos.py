"""End-to-end tests for the aos engine. Run: python3 -m unittest discover tests"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

AOS = Path(__file__).resolve().parents[1] / "orchestration" / "bin" / "aos"


class AosTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.env = {**os.environ, "AOS_ROOT": str(self.root)}
        self.env.pop("CLAUDE_PROJECT_DIR", None)
        self.aos("init")

    def tearDown(self):
        self.tmp.cleanup()

    def aos(self, *args, ok=True, stdin=None):
        r = subprocess.run([sys.executable, str(AOS), *args], env=self.env, cwd=self.root,
                           capture_output=True, text=True, input=stdin)
        if ok and r.returncode != 0:
            self.fail(f"aos {' '.join(args)} failed: {r.stderr}")
        return r

    def run_json(self, run):
        return json.loads(self.aos("status", run, "--json").stdout)

    def status_of(self, run, step):
        return {s["id"]: s["status"] for s in self.run_json(run)["steps"]}[step]

    def deliver(self, run, step, name="out.md", status="done", text="did the work"):
        d = self.root / "workspace" / "runs" / run / "deliverables" / step
        d.mkdir(parents=True, exist_ok=True)
        (d / name).write_text(f"# {step}\n{text}\n")
        art = f"workspace/runs/{run}/deliverables/{step}/{name}"
        return self.aos("handoff", step, "--run", run, "--artifacts", art,
                        "--summary", text, "--status", status)

    def test_all_workflows_load(self):
        out = self.aos("workflows").stdout
        for wf in ["product-launch", "feature-build", "bug-fix", "marketing-campaign",
                   "sales-outreach", "feedback-loop", "monthly-review", "voice-agent-launch"]:
            self.assertIn(wf, out)

    def test_handoff_context_flows_to_next_agent(self):
        run = self.aos("run", "bug-fix", "--goal", "login fails").stdout.strip()
        self.aos("start", "triage", "--run", run)
        self.deliver(run, "triage", text="Root cause is in auth/session.py line 40")
        ctx = self.aos("context", "--run", run, "--step", "fix").stdout
        self.assertIn("Root cause is in auth/session.py line 40", ctx)
        self.assertIn("YOUR ASSIGNMENT", ctx)
        self.assertIn("SHARED MEMORY", ctx)

    def test_parallel_steps_and_rework_loop(self):
        run = self.aos("run", "feature-build", "--goal", "dark mode").stdout.strip()
        self.deliver(run, "prd")
        self.assertEqual(self.status_of(run, "prd"), "needs_approval")
        self.aos("approve", "prd", "--run", run)
        self.deliver(run, "design")
        self.deliver(run, "tickets")
        nxt = json.loads(self.aos("next", "--run", run, "--json").stdout)
        self.assertEqual({s["step"] for s in nxt["ready"]}, {"build-backend", "build-frontend"})
        self.deliver(run, "build-backend")
        self.deliver(run, "build-frontend")
        self.aos("start", "review", "--run", run)
        out = self.deliver(run, "review", status="fail", text="SQL injection in search").stdout
        self.assertIn("rework sent to", out)
        self.assertEqual(self.status_of(run, "build-backend"), "pending")
        ctx = self.aos("context", "--run", run, "--step", "build-backend").stdout
        self.assertIn("REWORK REQUESTED", ctx)
        self.assertIn("SQL injection in search", ctx)

    def test_approval_before_gates_and_grants_permission(self):
        run = self.aos("run", "bug-fix", "--goal", "x").stdout.strip()
        for s in ["triage", "fix", "review", "qa"]:
            self.deliver(run, s)
        self.assertEqual(self.status_of(run, "release"), "needs_approval")
        hook_in = json.dumps({"tool_name": "Bash",
                              "tool_input": {"command": "kubectl apply -f deploy.yaml"}})
        blocked = self.aos("hook", "guard", ok=False, stdin=hook_in)
        self.assertEqual(blocked.returncode, 2)
        self.assertIn("deploy", blocked.stderr)
        self.aos("approve", "release", "--run", run)
        self.assertEqual(self.status_of(run, "release"), "pending")
        allowed = self.aos("hook", "guard", stdin=hook_in)
        self.assertEqual(allowed.returncode, 0)

    def test_guard_allows_normal_work_and_blocks_mcp_send(self):
        safe = json.dumps({"tool_name": "Bash", "tool_input": {"command": "git push -u origin feat/login"}})
        self.assertEqual(self.aos("hook", "guard", stdin=safe).returncode, 0)
        send = json.dumps({"tool_name": "mcp__gmail__send_email", "tool_input": {"to": "a@b.c"}})
        self.assertEqual(self.aos("hook", "guard", ok=False, stdin=send).returncode, 2)
        self.aos("grant", "outreach", "--reason", "test")
        self.assertEqual(self.aos("hook", "guard", stdin=send).returncode, 0)

    def test_guard_voice_calls_and_clones_need_approval(self):
        def hook(tool):
            inp = json.dumps({"tool_name": tool, "tool_input": {}})
            return self.aos("hook", "guard", ok=False, stdin=inp).returncode
        self.assertEqual(hook("mcp__elevenlabs__list_voices"), 0)
        self.assertEqual(hook("mcp__elevenlabs__text_to_speech"), 2)
        self.aos("grant", "paid", "--reason", "approved a 2,000-character voiceover")
        self.assertEqual(hook("mcp__elevenlabs__text_to_speech"), 0)
        self.assertEqual(hook("mcp__elevenlabs__make_outbound_call"), 2)
        self.assertEqual(hook("mcp__elevenlabs__voice_clone"), 2)
        self.aos("grant", "voice-clone", "--reason", "founder recorded consent")
        self.assertEqual(hook("mcp__elevenlabs__voice_clone"), 0)

    def test_reject_after_sends_back_for_rework(self):
        run = self.aos("run", "feature-build", "--goal", "x").stdout.strip()
        self.deliver(run, "prd")
        self.aos("reject", "prd", "--run", run, "--reason", "missing mobile scope")
        self.assertEqual(self.status_of(run, "prd"), "pending")
        ctx = self.aos("context", "--run", run, "--step", "prd").stdout
        self.assertIn("missing mobile scope", ctx)

    def test_loop_limit_escalates(self):
        run = self.aos("run", "bug-fix", "--goal", "x").stdout.strip()
        self.deliver(run, "triage")
        for _ in range(3):
            self.aos("start", "fix", "--run", run)
            self.deliver(run, "fix")
            self.aos("start", "review", "--run", run)
            self.deliver(run, "review", status="fail", text="still broken")
        self.assertEqual(self.status_of(run, "review"), "failed")
        self.assertEqual(self.run_json(run)["status"], "blocked")

    def test_memory_decisions_kb_and_triggers(self):
        self.aos("remember", "product", "Pricing is 499 INR per month")
        did = self.aos("decide", "Use Postgres", "--why", "team knows it").stdout.strip()
        self.assertEqual(did, "D-001")
        self.assertEqual(self.aos("decide", "Use Next.js").stdout.strip(), "D-002")
        ctx = self.aos("context").stdout
        self.assertIn("Pricing is 499 INR per month", ctx)
        self.assertIn("Use Postgres", ctx)
        f = self.root / "notes.md"
        f.write_text("Customers love the export button\n")
        self.aos("kb", "add", "notes.md", "--type", "feedback", "--title", "Call notes")
        self.assertIn("export button", self.aos("kb", "search", "export").stdout)
        self.aos("trigger", "bug.reported", "--detail", "checkout 500 error")
        runs = self.aos("status", "--all").stdout
        self.assertIn("Fix bug: checkout 500 error", runs)

    def test_project_main_folder(self):
        run = self.aos("run", "bug-fix", "--goal", "Checkout fails on UPI", "--project", "Billbird").stdout.strip()
        pdir = self.root / "workspace/projects/billbird"
        self.assertTrue(pdir.is_dir())
        ctx = self.aos("context", "--run", run, "--step", "triage").stdout
        self.assertIn("workspace/projects/billbird/triage/", ctx)
        d = pdir / "triage"
        d.mkdir(parents=True, exist_ok=True)
        (d / "triage.md").write_text("root cause found")
        self.aos("handoff", "triage", "--run", run, "--artifacts", "workspace/projects/billbird/triage/triage.md",
                 "--summary", "Root cause is the UPI callback")
        self.assertIn("Root cause is the UPI callback", (d / "HANDOFF.md").read_text())
        readme = (pdir / "README.md").read_text()
        self.assertIn("| ✓ | `triage/` | engineering-lead-agent | [triage.md](triage/triage.md) |", readme)
        self.assertIn("|   | `fix/` |", readme)
        run2 = self.aos("run", "feature-build", "--goal", "Add dark mode", "--project", "billbird").stdout.strip()
        self.assertIn("Add dark mode", (pdir / "README.md").read_text())
        self.assertIn("Checkout fails on UPI", (pdir / "README.md").read_text())

    def test_pause_for_quota_and_resume(self):
        run = self.aos("run", "bug-fix", "--goal", "x").stdout.strip()
        self.aos("start", "triage", "--run", run)
        out = self.aos("pause", "--reason", "Claude usage limit", "--until", "2h").stdout
        self.assertIn("resumes at", out)
        self.assertEqual(self.status_of(run, "triage"), "pending")
        ctx = self.aos("context", "--run", run, "--step", "triage").stdout
        self.assertIn("Continue from the files already saved", ctx)
        self.assertIn("PAUSED", self.aos("next", "--run", run).stdout)
        self.assertEqual(json.loads(self.aos("next", "--run", run, "--json").stdout)["status"], "paused")
        self.assertIn("PAUSED", self.aos("hook", "session-start").stdout)
        self.aos("resume")
        nxt = json.loads(self.aos("next", "--run", run, "--json").stdout)
        self.assertEqual([s["step"] for s in nxt["ready"]], ["triage"])

    def test_pause_ends_by_itself_after_until(self):
        self.aos("run", "bug-fix", "--goal", "x")
        p = self.root / "workspace" / "paused.json"
        p.write_text(json.dumps({"reason": "quota", "since": "2026-01-01T00:00:00Z", "until": "2026-01-01T01:00:00Z"}))
        self.assertNotIn("PAUSED", self.aos("next").stdout)
        self.assertFalse(p.exists())
        self.assertIn("RESUMED", (self.root / "workspace" / "activity.log").read_text())

    def test_full_product_launch_completes(self):
        run = self.aos("run", "product-launch", "--goal", "Launch an invoicing app").stdout.strip()
        for _ in range(40):
            nxt = json.loads(self.aos("next", "--run", run, "--json").stdout)
            if nxt["status"] == "done":
                break
            for w in nxt["waiting_for_approval"]:
                self.aos("approve", w["step"], "--run", run)
            for s in nxt["ready"]:
                self.deliver(run, s["step"])
        self.assertEqual(self.run_json(run)["status"], "done")
        self.assertIn("prd", (self.root / "workspace/knowledge/INDEX.md").read_text())


if __name__ == "__main__":
    unittest.main()
