---
name: lead-qualification
description: Use when the user wants leads scored or qualified, a qualification framework set up, or discovery questions written.
---

# Lead Qualification

**Category:** Sales & Lead Generation

Focus sales time on leads most likely to buy.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Leads and their data
- ICP
- Sales process
- Qualification framework preference (BANT, MEDDIC, CHAMP)

## Steps

1. Pick a framework. BANT = Budget, Authority, Need, Timeline.
2. Define scoring: fit (firmographics) plus intent (behavior like demo requests, pricing page visits).
3. Score each lead and set thresholds for sales-ready, nurture, or disqualify.
4. Write discovery questions to fill gaps.
5. Define hand-off rules between marketing and sales.

## Output

Deliver these sections, in this order:

- **Scoring model**
- **Scored lead list**
- **Discovery questions**
- **Routing rules**

## Quality checks

Before you hand over the work, confirm:

- [ ] Scoring criteria are clear and consistent
- [ ] Disqualify reasons recorded
- [ ] Model reviewed against past wins
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Guardrails

Use only public or properly sourced business data, respect opt-outs, and follow anti-spam and privacy laws (CAN-SPAM, GDPR, DPDP) and platform terms.

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
