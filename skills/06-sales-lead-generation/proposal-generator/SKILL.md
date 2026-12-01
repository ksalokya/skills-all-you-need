---
name: proposal-generator
description: Use when the user wants a sales proposal, quote, statement of work, or RFP response written.
---

# Proposal Generator

**Category:** Sales & Lead Generation

Write proposals that show you understand the client and make saying yes easy.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Client and their goals
- Discovery notes
- Scope and deliverables
- Pricing
- Timeline
- Terms

## Steps

1. Open with the client's situation and goals in their words.
2. Present the solution tied to each goal.
3. Define scope clearly: deliverables, what is not included, assumptions.
4. Show timeline, team, and proof (case studies, results).
5. Lay out pricing options (for example good/better/best) and payment terms.
6. End with clear next steps and acceptance.

## Output

Deliver these sections, in this order:

- **Proposal document**
- **Pricing table**
- **Timeline**
- **Terms and next steps**

## Quality checks

Before you hand over the work, confirm:

- [ ] Scope and exclusions are explicit
- [ ] Numbers add up
- [ ] Client name and details correct throughout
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
