---
name: lead-researcher
description: Use when the user wants detailed research on a specific company or contact before reaching out: their business, needs, triggers, and decision makers.
---

# Lead Researcher

**Category:** Sales & Lead Generation

Learn enough about a lead to start a relevant, useful conversation.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Company or person name
- What the user sells
- Research depth needed

## Steps

1. Gather company basics: what they do, size, location, funding, tech stack, recent news.
2. Find buying triggers: new funding, hiring sprees, leadership changes, expansion, product launches.
3. Identify decision makers and influencers by role.
4. Note likely pains the user's product solves, with evidence.
5. Suggest a personalized angle for outreach.

## Output

Deliver these sections, in this order:

- **Company snapshot**
- **Trigger events with dates and sources**
- **Key contacts and roles**
- **Likely pains**
- **Suggested outreach angle**

## Quality checks

Before you hand over the work, confirm:

- [ ] Facts sourced and recent
- [ ] Only business information, nothing private
- [ ] Angle tied to evidence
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
