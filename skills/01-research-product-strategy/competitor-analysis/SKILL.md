---
name: competitor-analysis
description: Use when the user wants to compare their product against competitors on features, pricing, positioning, strengths, and weaknesses, or find gaps to exploit.
---

# Competitor Analysis

**Category:** Research & Product Strategy

Show where each competitor is strong and weak, and where the user can win.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- User's product (or idea)
- Known competitors (or ask to find them)
- Comparison criteria that matter to buyers

## Steps

1. Identify 4-8 competitors: direct (same solution), indirect (different solution, same problem), and the "do nothing" option.
2. For each, collect: target customer, core features, pricing, positioning message, distribution channels, and recent moves.
3. Read real customer reviews (G2, Capterra, app stores, Reddit) to find what users love and hate.
4. Build a feature and pricing comparison matrix.
5. Plot positioning on two axes buyers care about (for example price vs. ease of use).
6. Identify gaps: unmet needs, underserved segments, weak spots in competitor offers.

## Output

Deliver these sections, in this order:

- **Competitor list with one-line summary each**
- **Comparison matrix**
- **Positioning map (described or drawn)**
- **Review themes per competitor**
- **Gaps and opportunities**
- **Recommended differentiation**

## Quality checks

Before you hand over the work, confirm:

- [ ] Pricing and features are current and sourced
- [ ] Review themes come from real reviews, not guesses
- [ ] Each opportunity links to evidence
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
