---
name: chatbot-builder
description: Use when the user wants a customer-facing AI chatbot or assistant designed, prompted, connected to a knowledge base, or evaluated.
---

# AI Chatbot Builder

**Category:** Customer Success & Support

Build a chatbot that answers well, knows its limits, and hands off to humans.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Use cases
- Knowledge sources
- Channels (website, WhatsApp, Slack)
- Escalation path
- Tone

## Steps

1. List top intents (what users ask) from real tickets.
2. Write the system prompt: role, tone, allowed topics, what to refuse, when to hand off.
3. Connect knowledge (retrieval over docs); cite sources in answers.
4. Design conversation flows for key intents, including fallbacks.
5. Add human handoff with conversation summary.
6. For phone or spoken conversations, build it as a voice agent with the voice-agent-builder skill.
7. Build an evaluation set of 30+ real questions with expected answers; test and iterate.

## Output

Deliver these sections, in this order:

- **Intent list**
- **System prompt**
- **Knowledge setup**
- **Flow diagrams**
- **Handoff rules**
- **Eval set and results**

## Quality checks

Before you hand over the work, confirm:

- [ ] Bot says "I don't know" instead of inventing
- [ ] Handoff works
- [ ] Eval pass rate measured
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
