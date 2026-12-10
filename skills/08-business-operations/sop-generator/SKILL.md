---
name: sop-generator
description: Use when the user wants a standard operating procedure, checklist, or process document written.
---

# SOP Generator

**Category:** Business Operations

Write step-by-step procedures anyone can follow the same way.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Process name and goal
- Who performs it
- Current steps (notes or walk-through)
- Tools

## Steps

1. State purpose, scope, owner, and when to use.
2. Write numbered steps, one action each, starting with a verb.
3. Add screenshots, examples, and decision points (if X, then Y).
4. Include quality checks and what to do when something goes wrong.
5. Add version and review date.

## Output

Deliver these sections, in this order:

- **SOP document**
- **Quick checklist version**
- **Revision history**

## Quality checks

Before you hand over the work, confirm:

- [ ] A new person can follow it without help
- [ ] Each step is one action
- [ ] Owner and review date set
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
