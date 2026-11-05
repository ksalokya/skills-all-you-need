---
name: product-validation
description: Use when the user wants to test whether an idea or product is worth building, using cheap experiments, demand signals, and clear pass/fail criteria.
---

# Product Validation

**Category:** Research & Product Strategy

Turn an idea into testable assumptions and run the cheapest tests first.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Idea description
- Target customer
- Resources available for testing
- Timeline

## Steps

1. List the key assumptions: problem exists, customer will pay, user can reach them, user can build it.
2. Rank assumptions by risk (how likely wrong) and impact (how bad if wrong).
3. Design a cheap experiment for the riskiest ones: landing page with sign-up, pre-sales, concierge MVP, fake-door test, interviews.
4. Set pass/fail thresholds before running (for example "5% sign-up rate from 500 visitors").
5. After results, recommend: build, pivot, or stop.

## Output

Deliver these sections, in this order:

- **Assumption map**
- **Experiment plan (test, metric, threshold, cost, duration)**
- **Results log template**
- **Decision recommendation**

## Quality checks

Before you hand over the work, confirm:

- [ ] Thresholds are set before testing
- [ ] Tests measure behavior (sign-ups, payments), not just opinions
- [ ] Riskiest assumption is tested first
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
