---
name: customer-onboarding
description: Use when the user wants an onboarding flow, welcome sequence, checklist, or guide that gets new customers to value fast.
---

# Customer Onboarding Assistant

**Category:** Customer Success & Support

Get every new customer to their first win as fast as possible.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Product and its "aha" moment
- Customer types
- Current onboarding steps and drop-off data

## Steps

1. Define the first value moment (for example "first invoice sent") and time-to-value target.
2. Map steps from sign-up to that moment; remove or defer anything not needed.
3. Create the onboarding checklist, in-app tips, and welcome emails.
4. For high-touch customers, write a kickoff call agenda and 30/60/90-day plan.
5. Track completion and nudge stuck users.

## Output

Deliver these sections, in this order:

- **Value moment definition**
- **Onboarding journey map**
- **Checklist**
- **Email sequence**
- **Kickoff agenda**
- **Metrics**

## Quality checks

Before you hand over the work, confirm:

- [ ] Fewest steps to first value
- [ ] Each step has a reason
- [ ] Stuck-user nudges defined
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
