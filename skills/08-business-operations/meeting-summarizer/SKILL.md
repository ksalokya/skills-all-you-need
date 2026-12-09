---
name: meeting-summarizer
description: Use when the user shares a meeting transcript, recording notes, or rough notes and wants a summary, decisions, and action items.
---

# Meeting Summarizer

**Category:** Business Operations

Capture what was decided and who does what by when.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Transcript, notes, or a recording
- Attendees
- Meeting purpose

## Steps

1. If you only have a recording, transcribe it first with the speech-transcription skill (speaker labels on).
2. Read the whole transcript before summarizing.
3. Write a short summary of the discussion.
4. List decisions made.
5. List action items: owner, task, due date.
6. List open questions and parking-lot items.
7. Format for sharing (email, Slack, Notion).

## Output

Deliver these sections, in this order:

- **Summary (3-5 bullets)**
- **Decisions**
- **Action items table**
- **Open questions**

## Quality checks

Before you hand over the work, confirm:

- [ ] Every action has an owner
- [ ] Decisions not confused with ideas
- [ ] Nothing invented beyond the transcript
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
