---
name: cash-flow-forecaster
description: Use when the user wants a cash-flow forecast, runway calculation, or scenario plan for the next weeks or months.
---

# Cash-Flow Forecaster

**Category:** Finance & Business Intelligence

See cash problems coming before they arrive.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Current cash balance
- Expected inflows (invoices, sales)
- Outflows (payroll, rent, vendors, taxes)
- Timing

## Steps

1. Build a 13-week (or 12-month) forecast by week or month.
2. Base inflows on realistic payment timing, not invoice dates.
3. Include all fixed and variable outflows, plus taxes and one-offs.
4. Calculate ending cash and runway (months of cash left at current burn).
5. Run scenarios: base, worst, best.
6. Flag weeks where cash drops below a safe minimum, with actions.

## Output

Deliver these sections, in this order:

- **Forecast table**
- **Runway**
- **Scenarios**
- **Danger points and actions**

## Quality checks

Before you hand over the work, confirm:

- [ ] Opening balance correct
- [ ] Every period's ending cash = start + in - out
- [ ] Assumptions listed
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
