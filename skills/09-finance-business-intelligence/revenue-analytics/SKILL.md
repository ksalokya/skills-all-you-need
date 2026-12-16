---
name: revenue-analytics
description: Use when the user wants revenue analyzed: trends, sources, MRR/ARR, cohorts, or revenue by product, customer, or channel.
---

# Revenue Analytics

**Category:** Finance & Business Intelligence

Understand where revenue comes from and where it is heading.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Revenue or billing data
- Period
- Breakdowns wanted

## Steps

1. Clean data and define metrics (MRR = monthly recurring revenue; ARR = MRR x 12).
2. Break MRR into new, expansion, contraction, and churn.
3. Analyze by product, plan, segment, channel, and geography.
4. Run cohort analysis for revenue retention.
5. Highlight trends and their causes.

## Output

Deliver these sections, in this order:

- **Metric definitions**
- **Revenue summary**
- **MRR movement chart**
- **Breakdowns**
- **Cohort table**
- **Insights**

## Quality checks

Before you hand over the work, confirm:

- [ ] Numbers reconcile to the source
- [ ] Definitions stated
- [ ] Trends explained, not just shown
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
