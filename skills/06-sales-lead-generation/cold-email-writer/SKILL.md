---
name: cold-email-writer
description: Use when the user wants cold emails or outbound sequences written to start conversations with prospects.
---

# Cold Email Writer

**Category:** Sales & Lead Generation

Write short, relevant cold emails that earn a reply.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Prospect or segment
- Offer and proof
- Personalization data
- Desired next step

## Steps

1. Open with something specific to them (trigger, role pain, recent work), not about you.
2. State the problem and how you help in 1-2 sentences, with proof (a result, a similar customer).
3. End with one low-friction ask ("Worth a quick chat?").
4. Keep it under 120 words with a plain, short subject line.
5. Write a 3-5 step sequence with new value in each follow-up, spaced 2-4 days apart.
6. Confirm online before any send: run `python3 .claude/skills/email-marketing/scripts/check_email_dns.py check <sending domain>` and fix SPF, DMARC and DKIM first. Cold email from an unauthenticated domain gets blocked and can damage the domain's reputation.

## Output

Deliver these sections, in this order:

- **Subject line options**
- **Email 1**
- **Follow-ups**
- **Personalization notes per prospect**

## Quality checks

Before you hand over the work, confirm:

- [ ] Under 120 words
- [ ] One ask
- [ ] Opt-out line and sender details included
- [ ] No false claims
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
