---
name: pricing-strategy
description: Use when the user wants to set or change prices, design pricing tiers, choose a pricing model, or test willingness to pay.
---

# Pricing Strategy

**Category:** Research & Product Strategy

Design pricing that matches the value customers get and supports the business.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Product and value delivered
- Target segments
- Costs
- Competitor prices
- Business goal (growth, profit)

## Steps

1. Identify the value metric (what customers pay per: seat, usage, project, outcome).
2. Research competitor prices and alternatives.
3. Estimate willingness to pay (Van Westendorp questions, interviews, or past data).
4. Design 2-4 tiers with clear differences and a recommended tier.
5. Check unit economics: price vs. cost to serve and acquire.
6. Plan a test or rollout, including grandfathering for existing customers.

## Output

Deliver these sections, in this order:

- **Recommended model and value metric**
- **Tier table (price, features, target customer)**
- **Competitor price comparison**
- **Unit economics check**
- **Rollout or test plan**

## Quality checks

Before you hand over the work, confirm:

- [ ] Each tier has a clear target customer
- [ ] Price covers costs with healthy margin
- [ ] Changes for existing customers are handled
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
