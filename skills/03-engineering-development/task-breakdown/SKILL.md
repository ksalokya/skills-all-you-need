---
name: task-breakdown
description: Use when the user wants a feature, project, or epic broken into engineering tasks with estimates, dependencies, and order of work.
---

# Engineering Lead & Task Breakdown

**Category:** Engineering & Development

Turn a big piece of work into small, clear tasks a team can pick up.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Feature or project description
- Team size and skills
- Deadline
- Definition of done

## Steps

1. Clarify scope and acceptance criteria.
2. Split into tasks of 0.5-2 days each, each with a clear output.
3. Mark dependencies and the critical path (the longest chain of dependent tasks).
4. Estimate each task and add a buffer for unknowns.
5. Suggest milestones and a demo point for early feedback.
6. Flag risks and spikes (short research tasks for unknowns).

## Output

Deliver these sections, in this order:

- **Scope and acceptance criteria**
- **Task list (title, description, estimate, owner role, depends on)**
- **Critical path**
- **Milestones**
- **Risks**

## Quality checks

Before you hand over the work, confirm:

- [ ] No task larger than ~2 days
- [ ] Every task has a testable outcome
- [ ] Dependencies form a valid order
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
