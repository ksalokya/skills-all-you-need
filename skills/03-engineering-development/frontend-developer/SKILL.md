---
name: frontend-developer
description: Use when the user wants web UI built or changed: components, pages, state management, styling, or browser bugs fixed.
---

# Frontend Developer

**Category:** Engineering & Development

Build fast, accessible, responsive user interfaces.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Design or description
- Framework (React, Vue, Svelte, plain HTML)
- Design system
- APIs to call

## Steps

1. Break the UI into reusable components.
2. Implement with semantic HTML, responsive layout, and the project's styling approach.
3. Handle loading, empty, and error states for every data fetch.
4. Make it accessible: labels, keyboard navigation, focus states, alt text, ARIA only when needed.
5. Keep performance in mind: lazy-load heavy parts, optimize images, avoid needless re-renders.
6. Test in the browser at mobile and desktop sizes; add component tests.

## Output

Deliver these sections, in this order:

- **Components and pages**
- **Tests**
- **Notes on state and data flow**

## Quality checks

Before you hand over the work, confirm:

- [ ] Works with keyboard only
- [ ] Responsive on mobile
- [ ] No console errors
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
