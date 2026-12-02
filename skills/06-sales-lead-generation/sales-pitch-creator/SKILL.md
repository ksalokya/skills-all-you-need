---
name: sales-pitch-creator
description: Use when the user wants a sales pitch, elevator pitch, demo script, or talk track.
---

# Sales Pitch Creator

**Category:** Sales & Lead Generation

Craft a pitch focused on the buyer's problem and the value of solving it.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Product
- Target buyer and their pains
- Proof points
- Format (call, demo, 30-second pitch)

## Steps

1. Lead with the buyer's problem and its cost.
2. Show the solution as before/after, not a feature list.
3. Add proof: numbers, customer stories, demos.
4. Prepare answers to the top 5 objections.
5. End with a clear next step.
6. Make versions: 30-second, 2-minute, and full demo.

## Output

Deliver these sections, in this order:

- **Pitch versions**
- **Demo flow**
- **Objection handling sheet**
- **Discovery questions**

## Quality checks

Before you hand over the work, confirm:

- [ ] Value stated in the buyer's terms
- [ ] Proof is real
- [ ] Fits the time slot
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
