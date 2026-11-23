---
name: blog-writer
description: Use when the user wants a blog post, article, guide, or thought-leadership piece written or edited.
---

# Blog & Article Writer

**Category:** Marketing & Growth

Write useful, readable articles that serve the reader and the business.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Topic and target keyword
- Audience
- Goal and CTA
- Tone
- Sources or expertise to include

## Steps

1. Define the reader and the one thing they should take away.
2. Research the topic and check what already ranks; aim to be more useful.
3. Outline: hook, clear sections with descriptive headings, examples, conclusion with CTA.
4. Write in plain language with short paragraphs; use examples and data.
5. Add an SEO title, meta description, and internal link suggestions.
6. Fact-check claims and cite sources.
7. Confirm online: run `python3 .claude/skills/seo-specialist/scripts/check_site.py links <draft file>` so every source link works before publishing.

## Output

Deliver these sections, in this order:

- **Title options**
- **Outline**
- **Full draft**
- **Meta description**
- **Sources**

## Quality checks

Before you hand over the work, confirm:

- [ ] Original, not copied
- [ ] Facts cited
- [ ] Answers the reader's question early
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
