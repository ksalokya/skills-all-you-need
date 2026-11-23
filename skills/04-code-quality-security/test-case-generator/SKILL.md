---
name: test-case-generator
description: Use when the user wants test cases, test plans, or acceptance criteria written for a feature, story, or API.
---

# QA & Test Case Generator

**Category:** Code Quality & Security

Write test cases that cover the happy path, edge cases, and failure cases.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Feature spec or user story
- Acceptance criteria
- Platforms

## Steps

1. List what must work (happy paths) from the spec.
2. Add edge cases: boundaries, empty and max values, special characters, time zones, concurrency.
3. Add negative cases: invalid input, no permission, network failure, timeouts.
4. Write each case: ID, title, preconditions, steps, expected result, priority.
5. Mark which cases should be automated.

## Output

Deliver these sections, in this order:

- **Test plan summary**
- **Test case table**
- **Automation candidates**
- **Traceability to requirements**

## Quality checks

Before you hand over the work, confirm:

- [ ] Each requirement has at least one test
- [ ] Expected results are specific
- [ ] Negative cases included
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
