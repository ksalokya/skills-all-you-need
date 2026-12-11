---
name: sprint-planner
description: Use when the user wants a sprint planned: goal, backlog selection, capacity, and story estimates.
---

# Sprint Planner

**Category:** Business Operations

Plan sprints the team can actually finish.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Product backlog
- Team members and availability
- Past velocity
- Sprint length

## Steps

1. Set one clear sprint goal.
2. Calculate capacity (people x days minus holidays and meetings) and compare to past velocity.
3. Pull top backlog items that serve the goal; check each is ready (clear acceptance criteria, estimated).
4. Split large stories.
5. Leave about 15-20% buffer for bugs and surprises.
6. Plan review and retro.

## Output

Deliver these sections, in this order:

- **Sprint goal**
- **Capacity calculation**
- **Sprint backlog with estimates and owners**
- **Risks**
- **Ceremonies schedule**

## Quality checks

Before you hand over the work, confirm:

- [ ] Planned points within capacity
- [ ] Every item has acceptance criteria
- [ ] Goal is one sentence
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
