"""Consistency checks: workflows, agents, skills and the catalog must agree."""
import json
import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def frontmatter(path):
    m = re.match(r"---\n(.*?)\n---\n", path.read_text(), re.S)
    assert m, f"{path} has no frontmatter"
    return dict(re.findall(r"^(\w+): (.+)$", m.group(1), re.M))


class RepoTest(unittest.TestCase):
    def setUp(self):
        self.agents = {frontmatter(p)["name"]: p for p in (REPO / "agents").glob("*-agent.md")}
        self.skills = {frontmatter(p)["name"]: p for p in (REPO / "skills").glob("*/*/SKILL.md")}

    def test_names_match_files(self):
        for name, p in self.agents.items():
            self.assertEqual(name, p.stem)
        for name, p in self.skills.items():
            self.assertEqual(name, p.parent.name)
            self.assertLess(len(frontmatter(p)["description"]), 1024)

    def test_workflows_use_real_agents_and_skills(self):
        for wf in (REPO / "orchestration/workflows").glob("*.json"):
            data = json.loads(wf.read_text())
            ids = {s["id"] for s in data["steps"]}
            for s in data["steps"]:
                self.assertIn(s["agent"], self.agents, f"{wf.name}:{s['id']}")
                for sk in s.get("skills", []):
                    self.assertIn(sk, self.skills, f"{wf.name}:{s['id']}")
                for d in s.get("after", []) + s.get("on_fail", []):
                    self.assertIn(d, ids, f"{wf.name}:{s['id']}")

    def test_agents_reference_real_skills(self):
        for name, p in self.agents.items():
            for sk in re.findall(r"\.claude/skills/([a-z0-9-]+)/SKILL\.md", p.read_text()):
                self.assertIn(sk, self.skills, name)

    def test_catalog_matches_skills(self):
        cat = json.loads((REPO / "skills/catalog.json").read_text())
        listed = {s["slug"] for c in cat for s in c["skills"]}
        self.assertEqual(listed, set(self.skills))
        for c in cat:
            for s in c["skills"]:
                self.assertTrue((REPO / s["path"]).exists(), s["path"])

    def test_landing_page_is_up_to_date(self):
        html = (REPO / "docs/index.html").read_text()
        m = re.search(r"const CATALOG = (.*?);\nconst WORKFLOWS = (.*?);\n", html, re.S)
        self.assertTrue(m, "data block missing in docs/index.html")
        page_skills = {s["slug"] for c in json.loads(m.group(1)) for s in c["skills"]}
        page_wfs = {w["id"] for w in json.loads(m.group(2))}
        real_wfs = {p.stem for p in (REPO / "orchestration/workflows").glob("*.json")}
        msg = "docs/index.html is out of date: run python3 scripts/build_site.py"
        self.assertEqual(page_skills, set(self.skills), msg)
        self.assertEqual(page_wfs, real_wfs, msg)

    def test_website_office_matches_dashboard(self):
        ui = (REPO / "orchestration/ui/index.html").read_text()
        start, end = "/* ======================= isometric 3D office", "/* ======================= data, panels, events"
        code = ui[ui.index(start):ui.index(end)].rstrip()
        self.assertIn(code, (REPO / "docs/office.html").read_text(),
                      "docs/office.html is out of date: run python3 scripts/build_site.py")


if __name__ == "__main__":
    unittest.main()
