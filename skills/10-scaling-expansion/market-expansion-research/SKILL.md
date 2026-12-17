---
name: market-expansion-research
description: Use when the user wants to evaluate entering a new country, region, or customer segment.
---

# New Market Expansion Researcher

**Category:** Scaling & Expansion

Decide where to expand next with evidence, not hope.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Current business and strengths
- Candidate markets
- Resources
- Timeline

## Steps

1. Define evaluation criteria: market size, growth, competition, regulation, cost to enter, language and culture fit, payment and tax setup.
2. Research each candidate market with sources.
3. Score and rank markets.
4. For the top market: entry strategy (direct, partner, online only), localization needs, legal setup, pricing, team.
5. Plan a low-cost test before full launch.

## Output

Deliver these sections, in this order:

- **Criteria and weights**
- **Market comparison table**
- **Top market deep dive**
- **Entry plan**
- **Test plan**

## Quality checks

Before you hand over the work, confirm:

- [ ] Data sourced and dated
- [ ] Regulation checked
- [ ] Test before big spend
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
