---
name: partnership-discovery
description: Use when the user wants to find, evaluate, or approach potential business partners, integrations, resellers, or co-marketing allies.
---

# Partnership Discovery

**Category:** Scaling & Expansion

Find partners who share your customers but don't compete with you.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Product and customers
- Partnership goal (distribution, integration, co-marketing)
- Resources

## Steps

1. Define the ideal partner: shared audience, complementary product, similar size or ambition.
2. List candidates and research each.
3. Score on audience overlap, strategic fit, effort, and value to both sides.
4. Write a short value proposition for each top partner ("what's in it for them").
5. Draft outreach and a simple pilot proposal.

## Output

Deliver these sections, in this order:

- **Partner criteria**
- **Scored candidate list**
- **Value propositions**
- **Outreach drafts**
- **Pilot plan**

## Quality checks

Before you hand over the work, confirm:

- [ ] Clear value for both sides
- [ ] Candidates researched, not guessed
- [ ] Small pilot before a big commitment
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
