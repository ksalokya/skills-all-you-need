---
name: brand-name-generator
description: Use when the user wants a name for a business, product, app or brand that is SEO friendly, easy to say and spell, and checked for domain, social handle, trademark and company-registration availability.
---

# Brand Name Generator

**Category:** Product & Creative Design

Find a name people remember, can find on Google, and you can actually own.

Real-world example: "Invoicely" sounds fine, but it is a generic word, the .com is taken
and an existing trademark covers invoicing software. "Billbird" is short, unusual enough
to rank first when searched, and clear on the checks below, so it makes the shortlist.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- What the business does and for whom (one sentence)
- Countries where it will trade and register (trademark and company rules differ by country)
- Brand personality (3-5 words) and names they like or dislike
- Must-haves: length limit, a word to include or avoid, languages it must work in
- Domain needs: .com required, or a country domain (.in, .co.uk) or .ai/.io is fine
- Business type: company, sole trader, app, product line (this decides which registries to check)

## Steps

1. Write a one-line naming brief: what it does, who it serves, the feeling it should give, and where it will be used (app store, shopfront, domain, packaging).
2. Generate 30-40 candidates across naming styles, so the list is varied:
   - descriptive, which says what it does (strong for SEO, weak to protect)
   - suggestive, which hints at the benefit (the usual sweet spot)
   - compound or blended words
   - invented words
   - metaphors and borrowed words from another language
3. Quick filter to about 12: 2-3 syllables, under 12 letters if possible, passes the "radio test" (people can spell it after hearing it once), no awkward hyphens or numbers, and no rude or negative meaning in the target languages.
4. SEO check for each of the 12:
   - Search the exact name. Is the first page already full of a strong brand, a famous word or something unrelated? Then it will be hard to rank for.
   - Avoid pure generic keywords (they cannot be owned or trademarked). Prefer a distinct name, and put keywords in the tagline and domain instead, e.g. billbird.com plus "invoicing for freelancers".
   - Check the name is not easily confused with a big brand in search autocomplete.
5. Domain and handle check:
   - Look up the domains with RDAP, the registries' official lookup. Run
     `python3 .claude/skills/brand-name-generator/scripts/check_domains.py <name> [<name>...] --tlds com,net,in,io,ai --variants`.
     It asks Verisign's RDAP server (rdap.verisign.com) directly for .com and .net,
     and routes every other TLD to its own registry.
   - Without the tool, query Verisign yourself: `https://rdap.verisign.com/com/v1/domain/<name>.com`
     (use `/net/v1/` for .net). A 200 answer means taken: note the registrar, creation and expiry
     dates. A 404 means not registered.
   - Treat "not registered" as likely available, not guaranteed. Some registries (.ai, .io) return
     404 for premium or reserved names, and a lookup does not reserve anything. Confirm the price
     at a registrar before recommending.
   - Check handles on the platforms that matter: Instagram, X, LinkedIn, YouTube, TikTok, the GitHub org, and app store titles.
   - If the exact .com is taken, note good fallbacks (get-, -app, -hq, or a country domain) and whether the taken domain is in active use or parked for sale.
6. Trademark screening (a first look, not legal clearance):
   - Search the official databases for the target countries, in the classes that fit the business (for example Class 9 for software, Class 35 for business services, Class 36 for financial services, Class 42 for SaaS):
     - WIPO Global Brand Database (worldwide)
     - USPTO trademark search (United States)
     - IP India public search (India)
     - UKIPO (United Kingdom)
     - EUIPO TMview (European Union)
   - Flag exact matches and names that look or sound similar in the same or related classes.
7. Company and business-name check:
   - Check the company registry where the business will register, for example:
     - MCA name availability via the RUN service (India)
     - Companies House (United Kingdom)
     - the state's Secretary of State search (United States)
   - Note any rules on restricted words (for example "Bank", "Insurance", or "Pay" for financial firms in many countries).
8. Score the shortlist out of 5 on each test: memorable, easy to say and spell, SEO distinctiveness, domain and handles, trademark risk, company-name availability, and fit with the brand. Recommend the top 3 with reasons.
9. For the chosen name, list the next steps in order:
   - Secure the domain and handles today; they are cheap.
   - Have a trademark attorney run a full clearance search before spending on branding.
   - File the trademark.
   - Register the company name.
   - Then hand over to the brand-identity-designer skill for logo and guidelines.

## Output

Deliver these sections, in this order:

- **Naming brief**
- **Long list grouped by naming style**
- **Shortlist table: name, meaning, SEO notes, domains, handles, trademark findings, company-name status, score**
- **Top 3 recommendations with reasons and risks**
- **Next steps to secure the winner**
- **Sources and the date each check was made**

## Quality checks

Before you hand over the work, confirm:

- [ ] Every "available" claim was actually looked up (RDAP for domains) and dated, never guessed
- [ ] Trademark findings are labelled as a screening, with a clear note to get a trademark attorney's clearance before launch
- [ ] Names checked in every target country and language, including for unwanted meanings
- [ ] At least one recommended name is distinct enough to rank first when searched exactly
- [ ] No name imitates or closely resembles a well-known brand

## Guardrails

This is a screening to narrow the options, not legal advice. Availability changes daily, so state when each check was made. Do not register domains, handles, companies or trademarks for the user, or pay for anything, without their explicit approval. Never suggest names designed to ride on another brand's reputation.

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
