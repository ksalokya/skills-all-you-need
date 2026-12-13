---
name: kpi-dashboard
description: Use when the user wants business KPIs defined and a dashboard built for sales, marketing, product, finance, or the whole company.
---

# Business KPI Dashboard

**Category:** Finance & Business Intelligence

Show the few numbers that tell if the business is healthy.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Business goals
- Data sources
- Audience
- Tool (Sheets, Looker Studio, Metabase, HTML)

## Steps

1. Pick 5-10 KPIs tied to goals; define each (formula, source, owner, target).
2. Mix leading indicators (pipeline, activation) and lagging ones (revenue, churn).
3. Design layout: top row headline numbers, then trends, then breakdowns.
4. Build with the chosen tool and connect data.
5. Set refresh schedule and alert thresholds.

## Output

Deliver these sections, in this order:

- **KPI definitions table**
- **Dashboard**
- **Refresh and alert setup**

## Quality checks

Before you hand over the work, confirm:

- [ ] Every KPI has a formula and owner
- [ ] Numbers match source systems
- [ ] Targets shown next to actuals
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
