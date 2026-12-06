---
name: knowledge-base-generator
description: Use when the user wants FAQ pages, help center articles, or an internal knowledge base created from docs, tickets, or product knowledge.
---

# FAQ & Knowledge Base Generator

**Category:** Customer Success & Support

Answer common questions once, clearly, so customers can help themselves.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Product docs
- Support tickets or common questions
- Audience
- Help center tool

## Steps

1. Collect frequent questions from tickets, sales calls, and search logs.
2. Group into categories that match how users think.
3. Write each article: question as title, short answer first, then steps with screenshots, then related links.
4. Use plain language and consistent terms.
5. Add search keywords and internal links.
6. Set an owner and review date per article.
7. Confirm online: run `python3 .claude/skills/seo-specialist/scripts/check_site.py links <article files>` and fix or remove broken links.

## Output

Deliver these sections, in this order:

- **Category structure**
- **Articles in Markdown**
- **FAQ page**
- **Maintenance plan**

## Quality checks

Before you hand over the work, confirm:

- [ ] Answer in the first two lines
- [ ] Steps tested
- [ ] No outdated screenshots or info
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
