---
name: short-form-video-creator
description: Use when the user wants TikTok, Instagram Reels, or YouTube Shorts ideas, scripts, or edits.
---

# Short-Form Video Creator

**Category:** Marketing & Growth

Create punchy vertical videos built for the first second and the replay.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Brand and audience
- Goal
- Available footage or talent
- Trends of interest

## Steps

1. Generate ideas from formats that work: tip, myth vs. fact, before/after, behind-the-scenes, reaction, mini-story.
2. Script for 15-60 seconds: hook in the first 1-2 seconds, one idea, fast payoff, loop or CTA.
3. Plan shots in 9:16 with on-screen captions.
4. Edit with quick cuts, captions, and licensed or platform-library audio; for faceless videos use an AI voiceover from the voiceover-generator skill.
5. Write caption and hashtags; plan posting times and a series format.

## Output

Deliver these sections, in this order:

- **Idea list**
- **Scripts with shot notes**
- **Edited video or edit plan**
- **Captions and hashtags**

## Quality checks

Before you hand over the work, confirm:

- [ ] Hook in the first 2 seconds
- [ ] Captions burned in
- [ ] Audio licensed for commercial use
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
