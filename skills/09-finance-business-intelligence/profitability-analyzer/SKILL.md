---
name: profitability-analyzer
description: Use when the user wants profit margins analyzed by product, client, project, or channel, or wants to know what makes or loses money.
---

# Profitability Analyzer

**Category:** Finance & Business Intelligence

Find what really makes money and what quietly loses it.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Revenue data
- Direct costs
- Overheads
- Time data for services

## Steps

1. Calculate gross margin per product, client, or project (revenue minus direct costs).
2. Allocate overheads with a clear, simple rule.
3. Calculate contribution margin and net margin.
4. Rank by margin and by total profit.
5. Recommend: reprice, cut, grow, or fix.

## Output

Deliver these sections, in this order:

- **Margin table**
- **Ranking**
- **Loss-makers with causes**
- **Recommendations**

## Quality checks

Before you hand over the work, confirm:

- [ ] Allocation method stated
- [ ] Figures tie to totals
- [ ] Small samples flagged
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
