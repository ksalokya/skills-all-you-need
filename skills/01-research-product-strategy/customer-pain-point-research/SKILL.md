---
name: customer-pain-point-research
description: Use when the user wants to discover the real problems, frustrations, and unmet needs of a target customer group from forums, reviews, support tickets, or interviews.
---

# Customer Pain-Point Researcher

**Category:** Research & Product Strategy

Find and rank the problems customers actually feel, in their own words.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Target customer group
- Problem area
- Available sources (reviews, tickets, forum links, interview notes)

## Steps

1. Pick sources where the target customers talk openly: reviews, Reddit, community forums, support tickets, social posts.
2. Collect raw quotes and note where each came from.
3. Group quotes into pain-point themes.
4. Score each theme on frequency (how often), intensity (how painful), and current workaround (what they do today).
5. Highlight pains people already pay or work hard to solve; these are the strongest signals.

## Output

Deliver these sections, in this order:

- **Ranked pain-point table (theme, frequency, intensity, workaround, sample quotes)**
- **Top 3 pains with evidence**
- **Customer language to reuse in messaging**
- **Gaps in the research**

## Quality checks

Before you hand over the work, confirm:

- [ ] Each theme has at least 3 real quotes
- [ ] Ranking logic is shown
- [ ] No invented quotes
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
