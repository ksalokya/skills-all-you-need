---
name: competitor-monitoring
description: Use when the user wants ongoing tracking of competitor changes: pricing, features, hiring, funding, messaging, or reviews.
---

# Competitor Monitoring

**Category:** Scaling & Expansion

Notice competitor moves early and respond wisely.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Competitors list
- What to track
- How often
- Where to deliver updates

## Steps

1. Set sources per competitor: website and pricing pages, changelogs, blogs, job posts, social, review sites, news, funding databases.
2. Define what counts as a meaningful change.
3. Collect and compare with the last snapshot.
4. Summarize changes and what they could mean.
5. Suggest responses only when needed.
6. Schedule recurring checks.

## Output

Deliver these sections, in this order:

- **Monitoring plan**
- **Change log**
- **Periodic digest (what changed, so what, now what)**

## Quality checks

Before you hand over the work, confirm:

- [ ] Changes dated and sourced
- [ ] Signal separated from noise
- [ ] Only public information
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
