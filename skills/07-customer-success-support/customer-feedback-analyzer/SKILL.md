---
name: customer-feedback-analyzer
description: Use when the user wants surveys, NPS comments, reviews, or support tickets analyzed for themes, sentiment, and actions.
---

# Customer Feedback Analyzer

**Category:** Customer Success & Support

Turn piles of feedback into clear themes and actions.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Feedback data (CSV, exports, text)
- Time period
- Customer segments

## Steps

1. Clean the data and remove duplicates.
2. Tag each item with theme, sentiment, and segment.
3. Count themes and track change over time.
4. Pull representative quotes per theme.
5. Link themes to impact (churn, revenue, NPS) where data allows.
6. Recommend actions and owners.

## Output

Deliver these sections, in this order:

- **Theme table (count, trend, sentiment, quotes)**
- **Segment breakdown**
- **Top 5 actions**
- **Charts**

## Quality checks

Before you hand over the work, confirm:

- [ ] Counts are reproducible
- [ ] Quotes are real
- [ ] Small samples are flagged
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
