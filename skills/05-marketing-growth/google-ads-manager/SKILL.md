---
name: google-ads-manager
description: Use when the user wants Google Ads campaigns planned, written, audited, or optimized (Search, Performance Max, Display, YouTube).
---

# Google Ads Manager

**Category:** Marketing & Growth

Run Google Ads that bring profitable customers, not just clicks.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Offer and landing page
- Target locations
- Budget
- Conversion goal and value
- Current account data

## Steps

1. Set up conversion tracking first; without it, optimization is guessing.
2. Research keywords and group them into tight ad groups by intent; add negative keywords.
3. Write responsive search ads: 10-15 headlines and 4 descriptions with keywords and benefits.
4. Pick bidding (start with Maximize Conversions, move to target CPA/ROAS with data).
5. Audit regularly: search terms, quality score, wasted spend, device and location performance.
6. Report on cost per acquisition and return on ad spend.

## Output

Deliver these sections, in this order:

- **Campaign structure**
- **Keyword and negative lists**
- **Ad copy**
- **Bidding and budget plan**
- **Audit findings**
- **Weekly optimization checklist**

## Quality checks

Before you hand over the work, confirm:

- [ ] Conversion tracking verified
- [ ] Negative keywords in place
- [ ] Spend tied to a target CPA or ROAS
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
