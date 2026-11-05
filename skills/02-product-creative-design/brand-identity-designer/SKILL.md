---
name: brand-identity-designer
description: Use when the user wants a logo, color palette, typography, or a brand guide for a new or existing business. For choosing the name itself, use brand-name-generator.
---

# Logo & Brand Identity Designer

**Category:** Product & Creative Design

Create a distinctive, original brand identity that fits the audience.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Business description and audience
- Brand personality (3-5 words)
- Competitors to stand apart from
- Any must-haves

## Steps

1. If there is no name yet, pick one first with the brand-name-generator skill.
2. Define brand positioning, personality, and tone of voice.
3. Explore 3 concept directions, each with a rationale.
4. For the logo: design simple, original marks (SVG) that work small, in one color, and on dark and light backgrounds.
5. Choose a palette and font pairing that fits the personality.
6. Write a short brand guide: logo usage, clear space, colors, type, voice examples.
7. Never copy or closely imitate existing logos or trademarks.

## Output

Deliver these sections, in this order:

- **Brand positioning summary**
- **3 concept directions**
- **Logo files (SVG) and variants**
- **Palette and typography**
- **Brand guide**

## Quality checks

Before you hand over the work, confirm:

- [ ] Logo is original and readable at 32px
- [ ] Works in single color
- [ ] Advise the user to run a trademark search before use
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
