---
name: talent-sourcing
description: Use when the user wants job descriptions, sourcing plans, candidate screening criteria, interview questions, or hiring pipelines.
---

# Hiring & Talent Sourcing

**Category:** Scaling & Expansion

Hire the right people fairly and quickly.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Role and level
- Must-have skills
- Budget
- Location and remote policy
- Timeline

## Steps

1. Define the role: outcomes in the first 6-12 months, must-have vs. nice-to-have skills.
2. Write an inclusive job description with salary range where possible.
3. Plan sourcing: job boards, referrals, communities, LinkedIn.
4. Create a scorecard and structured interview questions tied to the must-haves.
5. Design a fair process with a take-home or work sample sized to under a few hours.
6. Avoid screening on protected attributes; evaluate everyone on the same criteria.

## Output

Deliver these sections, in this order:

- **Role scorecard**
- **Job description**
- **Sourcing plan**
- **Interview kit**
- **Pipeline tracker**

## Quality checks

Before you hand over the work, confirm:

- [ ] Criteria job-related and consistent
- [ ] Inclusive language
- [ ] Process timeline clear to candidates
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
