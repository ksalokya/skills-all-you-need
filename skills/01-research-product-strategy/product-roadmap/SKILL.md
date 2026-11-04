---
name: product-roadmap
description: Use when the user wants a product roadmap, release plan, or prioritized list of features tied to goals and timelines.
---

# Product Roadmap Planner

**Category:** Research & Product Strategy

Turn goals and feature ideas into a prioritized, time-boxed roadmap.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Product goals or OKRs
- Feature backlog or ideas
- Team capacity
- Key dates

## Steps

1. Restate 2-4 outcome goals the roadmap must move.
2. List candidate features and link each to a goal.
3. Prioritize with RICE (Reach, Impact, Confidence, Effort) or a similar method.
4. Group into Now / Next / Later (or quarters), respecting capacity and dependencies.
5. Mark risks, dependencies, and what is explicitly not being done.

## Output

Deliver these sections, in this order:

- **Goals**
- **Prioritization table with scores**
- **Roadmap (Now / Next / Later)**
- **Dependencies and risks**
- **Out of scope list**

## Quality checks

Before you hand over the work, confirm:

- [ ] Every item links to a goal
- [ ] Capacity is not exceeded
- [ ] Scoring is visible and consistent
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
