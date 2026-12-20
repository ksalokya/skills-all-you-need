---
name: ai-dubbing
description: Use when the user wants videos, podcasts, courses or ads dubbed or voiced in other languages with ElevenLabs, keeping meaning, timing and tone.
---

# AI Dubbing & Voice Localization

**Category:** Voice & Audio (ElevenLabs)

Make content sound native in another language while keeping the original's meaning and timing.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Source audio or video
- Target languages
- Whether to keep the original speaker's voice (needs consent) or use a new voice
- Glossary and brand terms
- Deadline

## Steps

1. Transcribe the source (speech-transcription skill) and mark speakers.
2. Translate for speech, not word for word: adapt idioms and examples; keep each line close to the original length so timing still fits (use the localization-translation skill's glossary rules).
3. Choose voices per speaker: a consented clone of the original speaker, or a matching stock voice.
4. Generate with ElevenLabs dubbing (connector) or line-by-line text to speech, then align each line to the original timestamps.
5. Mix: lower or replace the original voice, keep music and sound effects.
6. Have a native speaker review a sample before producing everything.

## Output

Deliver these sections, in this order:

- **Transcript and translation per language**
- **Voice mapping per speaker**
- **Dubbed audio or video files**
- **Subtitles (SRT) per language**
- **Review notes**

## Quality checks

Before you hand over the work, confirm:

- [ ] Speaker voices used with consent
- [ ] Lines fit their timing without rushed speech
- [ ] Native-speaker review done for public content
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
