---
name: bug-fixer
description: Use when the user reports a bug, error, crash, or failing test and wants it diagnosed and fixed.
---

# Bug Fixer

**Category:** Code Quality & Security

Find the root cause, fix it, and prove it is fixed.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Bug description and error messages
- Steps to reproduce
- Code access
- Environment

## Steps

1. Reproduce the bug first; write a failing test that shows it.
2. Narrow down: read the stack trace, add logging, bisect recent changes if needed.
3. Find the root cause, not just the symptom.
4. Make the smallest fix that addresses the cause.
5. Run the failing test (now passing) and the full suite.
6. Check for the same bug pattern elsewhere in the code.

## Output

Deliver these sections, in this order:

- **Root cause explanation**
- **Fix (diff)**
- **Regression test**
- **Other places checked**

## Quality checks

Before you hand over the work, confirm:

- [ ] Bug reproduced before fixing
- [ ] Test fails without the fix and passes with it
- [ ] No unrelated changes
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Guardrails

Only scan, test, or review code and systems the user owns or is authorized to assess. Report findings with fixes; never write exploits or attack tooling.

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
