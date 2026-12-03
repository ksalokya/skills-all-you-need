---
name: churn-prediction
description: Use when the user wants to find customers at risk of cancelling, build a churn score, or understand why customers leave.
---

# Churn Prediction

**Category:** Customer Success & Support

Spot at-risk customers early enough to save them.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Customer data (usage, billing, support, plan, tenure)
- Churn history
- Definition of churn

## Steps

1. Define churn clearly (cancelled, not renewed, inactive for N days).
2. Find leading signals: falling usage, failed payments, support complaints, champion left, low feature adoption.
3. Build a simple health score first (weighted rules), then a model if data is enough.
4. Validate on past data: how many churners did it catch early?
5. List at-risk accounts with reason and suggested action.

## Output

Deliver these sections, in this order:

- **Churn definition**
- **Signal analysis**
- **Health score formula or model**
- **Validation results**
- **At-risk list with actions**

## Quality checks

Before you hand over the work, confirm:

- [ ] Validated on historical data
- [ ] Reasons explainable to the success team
- [ ] No sensitive personal data misuse
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
