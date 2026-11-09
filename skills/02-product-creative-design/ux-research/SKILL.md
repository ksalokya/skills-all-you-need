---
name: ux-research
description: Use when the user wants to plan or analyze usability tests, surveys, user personas, journey maps, or other user research.
---

# UX Research

**Category:** Product & Creative Design

Learn how real users behave so design decisions rest on evidence.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Research question
- Product stage
- Users available
- Time and budget

## Steps

1. Turn the goal into specific research questions.
2. Pick the method: usability test (watch people try tasks), interviews, survey, card sort, analytics review, or diary study.
3. Write the plan: participants (5 per segment is usually enough for usability), tasks or questions, and success measures.
4. Run or analyze: record task success, time, errors, and quotes.
5. Synthesize into findings ranked by severity and frequency.
6. Build personas or journey maps only from real data.

## Output

Deliver these sections, in this order:

- **Research plan**
- **Script or survey**
- **Findings table (issue, severity, frequency, evidence)**
- **Personas or journey map if asked**
- **Recommendations**

## Quality checks

Before you hand over the work, confirm:

- [ ] Questions are neutral, not leading
- [ ] Findings cite observed behavior
- [ ] Each recommendation maps to a finding
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
