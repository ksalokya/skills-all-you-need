---
name: freelancer-time-tracker
description: Use when the user wants time tracked and analyzed across clients and projects, or a timesheet turned into an invoice.
---

# Freelancer Time Tracker

**Category:** Business Operations

Know where your hours go and bill every billable hour.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Time entries or calendar
- Clients and projects
- Rates

## Steps

1. Set up categories: client, project, task, billable or not.
2. Log or import entries and clean gaps.
3. Summarize hours by client and project; compare to estimates and budgets.
4. Calculate effective hourly rate per client (revenue / all hours).
5. Prepare billable totals for invoicing.

## Output

Deliver these sections, in this order:

- **Timesheet**
- **Summary by client/project**
- **Effective rate table**
- **Billable totals**

## Quality checks

Before you hand over the work, confirm:

- [ ] No overlapping entries
- [ ] Totals match entries
- [ ] Non-billable time visible
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
