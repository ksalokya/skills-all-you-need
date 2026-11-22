---
name: sast-scanner
description: Use when the user wants static analysis of their source code for security flaws like injection, XSS, insecure crypto, or broken auth.
---

# SAST & Code Security Scanner

**Category:** Code Quality & Security

Find security weaknesses in source code before attackers do.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Codebase or files
- Language and framework
- Tools available (Semgrep, CodeQL, Bandit, ESLint security)

## Steps

1. Run available static analysis tools; if none, review manually against the OWASP Top 10.
2. Trace untrusted input (requests, files, env) to dangerous sinks (SQL, shell, HTML, file paths, deserialization).
3. Check auth and access control on every sensitive route.
4. Check crypto: no MD5/SHA1 for passwords, use strong random, no hard-coded keys.
5. Remove false positives by confirming each finding in context.
6. Rank by severity (Critical/High/Medium/Low) with CWE IDs.

## Output

Deliver these sections, in this order:

- **Findings table (severity, CWE, file:line, description, fix)**
- **Code snippets of fixes**
- **Tools and rules used**
- **Recommended CI integration**

## Quality checks

Before you hand over the work, confirm:

- [ ] Each finding is confirmed, not just tool output
- [ ] Fixes are concrete
- [ ] Severity reflects real exploitability
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Guardrails

Only scan, test, or review code and systems the user owns or is authorized to assess. Report findings with fixes; never write exploits or attack tooling.

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
