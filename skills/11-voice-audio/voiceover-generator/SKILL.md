---
name: voiceover-generator
description: Use when the user wants natural AI voiceovers for videos, ads, product demos, explainers, tutorials, podcasts, IVR menus or audiobooks, using ElevenLabs text to speech.
---

# Voiceover Generator

**Category:** Voice & Audio (ElevenLabs)

Turn a script into a clear, on-brand voiceover file ready to drop into a video or app.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Script (or the video it is for)
- Audience and tone
- Language and accent
- Length target
- Voice preference (stock voice, brand voice, or describe one)
- File format needed

## Steps

1. Clean the script for speech: short sentences, numbers and abbreviations written the way they are said ("₹499" as "four hundred ninety-nine rupees" if needed), no markdown.
2. Pick the voice: list voices (`voice voices` or the connector), shortlist 2-3 that fit the brand file, and make a 1-2 sentence sample of each for the user to choose.
3. Pick the model: eleven_multilingual_v2 for steady narration in many languages; eleven_v3 for the most expressive delivery (supports audio tags like [excited] or [whispers]).
4. Ask before paying: count the characters (run the command with `--dry-run`), tell the user the estimate, and wait for their OK before any generation, samples included.
5. Generate: `python3 .claude/skills/voiceover-generator/scripts/voice.py tts --file script.md --voice <name> --model <model> --out voiceover.mp3` (or the connector's text to speech tool). Long scripts are split into chunks automatically.
6. Listen-check list: mispronounced names, wrong pace, odd pauses. Fix by rewriting the line phonetically or adjusting speed/stability, then regenerate only that line.
7. Deliver the audio plus a timing sheet (line, start time, end time) so the editor can sync visuals.

## Output

Deliver these sections, in this order:

- **Final script as spoken**
- **Voice and model chosen (with why)**
- **Audio file(s)**
- **Timing sheet**
- **Cost used (characters)**
- **Pronunciation notes for next time**

## Quality checks

Before you hand over the work, confirm:

- [ ] Brand names and numbers pronounced correctly
- [ ] Length within target
- [ ] Voice is a stock, designed or consented voice, never an imitation of a real person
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
