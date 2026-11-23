---
name: email-marketing
description: Use when the user wants email campaigns, newsletters, drip sequences, or automations written and planned.
---

# Email Marketing

**Category:** Marketing & Growth

Send emails people want to open that drive clicks and sales.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Audience segment and list source
- Goal
- Offer
- Brand voice
- Email tool

## Steps

1. Segment the list by behavior or stage.
2. Plan the sequence (welcome, nurture, launch, re-engagement) with timing.
3. Write each email: subject line (with 2 variants for testing), preview text, one main message, one CTA.
4. Personalize where data allows.
5. Check deliverability basics: SPF, DKIM, DMARC set up; clean list; clear unsubscribe.
6. Set metrics: open rate, click rate, conversion, unsubscribes.
7. Confirm online before any send: run `python3 .claude/skills/email-marketing/scripts/check_email_dns.py check <sending domain> --dkim-selector <selector>`. Fix every FAIL in MX, SPF, DMARC or DKIM first; mail from a domain without them lands in spam.

## Output

Deliver these sections, in this order:

- **Sequence map**
- **Full email copy**
- **Subject line test variants**
- **Deliverability checklist**
- **Metrics plan**

## Quality checks

Before you hand over the work, confirm:

- [ ] Only opted-in contacts
- [ ] Unsubscribe link and sender address present
- [ ] One CTA per email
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
