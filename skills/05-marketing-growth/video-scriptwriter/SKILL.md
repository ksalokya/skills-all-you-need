---
name: video-scriptwriter
description: Use when the user wants a script for a YouTube video, explainer, ad, product demo, or tutorial.
---

# Video Scriptwriter

**Category:** Marketing & Growth

Write scripts that hook viewers and keep them watching to the end.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Topic and goal
- Audience
- Platform and length
- Tone
- CTA

## Steps

1. Write a hook for the first 5 seconds that promises a clear payoff.
2. Structure: hook, setup, main points (each with an example or visual), payoff, CTA.
3. Write in two columns: what is said and what is shown.
4. Make a scratch voiceover with the voiceover-generator skill to check timing before filming.
5. Use short, spoken-style sentences; read aloud to check timing (about 150 words per minute).
6. Add pattern breaks (visual changes, questions) every 20-40 seconds for long videos.

## Output

Deliver these sections, in this order:

- **Title and thumbnail ideas**
- **Two-column script**
- **Estimated runtime**
- **B-roll and on-screen text list**

## Quality checks

Before you hand over the work, confirm:

- [ ] Hook makes a clear promise
- [ ] Runtime fits the target
- [ ] CTA is single and clear
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Guardrails

Make only truthful claims, disclose sponsorships, and follow platform ad policies and privacy laws (GDPR, CAN-SPAM, DPDP).

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
