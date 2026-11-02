---
name: ideation
description: Use when the user wants fresh product, feature, business, or campaign ideas, or wants to brainstorm solutions to a specific problem.
---

# Idea Generation

**Category:** Research & Product Strategy

Generate many varied ideas, then narrow to the few worth testing.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Problem or opportunity
- Constraints (budget, time, skills, market)
- What "good" looks like

## Steps

1. Restate the problem as a "How might we..." question.
2. Generate 20+ ideas using different lenses: remove a step, combine two things, copy from another industry, serve a neglected segment, change the business model, automate a manual task.
3. Cluster similar ideas and drop duplicates.
4. Score each on impact, effort, and fit with the user's constraints.
5. Shortlist the top 3-5 and describe each in a few lines with a first test.

## Output

Deliver these sections, in this order:

- **How-might-we statement**
- **Full idea list grouped by lens**
- **Scoring table**
- **Top picks with a one-week test for each**

## Quality checks

Before you hand over the work, confirm:

- [ ] Ideas are varied, not small tweaks of one idea
- [ ] Scoring uses the user's constraints
- [ ] Each shortlisted idea has a cheap way to test it
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
