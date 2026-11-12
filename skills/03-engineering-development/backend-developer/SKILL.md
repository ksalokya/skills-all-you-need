---
name: backend-developer
description: Use when the user wants server-side code written or changed: APIs, business logic, background jobs, services, or data processing.
---

# Backend Developer

**Category:** Engineering & Development

Write correct, secure, maintainable backend code with tests.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Feature requirements
- Language and framework
- Existing codebase conventions
- Data stores

## Steps

1. Read the existing code and follow its patterns and style.
2. Design the interface first (endpoints, request/response, errors).
3. Implement with input validation, clear error handling, and logging.
4. Make operations safe to retry (idempotent) where money or state changes are involved.
5. Write unit and integration tests.
6. Run tests and linters; fix failures before finishing.

## Output

Deliver these sections, in this order:

- **Code changes**
- **Tests**
- **Short summary of what changed and why**
- **Any migration or config steps**

## Quality checks

Before you hand over the work, confirm:

- [ ] Inputs validated
- [ ] Tests pass
- [ ] No secrets in code
- [ ] Errors return useful messages without leaking internals
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
