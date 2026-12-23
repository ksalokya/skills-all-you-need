#!/usr/bin/env python3
"""Refresh the website in docs/.

- docs/index.html: the skill catalog and workflows embedded in the page
- docs/office.html: the animated office, copied from the dashboard
  (orchestration/ui/index.html) so the website shows exactly what users get

Run after changing skills, workflows or the dashboard office:
    python3 scripts/build_site.py
"""
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PAGE = REPO / "docs" / "index.html"
OFFICE_PAGE = REPO / "docs" / "office.html"
DASHBOARD = REPO / "orchestration" / "ui" / "index.html"
OFFICE_START = "/* ======================= isometric 3D office ======================= */"
OFFICE_END = "/* ======================= data, panels, events ======================= */"


def office_code():
    ui = DASHBOARD.read_text()
    return ui[ui.index(OFFICE_START):ui.index(OFFICE_END)].rstrip() + "\n"


def build_office():
    html = OFFICE_PAGE.read_text()
    new, n = re.subn(r"(/\* office:start[^\n]*\*/\n).*?(/\* office:end \*/)",
                     lambda m: m.group(1) + office_code() + m.group(2), html, flags=re.S)
    if n != 1:
        raise SystemExit("office markers not found in docs/office.html")
    OFFICE_PAGE.write_text(new)
KEEP = ("id", "agent", "after", "task", "approval", "on_fail")


def main():
    catalog = json.loads((REPO / "skills" / "catalog.json").read_text())
    workflows = []
    for f in sorted((REPO / "orchestration" / "workflows").glob("*.json")):
        wf = json.loads(f.read_text())
        wf["steps"] = [{k: s[k] for k in KEEP if k in s} for s in wf["steps"]]
        workflows.append({k: wf[k] for k in ("id", "title", "description", "steps")})
    data = ("const CATALOG = " + json.dumps(catalog, separators=(",", ":")) + ";\n"
            "const WORKFLOWS = " + json.dumps(workflows, separators=(",", ":")) + ";\n")
    html = PAGE.read_text()
    new, n = re.subn(r"(/\* data:start[^\n]*\*/\n).*?(/\* data:end \*/)",
                     lambda m: m.group(1) + data + m.group(2), html, flags=re.S)
    if n != 1:
        raise SystemExit("data markers not found in docs/index.html")
    skills = sum(len(c["skills"]) for c in catalog)
    for key, val in (("skills", skills), ("workflows", len(workflows)), ("areas", len(catalog))):
        new = re.sub(rf'(data-n="{key}">)\d+(<)', rf"\g<1>{val}\g<2>", new)
    PAGE.write_text(new)
    build_office()
    print(f"docs updated: {skills} skills, {len(catalog)} areas, {len(workflows)} workflows, office synced")


if __name__ == "__main__":
    main()
