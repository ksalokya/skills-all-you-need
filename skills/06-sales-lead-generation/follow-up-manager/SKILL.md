---
name: follow-up-manager
description: Use when the user wants follow-up messages written, follow-up cadences planned, or stalled deals re-engaged.
---

# Follow-Up Manager

**Category:** Sales & Lead Generation

Never let a good lead go cold.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Deal or contact and last interaction
- What was promised
- Next step wanted

## Steps

1. Summarize where things stand and what was agreed.
2. Write a follow-up that recaps, adds value (resource, answer, idea), and asks for one next step.
3. Set a cadence and reminders for no reply.
4. For stalled deals, write a polite break-up email.
5. Log the follow-up in the CRM.

## Output

Deliver these sections, in this order:

- **Follow-up message(s)**
- **Cadence schedule**
- **CRM note**

## Quality checks

Before you hand over the work, confirm:

- [ ] Each message adds something new
- [ ] Clear ask
- [ ] Tone polite, not pushy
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
