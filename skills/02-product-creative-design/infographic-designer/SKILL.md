---
name: infographic-designer
description: Use when the user wants data, a process, a comparison, or a timeline turned into a clear visual infographic.
---

# Infographic Designer

**Category:** Product & Creative Design

Turn complex information into one easy-to-scan visual.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Data or information
- Audience
- Format (social, blog, print)
- Brand style

## Steps

1. Find the single main message.
2. Choose the structure: statistics, process steps, comparison, timeline, or hierarchy.
3. Pick the right chart for each data point (bar for comparing, line for trends, icons for counts).
4. Lay out top to bottom with a headline, sections, and a source line.
5. Use few colors, consistent icons, and big numbers for key stats.

## Output

Deliver these sections, in this order:

- **Infographic (SVG or HTML, export-ready)**
- **Source list**
- **Alt text summary**

## Quality checks

Before you hand over the work, confirm:

- [ ] Charts are honest (axes start at zero for bars)
- [ ] Sources cited
- [ ] Main message clear in 5 seconds
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
