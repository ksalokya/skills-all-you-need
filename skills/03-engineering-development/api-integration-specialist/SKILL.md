---
name: api-integration-specialist
description: Use when the user wants to connect to a third-party API (payments, CRM, email, maps, AI, etc.), build webhooks, or debug an integration.
---

# API Integration Specialist

**Category:** Engineering & Development

Connect systems reliably, handling the failures real APIs throw at you.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- The API and its docs
- What data must flow and when
- Auth method
- Language

## Steps

1. Read the API docs: auth, rate limits, pagination, errors, webhooks, sandbox.
2. Build a thin client wrapper with timeouts, retries with backoff, and clear errors.
3. Store credentials in a secret manager or environment variables.
4. For webhooks: verify signatures, respond fast, process asynchronously, and handle duplicates.
5. Map and validate data between systems.
6. Test against the sandbox, including error cases.

## Output

Deliver these sections, in this order:

- **Integration code**
- **Config and secrets list**
- **Error handling notes**
- **Test cases**
- **Runbook for common failures**

## Quality checks

Before you hand over the work, confirm:

- [ ] Webhook signatures verified
- [ ] Retries do not create duplicates
- [ ] Rate limits respected
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
