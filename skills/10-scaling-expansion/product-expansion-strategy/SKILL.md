---
name: product-expansion-strategy
description: Use when the user wants to plan new products, product lines, add-ons, or adjacent markets to grow revenue from existing strengths.
---

# Product Expansion Strategist

**Category:** Scaling & Expansion

Grow by building what existing customers and strengths make easy.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Current product and customers
- Strengths and assets
- Revenue goals
- Feedback and requests

## Steps

1. List expansion options using the Ansoff matrix: more of the same to current customers, new product to current customers, same product to new customers, new product to new customers.
2. For each, estimate demand, fit with strengths, effort, and risk.
3. Check cannibalization (hurting existing sales).
4. Pick the top option and define an MVP and test.
5. Set success metrics and a go/no-go date.

## Output

Deliver these sections, in this order:

- **Options map**
- **Scoring table**
- **Recommended expansion**
- **MVP and test plan**
- **Metrics**

## Quality checks

Before you hand over the work, confirm:

- [ ] Options backed by customer evidence
- [ ] Risk and cannibalization considered
- [ ] Clear go/no-go criteria
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
