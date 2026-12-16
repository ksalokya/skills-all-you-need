---
name: affiliate-program-manager
description: Use when the user wants an affiliate or referral program designed, launched, or optimized.
---

# Affiliate Program Manager

**Category:** Scaling & Expansion

Grow through people who earn by recommending you.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Product and margins
- Target affiliates
- Tools (Rewardful, PartnerStack, Impact)
- Budget

## Steps

1. Decide model: commission percent or flat fee, one-time or recurring, cookie window.
2. Check commission is affordable against margins and customer lifetime value.
3. Write program terms: payouts, approval, banned tactics (brand-bidding, spam), disclosure required.
4. Recruit affiliates and give them assets (links, copy, banners).
5. Track sales, prevent fraud, pay on time.

## Output

Deliver these sections, in this order:

- **Program design**
- **Economics check**
- **Terms**
- **Recruitment plan**
- **Affiliate kit**
- **Reporting**

## Quality checks

Before you hand over the work, confirm:

- [ ] Commission fits margins
- [ ] Disclosure rules clear
- [ ] Fraud checks in place
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
