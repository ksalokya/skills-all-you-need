---
name: business-automation-architect
description: Use when the user wants an end-to-end view of which business processes to automate, with which tools or AI agents, and in what order.
---

# Business Automation Architect

**Category:** Scaling & Expansion

Design a roadmap that automates the right work in the right order.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Business processes and team
- Current tools
- Pain points
- Budget and skills

## Steps

1. Map core processes across sales, marketing, delivery, support, finance, and ops.
2. Score each process: time spent, frequency, error rate, and how rule-based it is.
3. Pick the automation approach for each: simple rules, no-code tools, scripts, or AI agents (with human approval for risky steps).
4. Design the integration architecture: systems of record, data flows, triggers.
5. Plan phases: quick wins first, then bigger projects.
6. Define owners, monitoring, and ROI tracking.

## Output

Deliver these sections, in this order:

- **Process inventory**
- **Automation scoring**
- **Target architecture**
- **Phased roadmap**
- **ROI estimates**
- **Governance and approval rules**

## Quality checks

Before you hand over the work, confirm:

- [ ] Quick wins identified
- [ ] Human approval on high-risk actions
- [ ] ROI shows the math
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
