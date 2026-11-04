---
name: market-sizing
description: Use when the user needs TAM, SAM, and SOM estimates, or wants to know how big an opportunity is for a pitch deck or business plan.
---

# Market Sizing

**Category:** Research & Product Strategy

Estimate market size with transparent, checkable math.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Product and pricing
- Target customer and geography
- Available data

## Steps

1. Use both top-down (industry reports) and bottom-up (number of customers x price x frequency) methods.
2. Define TAM (everyone who could use it), SAM (who you can actually reach), SOM (what you can realistically win in 3-5 years).
3. Write every assumption with its source.
4. Compare the two methods; explain big gaps.
5. Run a simple sensitivity check (low, base, high).

## Output

Deliver these sections, in this order:

- **Summary of TAM/SAM/SOM**
- **Bottom-up calculation table**
- **Top-down cross-check**
- **Assumptions with sources**
- **Sensitivity range**

## Quality checks

Before you hand over the work, confirm:

- [ ] Math is shown step by step and adds up
- [ ] Bottom-up and top-down are both present
- [ ] SOM is realistic for the team's size
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
