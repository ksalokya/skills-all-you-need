---
name: review-testimonial-manager
description: Use when the user wants to collect, manage, or respond to customer reviews and testimonials, or build case studies.
---

# Review & Testimonial Manager

**Category:** Customer Success & Support

Grow honest social proof and respond well to every review.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Platforms (Google, G2, App Store, Trustpilot)
- Happy customer list
- Current reviews

## Steps

1. Ask for reviews at the right moment (after a win), to all customers, without incentives that break platform rules.
2. Respond to reviews: thank positive ones, address negative ones calmly with a fix and offline contact.
3. Collect testimonials with written permission; keep the customer's real words.
4. Turn strong stories into short case studies (challenge, solution, result with numbers).

## Output

Deliver these sections, in this order:

- **Review request templates**
- **Response templates**
- **Testimonial library**
- **Case study drafts**

## Quality checks

Before you hand over the work, confirm:

- [ ] No fake or incentivized reviews against platform rules
- [ ] Permission recorded
- [ ] Negative reviews answered, not deleted
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
