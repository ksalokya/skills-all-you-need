---
name: crm-manager
description: Use when the user wants a CRM set up, cleaned, structured, or reported on (HubSpot, Salesforce, Pipedrive, Zoho, or sheets).
---

# CRM Manager

**Category:** Sales & Lead Generation

Keep customer data clean so the team can trust pipeline numbers.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- CRM tool
- Sales process stages
- Current data
- Reporting needs

## Steps

1. Define pipeline stages with clear entry and exit criteria.
2. Define required fields and naming rules.
3. Clean data: merge duplicates, fill gaps, archive dead records.
4. Set up automations: task reminders, lead assignment, stage-change alerts.
5. Build reports: pipeline value, conversion by stage, sales cycle, win rate.

## Output

Deliver these sections, in this order:

- **Stage definitions**
- **Field and naming rules**
- **Cleanup report**
- **Automation list**
- **Dashboard spec**

## Quality checks

Before you hand over the work, confirm:

- [ ] Every stage has exit criteria
- [ ] No duplicate records
- [ ] Reports match source data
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
