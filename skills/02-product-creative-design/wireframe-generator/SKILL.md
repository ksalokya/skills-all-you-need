---
name: wireframe-generator
description: Use when the user wants low-fidelity wireframes or layout sketches for pages, screens, or flows before visual design.
---

# Wireframe Generator

**Category:** Product & Creative Design

Quickly lay out structure and content so the team can agree before polishing.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Page or screen purpose
- Content and features needed
- Device sizes

## Steps

1. List the content blocks the page needs, in priority order.
2. Arrange blocks in a simple grayscale layout (boxes, placeholder text, labels).
3. Show desktop and mobile versions if both matter.
4. Annotate each block: what it does and where it links.
5. Produce as ASCII/markdown layout, simple HTML with gray boxes, or SVG, whichever fits the user's tool.

## Output

Deliver these sections, in this order:

- **Content priority list**
- **Wireframe per screen (desktop and mobile)**
- **Annotations**
- **Navigation map**

## Quality checks

Before you hand over the work, confirm:

- [ ] No colors or final visuals, only structure
- [ ] Most important content is above the fold
- [ ] Every interactive element is labeled
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
