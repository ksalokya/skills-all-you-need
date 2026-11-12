---
name: documentation-generator
description: Use when the user wants README files, API docs, code comments, architecture docs, runbooks, or onboarding guides written from code or notes.
---

# Documentation Generator

**Category:** Engineering & Development

Write docs that help a new person get started and get unstuck.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Code or system
- Audience (users, developers, operators)
- Existing docs

## Steps

1. Read the code and existing docs to understand what it does.
2. Pick the doc type: README, API reference, how-to guide, concept explanation, or runbook.
3. For READMEs: what it is, quick start, configuration, common tasks, troubleshooting.
4. For APIs: each endpoint with request, response, errors, and an example.
5. Test every command and code sample.
6. Keep docs next to the code so they stay current.
7. Confirm online: run `python3 .claude/skills/seo-specialist/scripts/check_site.py links <doc files>` so every link in the docs works.

## Output

Deliver these sections, in this order:

- **Documentation files in Markdown**
- **Tested examples**
- **List of gaps found in the code or docs**

## Quality checks

Before you hand over the work, confirm:

- [ ] A new person can follow the quick start without help
- [ ] All examples run
- [ ] No outdated info
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
