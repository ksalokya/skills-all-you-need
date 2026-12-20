---
name: speech-transcription
description: Use when the user wants audio or video (calls, meetings, interviews, podcasts, voice notes) transcribed with speaker labels using ElevenLabs speech to text, as input for summaries, research or subtitles.
---

# Speech Transcription

**Category:** Voice & Audio (ElevenLabs)

Turn recordings into accurate, speaker-labelled text other skills can use.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Audio or video file(s)
- Language (or auto-detect)
- Number of speakers
- What the transcript is for (summary, research, subtitles, CRM notes)
- Privacy needs

## Steps

1. Confirm everyone recorded agreed to be recorded and that the file may be sent to ElevenLabs.
2. Transcribe: `python3 .claude/skills/voiceover-generator/scripts/voice.py stt <file> --diarize [--speakers N] [--language xx]` (or the connector). This writes a .json with word timings and a .txt with speaker labels.
3. Replace speaker_0 / speaker_1 with real names or roles where known.
4. Fix obvious errors in names, product terms and numbers using the product and client memory files.
5. Hand off to the next skill: meeting-summarizer, customer-interview-analysis, customer-feedback-analyzer, or subtitles for video.
6. Store the transcript in workspace/knowledge/ (feedback, research or sales) and register it.

## Output

Deliver these sections, in this order:

- **Clean transcript with speaker names**
- **Word-timed JSON**
- **Subtitles (SRT) if asked**
- **Short summary or handoff to the next skill**

## Quality checks

Before you hand over the work, confirm:

- [ ] Recording consent confirmed
- [ ] Names and key terms corrected
- [ ] Sensitive personal data removed or flagged before sharing
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Guardrails

Use the ElevenLabs connector (tools named mcp__elevenlabs__*) when connected; otherwise use `python3 .claude/skills/voiceover-generator/scripts/voice.py` with ELEVENLABS_API_KEY. ElevenLabs is a paid service: every generation uses credits. Before generating, tell the user the estimated characters or minutes and ask for their OK (`aos grant paid` or an approved step); the approval guard blocks paid calls until then. Listing voices and models is free. Clone or design a voice only from a person who gave written consent; never imitate a real person, celebrity or public figure. Tell listeners they are hearing an AI voice where the law or platform requires it.

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
