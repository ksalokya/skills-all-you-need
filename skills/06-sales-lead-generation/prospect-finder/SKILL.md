---
name: prospect-finder
description: Use when the user wants lists of companies or contacts that match their ideal customer profile.
---

# Prospect Finder

**Category:** Sales & Lead Generation

Build targeted prospect lists that match the ideal customer.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Ideal customer profile (industry, size, location, tech, signals)
- Target roles
- List size
- Data tools available

## Steps

1. Write the ideal customer profile (ICP) and buyer personas clearly.
2. Pick sources: LinkedIn Sales Navigator, Apollo, Crunchbase, directories, job boards, tech-detection tools.
3. Build the list with company, website, size, trigger, contact role, and source.
4. Remove duplicates and existing customers.
5. Tier prospects (A/B/C) by fit and signal strength.

## Output

Deliver these sections, in this order:

- **ICP and personas**
- **Prospect list (CSV or table)**
- **Tiering rules**
- **Sources used**

## Quality checks

Before you hand over the work, confirm:

- [ ] Each row matches the ICP
- [ ] No duplicates
- [ ] Data sources allowed for this use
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
