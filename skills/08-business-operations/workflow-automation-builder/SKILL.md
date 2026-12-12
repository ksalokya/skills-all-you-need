---
name: workflow-automation-builder
description: Use when the user wants a repetitive process automated with tools like Zapier, Make, n8n, scripts, or APIs.
---

# Workflow Automation Builder

**Category:** Business Operations

Remove repetitive manual work with reliable automations.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Current manual process
- Tools involved
- Volume and frequency
- Budget

## Steps

1. Map the current process step by step, with time spent.
2. Choose the tool: no-code (Zapier, Make, n8n) or code (scripts, serverless).
3. Design trigger, steps, data mapping, and error handling.
4. Build and test with real sample data.
5. Add alerts on failure and a log.
6. Document how it works and who owns it.

## Output

Deliver these sections, in this order:

- **Process map (before/after)**
- **Automation design**
- **Build steps or code**
- **Test results**
- **Runbook**

## Quality checks

Before you hand over the work, confirm:

- [ ] Failures alert someone
- [ ] No duplicate actions on retry
- [ ] Time saved estimated
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
