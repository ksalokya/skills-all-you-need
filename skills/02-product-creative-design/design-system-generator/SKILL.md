---
name: design-system-generator
description: Use when the user wants a design system or style guide: colors, typography, spacing, components, and usage rules, often as design tokens or code.
---

# Design System Generator

**Category:** Product & Creative Design

Create a consistent set of reusable styles and components so every screen looks and works the same.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Brand (logo, colors, personality)
- Platforms
- Tech stack (CSS, Tailwind, React, Figma)

## Steps

1. Define tokens: color palette (primary, neutral, semantic success/warning/error), typography scale, spacing scale (for example 4/8px steps), radius, shadows.
2. Check color contrast for text on every background.
3. Specify core components: button, input, select, checkbox, card, modal, toast, table, navigation. Include states (default, hover, focus, disabled, error).
4. Write usage rules: when to use each component and common mistakes.
5. Export tokens as JSON/CSS variables and components in the user's stack.

## Output

Deliver these sections, in this order:

- **Token file (JSON or CSS variables)**
- **Component specs with states**
- **Usage guidelines**
- **Example page using the system**

## Quality checks

Before you hand over the work, confirm:

- [ ] All text/background pairs meet contrast
- [ ] Every component has focus and disabled states
- [ ] Tokens are used, not hard-coded values
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
