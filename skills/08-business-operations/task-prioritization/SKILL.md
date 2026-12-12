---
name: task-prioritization
description: Use when the user has too many tasks and wants them ranked, scheduled, or cut down.
---

# Task Prioritization

**Category:** Business Operations

Decide what to do now, what to schedule, and what to drop.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Task list
- Goals
- Deadlines
- Available time

## Steps

1. List all tasks with deadline, effort, and the goal they support.
2. Sort with the Eisenhower matrix (urgent vs. important) or impact vs. effort.
3. Pick the top 3 for today or this week.
4. Schedule, delegate, or delete the rest.
5. Block calendar time for deep work.

## Output

Deliver these sections, in this order:

- **Prioritized list**
- **Do / Schedule / Delegate / Delete groups**
- **Weekly plan**

## Quality checks

Before you hand over the work, confirm:

- [ ] Top items link to goals
- [ ] Plan fits the available time
- [ ] Something is dropped, not everything kept
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
