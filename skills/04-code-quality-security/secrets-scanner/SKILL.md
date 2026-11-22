---
name: secrets-scanner
description: Use when the user wants code, config, or git history checked for leaked API keys, passwords, tokens, or private keys.
---

# Secrets Scanner

**Category:** Code Quality & Security

Find exposed secrets and make sure leaked ones are rotated.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Repository path
- Git history access
- Known secret formats

## Steps

1. Run gitleaks, trufflehog, or detect-secrets over the working tree and full git history.
2. Check config files, .env files, CI configs, notebooks, and logs.
3. Confirm each hit is a real secret, not a placeholder.
4. For real leaks: rotate (revoke and replace) the secret first; deleting from git is not enough.
5. Move secrets to a secret manager or environment variables.
6. Add a pre-commit hook and CI check to block future leaks.

## Output

Deliver these sections, in this order:

- **Findings (file, commit, secret type, still valid?)**
- **Rotation checklist**
- **History cleanup steps if needed**
- **Prevention setup**

## Quality checks

Before you hand over the work, confirm:

- [ ] Never print full secret values in the report (mask them)
- [ ] Rotation comes before cleanup
- [ ] Prevention hook added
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
