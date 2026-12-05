---
name: customer-retention
description: Use when the user wants strategies, programs, or campaigns to keep customers longer and increase renewals and expansion.
---

# Customer Retention Strategist

**Category:** Customer Success & Support

Keep customers happy and growing so revenue compounds.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Retention metrics (logo and revenue retention)
- Churn reasons
- Customer segments
- Resources

## Steps

1. Calculate retention by cohort and segment to find where it is weakest.
2. Match plays to churn reasons: onboarding fixes, success check-ins, education, feature adoption campaigns, pricing options, pause plans.
3. Design a save flow for cancellation (ask why, offer the right alternative).
4. Plan expansion plays for healthy accounts.
5. Set targets and track monthly.

## Output

Deliver these sections, in this order:

- **Cohort retention analysis**
- **Retention playbook**
- **Cancellation save flow**
- **Expansion plays**
- **KPI targets**

## Quality checks

Before you hand over the work, confirm:

- [ ] Plays tied to actual churn reasons
- [ ] Save flow is honest and easy to exit
- [ ] Targets measurable
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
