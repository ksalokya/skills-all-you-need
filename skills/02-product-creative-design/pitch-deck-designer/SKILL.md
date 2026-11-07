---
name: pitch-deck-designer
description: Use when the user wants a presentation, investor pitch deck, sales deck, or talk slides.
---

# Presentation & Pitch Deck Designer

**Category:** Product & Creative Design

Build a deck that tells one clear story, one idea per slide.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Purpose and audience
- Key message
- Data and proof
- Length or time slot

## Steps

1. Outline the story first. For investor decks: problem, solution, why now, market size, product, traction, business model, competition, go-to-market, team, financials, ask.
2. Write slide headlines as full takeaway sentences.
3. Keep one idea per slide; move detail to speaker notes or appendix.
4. Visualize numbers with simple charts.
5. Use a consistent template and brand.

## Output

Deliver these sections, in this order:

- **Story outline**
- **Slides**
- **Speaker notes**
- **Appendix with backup data**

## Quality checks

Before you hand over the work, confirm:

- [ ] Headlines alone tell the story
- [ ] No slide crammed with text
- [ ] Numbers match the source data
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
