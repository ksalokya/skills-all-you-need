---
name: bug-detection
description: Use when the user wants code, logs, or behavior analyzed to find hidden bugs, race conditions, memory leaks, or likely failure points.
---

# Bug Detection

**Category:** Code Quality & Security

Find bugs before users do by reading code and signals carefully.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Code or system
- Logs, errors, or metrics
- Symptoms if any

## Steps

1. Scan for common bug patterns: off-by-one, null handling, unchecked errors, resource leaks, race conditions, wrong time zones, float math on money.
2. Read logs and error trackers for repeated or rising errors.
3. Check boundaries between components: assumptions about data shape, retries, timeouts.
4. Write a short reproduction for each suspected bug.
5. Rank by user impact and likelihood.

## Output

Deliver these sections, in this order:

- **Bug list (location, description, how to reproduce, impact, suggested fix)**
- **Evidence for each**

## Quality checks

Before you hand over the work, confirm:

- [ ] Each bug has a reproduction or clear evidence
- [ ] No speculative bugs listed as confirmed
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
