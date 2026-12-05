---
name: feature-request-analyzer
description: Use when the user wants feature requests collected, deduplicated, prioritized, or linked to customers and revenue.
---

# Feature Request Analyzer

**Category:** Customer Success & Support

Learn what customers really need and prioritize what matters most.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Requests from tickets, sales, surveys, community
- Customer data (plan, revenue)
- Product strategy

## Steps

1. Collect and deduplicate requests; merge similar ones.
2. Find the underlying problem behind each request.
3. Attach demand: number of customers, revenue affected, segments, deals blocked.
4. Score against strategy fit and effort.
5. Plan closing the loop: tell requesters when something ships.

## Output

Deliver these sections, in this order:

- **Request database (problem, requesters, revenue, score)**
- **Top requests**
- **Recommendations for the roadmap**
- **Close-the-loop messages**

## Quality checks

Before you hand over the work, confirm:

- [ ] Duplicates merged
- [ ] Demand backed by data
- [ ] Loudest is not the same as most important
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
