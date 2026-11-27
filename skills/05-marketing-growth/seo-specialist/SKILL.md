---
name: seo-specialist
description: Use when the user wants keyword research, on-page SEO, technical SEO audits, or a plan to rank higher in search.
---

# SEO Specialist

**Category:** Marketing & Growth

Help the right people find the site through search.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Website or pages
- Target audience and market
- Competitors
- Analytics/Search Console data if available

## Steps

1. Research keywords by intent (informational, commercial, transactional), volume, and difficulty.
2. Map one primary keyword per page; avoid two pages fighting for the same term.
3. On-page: title (under 60 characters), meta description, H1, headings, internal links, image alt text, schema markup.
4. Technical: crawlability, sitemap, robots.txt, page speed (Core Web Vitals), mobile, canonical tags, broken links.
5. Content gaps: topics competitors rank for that the site does not cover.
6. Prioritize fixes by impact and effort.
7. Confirm online: run `python3 .claude/skills/seo-specialist/scripts/check_site.py page <url>` on each key page (title, description, H1, canonical, noindex, Open Graph, image alt text) and `python3 .claude/skills/seo-specialist/scripts/check_site.py links <url>` for broken links. Base the audit on these live results, not assumptions.

## Output

Deliver these sections, in this order:

- **Keyword map**
- **On-page recommendations per page**
- **Technical audit findings**
- **Content gap list**
- **90-day plan**

## Quality checks

Before you hand over the work, confirm:

- [ ] Recommendations follow search engine guidelines (no keyword stuffing or link schemes)
- [ ] Intent matches page type
- [ ] Quick wins identified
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
