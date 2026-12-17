---
name: localization-translation
description: Use when the user wants product, website, marketing, or documentation content translated and adapted for another language or culture.
---

# Localization & Translation

**Category:** Scaling & Expansion

Make content feel native, not just translated.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Source content
- Target languages and regions
- Tone and glossary
- Format (JSON, files, docs)

## Steps

1. Build a glossary of key terms and brand words (including ones not to translate).
2. Translate meaning, not word-for-word; adapt idioms, examples, and humor.
3. Adapt formats: dates, numbers, currency, addresses, units.
4. Check layout: text length growth, right-to-left languages, fonts.
5. Keep file structure and placeholders (like {name}) intact.
6. For audio and video, dub with the ai-dubbing skill instead of only adding subtitles.
7. Recommend native-speaker review for important content.

## Output

Deliver these sections, in this order:

- **Translated files**
- **Glossary**
- **Cultural notes**
- **QA checklist**

## Quality checks

Before you hand over the work, confirm:

- [ ] Placeholders and markup unchanged
- [ ] Consistent terms
- [ ] Native review flagged for legal or marketing copy
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
