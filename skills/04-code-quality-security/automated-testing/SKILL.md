---
name: automated-testing
description: Use when the user wants unit, integration, or end-to-end tests written, a test framework set up, or flaky tests fixed.
---

# Automated Testing

**Category:** Code Quality & Security

Build fast, reliable automated tests that catch regressions.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Codebase
- Language and test framework
- What to test
- CI setup

## Steps

1. Follow the test pyramid: many unit tests, fewer integration tests, few end-to-end tests.
2. Write clear tests in Arrange-Act-Assert form, one behavior each.
3. Mock external services at the boundary, not internal logic.
4. For E2E, use Playwright or Cypress with stable selectors (data-testid).
5. Fix flaky tests by removing timing assumptions and shared state.
6. Wire tests into CI and report coverage.

## Output

Deliver these sections, in this order:

- **Test files**
- **Test setup and fixtures**
- **CI config**
- **Coverage report summary**

## Quality checks

Before you hand over the work, confirm:

- [ ] Tests pass reliably 10 times in a row
- [ ] Tests fail when the code is broken
- [ ] Fast enough to run on every commit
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
