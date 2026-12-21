---
name: voice-agent-builder
description: Use when the user wants an AI phone or web voice agent (support line, receptionist, appointment booking, lead qualification, order status) built on ElevenLabs Agents.
---

# Voice Agent Builder

**Category:** Voice & Audio (ElevenLabs)

Build a voice agent that sounds natural, answers correctly, knows its limits and hands off to a human.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Use case and caller goals
- Knowledge sources (FAQ, docs, policies)
- Languages
- Channels (web widget, phone number, app)
- Actions it may take (book, look up order)
- Escalation path and hours
- Brand voice

## Steps

1. Write the top 10 caller intents from real tickets or call logs.
2. Write the agent prompt: role, tone, what it may and may not do, how to confirm details (spell back emails and numbers), when to transfer to a human, and the AI disclosure line for the greeting.
3. Choose voice, language and a speaking style that fits the brand; keep replies short (spoken answers under ~2 sentences).
4. Attach knowledge (FAQ and docs) and only the tools it needs (calendar booking, order lookup via webhook); give tools least privilege.
5. Create the agent with the ElevenLabs connector, or give the user exact dashboard steps if it is not connected.
6. Test with 20+ scripted calls covering happy paths, unclear audio, angry callers, off-topic and "talk to a human"; record pass/fail.
7. Plan go-live: web widget or phone number, call recording consent notice, monitoring of conversations, and a weekly review of failed calls.

## Output

Deliver these sections, in this order:

- **Intent list**
- **Agent prompt**
- **Voice and settings**
- **Knowledge and tools attached**
- **Test call results**
- **Go-live checklist**
- **Monitoring plan**

## Quality checks

Before you hand over the work, confirm:

- [ ] Greeting discloses it is an AI assistant
- [ ] Human handoff works
- [ ] Outbound calls only to people who agreed to be called, and only after approval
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
