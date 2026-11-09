---
name: social-media-post-designer
description: Use when the user wants graphics or carousels for Instagram, LinkedIn, X, Facebook, or other social platforms.
---

# Social Media Post Designer

**Category:** Product & Creative Design

Create scroll-stopping posts sized and styled for each platform.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Message or content
- Platform(s)
- Brand colors and fonts
- Call to action

## Steps

1. Pick the right size: Instagram 1080x1350 (portrait) or 1080x1080, Stories/Reels 1080x1920, LinkedIn 1200x1200 or 1080x1350, X 1600x900.
2. Write a short hook (under 10 words) for the visual.
3. Design with one focal point, large readable text, and brand colors.
4. For carousels: hook slide, 3-8 value slides, CTA slide.
5. Write the caption and hashtags separately.
6. Keep text inside safe zones so platform UI does not cover it.

## Output

Deliver these sections, in this order:

- **Post visuals (SVG/HTML/PNG)**
- **Caption**
- **Hashtags**
- **Alt text**

## Quality checks

Before you hand over the work, confirm:

- [ ] Text readable on a phone
- [ ] Correct dimensions
- [ ] Alt text included
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
