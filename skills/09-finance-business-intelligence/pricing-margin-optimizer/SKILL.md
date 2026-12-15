---
name: pricing-margin-optimizer
description: Use when the user wants to improve margins through pricing, discount policy, or cost changes.
---

# Pricing & Margin Optimizer

**Category:** Finance & Business Intelligence

Raise margins without losing good customers.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Prices and discounts
- Cost per unit or service
- Sales volume
- Competitor prices

## Steps

1. Calculate current margin per product and the real price after discounts.
2. Find margin leaks: heavy discounting, underpriced add-ons, costly customers.
3. Model price changes: impact on margin and the break-even volume loss.
4. Suggest discount rules and approval limits.
5. Plan a careful rollout and measure results.

## Output

Deliver these sections, in this order:

- **Margin analysis**
- **Leak list**
- **Price change scenarios**
- **Discount policy**
- **Rollout plan**

## Quality checks

Before you hand over the work, confirm:

- [ ] Break-even math shown
- [ ] Customer impact considered
- [ ] Model inputs are sourced
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Guardrails

Provide analysis to support decisions, not financial, tax, or investment advice. Show all math and data sources.

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
