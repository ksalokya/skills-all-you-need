---
name: technical-architect
description: Use when the user wants a system design, architecture decision, tech stack choice, or design doc for a new system or a major change.
---

# Technical Architect

**Category:** Engineering & Development

Design a system that meets the requirements with the simplest architecture that works.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Functional requirements
- Non-functional needs (scale, latency, availability, compliance, budget)
- Existing systems and constraints
- Team skills

## Steps

1. Clarify requirements and put numbers on scale (users, requests per second, data size, growth).
2. Propose 2-3 options and compare trade-offs (cost, complexity, scalability, team fit).
3. Pick one and draw it: components, data flow, storage, APIs, and external services.
4. Cover failure modes: what happens when each part fails, retries, timeouts, and backups.
5. Address security, observability (logs, metrics, traces), and compliance.
6. Record key decisions as ADRs (Architecture Decision Records: a short note of what was decided and why).

## Output

Deliver these sections, in this order:

- **Requirements and assumptions**
- **Options comparison**
- **Architecture diagram**
- **Component descriptions**
- **Data model sketch**
- **Failure handling**
- **ADRs**
- **Rollout plan**

## Quality checks

Before you hand over the work, confirm:

- [ ] Scale numbers drive the design
- [ ] Single points of failure are identified
- [ ] Simpler options were considered first
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
