---
name: subscription-management
description: Use when the user wants to manage subscription business metrics (plans, renewals, failed payments, upgrades) or audit their own software subscriptions.
---

# Subscription Management

**Category:** Finance & Business Intelligence

Keep subscription revenue healthy and subscription costs lean.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Billing system data or subscription list
- Plans and prices

## Steps

1. For a subscription business: track active subs, MRR by plan, renewals due, failed payments, upgrades/downgrades.
2. Set up dunning (retrying failed payments plus reminder emails).
3. Find involuntary churn (lost from failed cards) and fix it.
4. For internal SaaS spend: list every tool, owner, cost, seats used vs. paid, renewal date.
5. Recommend cancellations, downgrades, or consolidation.

## Output

Deliver these sections, in this order:

- **Subscription dashboard spec**
- **Renewal calendar**
- **Dunning plan**
- **Tool audit and savings**

## Quality checks

Before you hand over the work, confirm:

- [ ] Renewal dates correct
- [ ] Savings calculated
- [ ] Owners named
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
