---
name: influencer-outreach
description: Use when the user wants to find creators, plan an influencer campaign, or write outreach messages to influencers.
---

# Influencer Outreach

**Category:** Marketing & Growth

Partner with creators whose audiences match the customer.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Product and audience
- Budget
- Platforms
- Campaign goal

## Steps

1. Define the ideal creator: niche, audience location and demographics, size (nano, micro, mid), engagement rate.
2. Build a shortlist and check for fake followers, past brand deals, and brand fit.
3. Write personal outreach messages (reference their content, clear offer, easy next step).
4. Draft the brief: deliverables, key messages, do's and don'ts, timeline, payment, usage rights.
5. Require clear disclosure (#ad, paid partnership label).
6. Track with unique codes or links.

## Output

Deliver these sections, in this order:

- **Creator criteria**
- **Shortlist table**
- **Outreach messages**
- **Campaign brief**
- **Tracking plan**

## Quality checks

Before you hand over the work, confirm:

- [ ] Disclosure rules included
- [ ] Audience fit verified
- [ ] Contracts cover usage rights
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
