---
name: landing-page-designer
description: Use when the user wants a landing page designed or written to convert visitors into sign-ups, leads, or buyers.
---

# Landing Page Designer

**Category:** Product & Creative Design

Build a focused page that turns visitors into customers.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Offer and target audience
- Main call to action
- Proof (testimonials, logos, numbers)
- Brand assets

## Steps

1. Write a clear headline stating the outcome, and a subheadline explaining how.
2. Structure: hero with CTA, problem, solution and key benefits, how it works, social proof, pricing or offer, FAQ, final CTA.
3. Write benefit-led copy in the customer's language.
4. Design for mobile first; keep one primary CTA repeated.
5. Add basic SEO tags and fast-loading assets.
6. Suggest A/B tests for headline and CTA.
7. Confirm online once the page is live: run `python3 .claude/skills/seo-specialist/scripts/check_site.py page <url>` and `python3 .claude/skills/seo-specialist/scripts/check_site.py links <url>`, and fix every FAIL before driving traffic to it.

## Output

Deliver these sections, in this order:

- **Page outline**
- **Full copy per section**
- **Design or HTML/CSS build**
- **A/B test ideas**
- **Tracking events to set up**

## Quality checks

Before you hand over the work, confirm:

- [ ] Headline passes the 5-second test (visitor knows what it is)
- [ ] One primary CTA
- [ ] Page loads fast and works on mobile
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
