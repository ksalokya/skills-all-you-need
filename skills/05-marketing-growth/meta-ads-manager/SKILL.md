---
name: meta-ads-manager
description: Use when the user wants Facebook or Instagram ad campaigns planned, created, audited, or optimized.
---

# Meta Ads Manager

**Category:** Marketing & Growth

Run Meta ads with strong creative and clean tracking that bring profitable results.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Offer and landing page
- Audience
- Budget
- Conversion goal
- Creative assets
- Pixel/CAPI status

## Steps

1. Make sure the Meta Pixel and Conversions API are tracking key events.
2. Pick the campaign objective that matches the goal (Sales, Leads, Traffic).
3. Keep structure simple: broad or Advantage+ audiences with a few strong ad sets.
4. Creative is the main lever: test 3-5 concepts (different hooks, formats, angles).
5. Write primary text, headline, and CTA for each.
6. Review frequency, CPM, CTR, cost per result; kill losers and scale winners gradually (about 20% budget steps).

## Output

Deliver these sections, in this order:

- **Campaign plan**
- **Audience setup**
- **Creative test matrix**
- **Ad copy**
- **Optimization rules**
- **Report template**

## Quality checks

Before you hand over the work, confirm:

- [ ] Tracking verified
- [ ] Ads follow Meta advertising policies
- [ ] Claims are truthful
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
