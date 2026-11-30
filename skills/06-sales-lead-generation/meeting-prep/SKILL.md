---
name: meeting-prep
description: Use when the user has an upcoming sales or business meeting and wants a briefing, agenda, and talking points.
---

# Meeting Preparation

**Category:** Sales & Lead Generation

Walk into every meeting prepared, with a clear goal.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Meeting details (who, when, purpose)
- Past interactions
- Company info
- User's goal

## Steps

1. Summarize who is attending, their roles, and what they likely care about.
2. Review history: past emails, calls, deal stage, open questions.
3. Set the meeting goal and the next step you want.
4. Draft an agenda and key questions.
5. Prepare likely objections and answers.

## Output

Deliver these sections, in this order:

- **One-page brief**
- **Agenda**
- **Questions to ask**
- **Objections and answers**
- **Desired outcome**

## Quality checks

Before you hand over the work, confirm:

- [ ] Facts current
- [ ] Clear goal
- [ ] Fits on one page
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
