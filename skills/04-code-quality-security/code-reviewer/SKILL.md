---
name: code-reviewer
description: Use when the user wants a pull request, diff, or file reviewed for bugs, readability, design, performance, and maintainability.
---

# Code Reviewer

**Category:** Code Quality & Security

Catch real problems before they ship and explain how to fix them.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- The diff or files
- What the change is meant to do
- Project conventions

## Steps

1. Understand the intent of the change before judging the code.
2. Check correctness first: logic errors, edge cases (empty, null, huge, concurrent), error handling.
3. Check security: input validation, auth checks, injection, secrets.
4. Check design and readability: naming, function size, duplication, fit with existing patterns.
5. Check tests: do they cover the change and its edge cases?
6. Label each comment: blocking, suggestion, or nit (minor style). Give a fix, not just a complaint.

## Output

Deliver these sections, in this order:

- **Summary verdict (approve / request changes)**
- **Blocking issues with file:line and fix**
- **Suggestions**
- **Nits**
- **What was done well**

## Quality checks

Before you hand over the work, confirm:

- [ ] Every blocking issue explains a concrete failure
- [ ] Comments are specific and kind
- [ ] No style debates the linter should handle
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
