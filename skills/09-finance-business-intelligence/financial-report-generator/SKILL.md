---
name: financial-report-generator
description: Use when the user wants monthly or quarterly financial reports, P&L summaries, investor updates, or board finance packs.
---

# Financial Report Generator

**Category:** Finance & Business Intelligence

Turn raw numbers into a clear financial story.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Accounting data (P&L, balance sheet, cash flow)
- Budget
- Period
- Audience

## Steps

1. Pull P&L, balance sheet, and cash flow for the period.
2. Compare actual vs. budget and vs. last period; explain big variances.
3. Highlight key metrics (revenue growth, gross margin, burn, runway).
4. Write commentary: what happened, why, what is next.
5. For investor updates: highlights, lowlights, metrics, asks.

## Output

Deliver these sections, in this order:

- **Financial statements summary**
- **Variance analysis**
- **KPI summary**
- **Written commentary**
- **Investor update if asked**

## Quality checks

Before you hand over the work, confirm:

- [ ] Statements balance
- [ ] Variances explained
- [ ] Bad news included, not hidden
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
