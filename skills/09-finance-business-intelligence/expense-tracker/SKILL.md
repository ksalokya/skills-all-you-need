---
name: expense-tracker
description: Use when the user wants business expenses recorded, categorized, analyzed, or cut.
---

# Expense Tracker

**Category:** Finance & Business Intelligence

Know where money goes and find savings.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Expense data (bank exports, receipts, cards)
- Categories
- Period

## Steps

1. Import and clean transactions; remove duplicates and transfers.
2. Categorize (software, payroll, marketing, travel, rent, etc.).
3. Summarize by category and month; compare to budget.
4. Flag unusual spend, duplicate subscriptions, and unused tools.
5. Note tax-relevant items for the accountant.

## Output

Deliver these sections, in this order:

- **Categorized ledger**
- **Monthly summary**
- **Budget vs. actual**
- **Savings opportunities**

## Quality checks

Before you hand over the work, confirm:

- [ ] Totals reconcile to the bank
- [ ] No transaction in two categories
- [ ] Assumptions noted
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
