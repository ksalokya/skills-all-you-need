---
name: contract-reviewer
description: Use when the user wants a contract, agreement, NDA, SOW, or proposal reviewed for risks, unclear terms, or missing clauses.
---

# Contract & Proposal Reviewer

**Category:** Business Operations

Spot risky or unclear terms before signing. Not legal advice.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- The document
- User's role (vendor or client)
- What matters most (payment, IP, liability)

## Steps

1. Summarize the deal in plain words: parties, scope, price, duration.
2. Check key clauses: scope, payment terms, late fees, IP ownership, confidentiality, liability caps, indemnity, termination, renewal, governing law.
3. Flag risky, one-sided, vague, or missing terms with severity.
4. Suggest clearer or fairer wording.
5. Recommend a lawyer for high-risk or high-value items.

## Output

Deliver these sections, in this order:

- **Plain-language summary**
- **Issues table (clause, risk, severity, suggested change)**
- **Missing clauses**
- **Questions to ask**

## Quality checks

Before you hand over the work, confirm:

- [ ] States clearly it is not legal advice
- [ ] Quotes the exact clause for each issue
- [ ] High-risk items flagged for a lawyer
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
