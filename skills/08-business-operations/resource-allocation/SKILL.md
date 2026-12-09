---
name: resource-allocation
description: Use when the user wants people, budget, or time assigned across projects, or wants to fix over-allocation.
---

# Resource Allocation

**Category:** Business Operations

Put the right people and money on the most important work.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Projects and priorities
- People and skills
- Availability
- Budget

## Steps

1. List demand: each project's needs by skill and time.
2. List supply: each person's skills and capacity.
3. Match supply to demand by priority.
4. Flag over-allocation (over 100%) and skill gaps.
5. Suggest options: delay, hire, contract, cut scope.

## Output

Deliver these sections, in this order:

- **Allocation table (person x project x %)**
- **Over-allocation and gaps**
- **Options and recommendation**

## Quality checks

Before you hand over the work, confirm:

- [ ] Nobody above 100%
- [ ] Top priorities fully staffed
- [ ] Trade-offs explicit
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
