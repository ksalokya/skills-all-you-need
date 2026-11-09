---
name: video-creator
description: Use when the user wants a video made or edited: explainer, product demo, promo, tutorial, or edits like cuts, captions, and music on existing footage.
---

# Video Creator & Editor

**Category:** Product & Creative Design

Plan and produce clear, engaging videos for the goal and platform.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Goal and audience
- Platform and length
- Footage or assets
- Script if any

## Steps

1. Write or confirm the script and a shot list (scene, visual, voice-over, on-screen text, duration).
2. Plan the hook in the first 3 seconds.
3. Assemble: cuts, transitions, B-roll, music, captions. Use tools like ffmpeg or the available video skill.
4. Add the voiceover: record it, or generate it with the voiceover-generator skill (ElevenLabs) and sync it to the shot list.
5. Add captions (most social viewing is muted) and brand elements.
6. Export in the right format: 16:9 for YouTube, 9:16 for Reels/TikTok/Shorts, 1:1 or 4:5 for feeds.

## Output

Deliver these sections, in this order:

- **Script and shot list**
- **Edited video file**
- **Caption file (SRT)**
- **Thumbnail idea**

## Quality checks

Before you hand over the work, confirm:

- [ ] Hook in first 3 seconds
- [ ] Captions accurate
- [ ] Only licensed music and footage
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
