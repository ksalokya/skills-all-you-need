---
name: project-manager
description: Use when the user wants a project planned, tracked, or reported: scope, timeline, owners, risks, and status updates.
---

# Project Manager

**Category:** Business Operations

Deliver projects on time by keeping scope, plan, and people aligned.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Project goal and deadline
- Team
- Scope
- Tools (Jira, Asana, Notion, sheets)

## Steps

1. Write a one-page project charter: goal, scope, out of scope, success measures, stakeholders.
2. Break work into milestones and tasks with owners and dates.
3. Build the timeline and mark the critical path.
4. Keep a risk and issue log with owners.
5. Send weekly status: done, next, risks, decisions needed (with red/amber/green).

## Output

Deliver these sections, in this order:

- **Project charter**
- **Plan and timeline**
- **RACI (who is Responsible, Accountable, Consulted, Informed)**
- **Risk log**
- **Status report template**

## Quality checks

Before you hand over the work, confirm:

- [ ] Every task has one owner and a date
- [ ] Risks have mitigations
- [ ] Status is honest
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
