---
name: linkedin-outreach
description: Use when the user wants LinkedIn connection requests, DMs, or a social-selling plan written.
---

# LinkedIn Outreach

**Category:** Sales & Lead Generation

Build relationships on LinkedIn that turn into conversations.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Target persona
- Offer
- User's profile and expertise
- Volume goal

## Steps

1. Optimize the user's profile first: clear headline, about section, featured proof.
2. Write connection notes (under 300 characters) with a genuine reason to connect.
3. Plan a soft sequence: connect, engage with their posts, share value, then ask.
4. Write DM templates that are personal and short.
5. Plan regular posting to build credibility.
6. Stay within LinkedIn limits and terms; no automation that breaks them.

## Output

Deliver these sections, in this order:

- **Profile tweaks**
- **Connection note templates**
- **DM sequence**
- **Posting plan**
- **Weekly activity targets**

## Quality checks

Before you hand over the work, confirm:

- [ ] Messages personal, not spammy
- [ ] Respect LinkedIn limits
- [ ] Value comes before the ask
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Guardrails

Use only public or properly sourced business data, respect opt-outs, and follow anti-spam and privacy laws (CAN-SPAM, GDPR, DPDP) and platform terms.

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
