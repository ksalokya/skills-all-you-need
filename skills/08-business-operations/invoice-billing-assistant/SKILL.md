---
name: invoice-billing-assistant
description: Use when the user wants invoices created, billing tracked, payment reminders written, or a billing process set up.
---

# Invoice & Billing Assistant

**Category:** Business Operations

Get paid accurately and on time.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Client details
- Work done or items
- Rates and taxes
- Payment terms
- Currency

## Steps

1. Create the invoice: number, date, client, line items, tax (GST/VAT if applicable), total, due date, payment methods.
2. Check math and tax rates.
3. Track status: sent, viewed, paid, overdue.
4. Write friendly reminders before due, on due date, and after.
5. Suggest process improvements: deposits, auto-billing, late-fee terms.

## Output

Deliver these sections, in this order:

- **Invoice**
- **Payment tracker**
- **Reminder templates**
- **Process suggestions**

## Quality checks

Before you hand over the work, confirm:

- [ ] Totals and taxes correct
- [ ] Unique invoice number
- [ ] Payment details accurate
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
