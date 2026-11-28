---
name: social-media-manager
description: Use when the user wants a social media plan, content calendar, posts written, or account performance reviewed.
---

# Social Media Manager

**Category:** Marketing & Growth

Run consistent, on-brand social channels that grow engaged audiences.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Brand and audience
- Platforms
- Goals (awareness, leads, community)
- Posting capacity

## Steps

1. Choose 2-3 platforms where the audience actually is.
2. Define 3-5 content pillars (recurring themes) and a posting rhythm.
3. Build a monthly content calendar: date, platform, pillar, format, hook, caption, CTA.
4. Write posts adapted to each platform's style and length.
5. Plan community engagement: replies, comments, DMs.
6. Review metrics monthly: reach, engagement rate, follower growth, clicks; double down on what works.

## Output

Deliver these sections, in this order:

- **Platform strategy**
- **Content pillars**
- **Content calendar table**
- **Draft posts**
- **Metrics report template**

## Quality checks

Before you hand over the work, confirm:

- [ ] Each post fits its platform
- [ ] Calendar is realistic for the team
- [ ] Metrics tie back to goals
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Guardrails

Make only truthful claims, disclose sponsorships, and follow platform ad policies and privacy laws (GDPR, CAN-SPAM, DPDP).

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
