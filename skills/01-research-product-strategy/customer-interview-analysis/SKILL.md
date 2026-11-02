---
name: customer-interview-analysis
description: Use when the user has customer interview transcripts or notes and wants themes, insights, jobs-to-be-done, and quotes pulled out, or wants an interview guide written.
---

# Customer Interview Analyst

**Category:** Research & Product Strategy

Turn raw interview notes into clear, evidence-backed insights.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Transcripts or notes
- Research goal
- Interviewee details (role, segment)

## Steps

1. If you have recordings, transcribe them with the speech-transcription skill first.
2. If no interviews exist yet, write a guide with open, past-behavior questions ("Tell me about the last time you...").
3. Read each transcript and tag key moments: pains, goals, current tools, triggers, objections, willingness to pay.
4. Cluster tags across interviews into themes.
5. Write insights as "Customers [do X] because [Y], which means [Z]".
6. Pull the best supporting quotes for each insight.

## Output

Deliver these sections, in this order:

- **Interview summary table (who, segment, key points)**
- **Themes with frequency**
- **Insights with quotes**
- **Jobs-to-be-done statements**
- **Recommended next steps**

## Quality checks

Before you hand over the work, confirm:

- [ ] Insights count how many interviewees support them
- [ ] Quotes are verbatim
- [ ] Leading questions are flagged
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
