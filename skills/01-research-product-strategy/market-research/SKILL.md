---
name: market-research
description: Use when the user wants to understand a market: its size, trends, customer segments, buying behavior, and key players, before building or launching a product.
---

# Market Research

**Category:** Research & Product Strategy

Build a clear, sourced picture of a market so the user can decide whether and how to enter it.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Market or product category
- Target geography
- Target customer (B2B/B2C, segment)
- Decision the research should support

## Steps

1. Restate the decision the research supports and the 3-5 questions it must answer.
2. Define the market boundary: what is in scope and what is not.
3. Gather current data from credible sources (industry reports, government stats, company filings, reputable news). Note the date of every figure.
4. Describe customer segments: who buys, why, how often, and through which channels.
5. Map trends: growth drivers, headwinds, regulation, and technology shifts.
6. List the main players and how the market is split between them.
7. Summarize what this means for the user's decision, separating facts from your interpretation.

## Output

Deliver these sections, in this order:

- **Executive summary (5 bullets)**
- **Market definition**
- **Customer segments table**
- **Trends (drivers and risks)**
- **Key players**
- **Implications and open questions**
- **Sources with dates**

## Quality checks

Before you hand over the work, confirm:

- [ ] Every number has a source and a date
- [ ] Facts and opinions are clearly separated
- [ ] The summary answers the original decision question
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
