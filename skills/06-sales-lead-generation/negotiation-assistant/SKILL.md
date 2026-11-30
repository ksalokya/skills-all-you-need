---
name: negotiation-assistant
description: Use when the user is preparing for a business negotiation (deal, contract, pricing, vendor, salary) and wants strategy and talking points.
---

# Negotiation Assistant

**Category:** Sales & Lead Generation

Prepare to negotiate calmly with a plan and walk-away point.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- What is being negotiated
- User's goals and limits
- Other side's likely goals
- Leverage and alternatives

## Steps

1. Define the user's BATNA (Best Alternative To a Negotiated Agreement: what you do if no deal) and walk-away point.
2. Estimate the other side's goals, limits, and pressures.
3. List tradeable items: what is cheap for you but valuable to them, and the reverse.
4. Plan the opening, concessions (give only for something in return), and responses to likely tactics.
5. Prepare phrases for tough moments.

## Output

Deliver these sections, in this order:

- **Negotiation plan**
- **BATNA and walk-away**
- **Trade list**
- **Concession plan**
- **Scripts for key moments**

## Quality checks

Before you hand over the work, confirm:

- [ ] Walk-away is clear
- [ ] Every concession gets something back
- [ ] Not legal advice: suggest a lawyer for binding terms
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
