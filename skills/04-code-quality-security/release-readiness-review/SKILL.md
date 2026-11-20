---
name: release-readiness-review
description: Use when the user wants a go/no-go check before a release, deploy, or launch.
---

# Release Readiness Reviewer

**Category:** Code Quality & Security

Make sure a release is safe to ship and easy to roll back.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Release scope (changes, tickets)
- Test results
- Deploy plan
- Known issues

## Steps

1. Confirm scope: what is in, what is out, and feature flags.
2. Check quality gates: tests pass, coverage, security scans clean, no open blockers.
3. Check operations: migrations tested, config and secrets ready, monitoring and alerts in place, capacity checked.
4. Check rollback: plan written and tested, data changes reversible.
5. Check people: on-call assigned, support briefed, release notes ready.
6. Give a clear go / no-go with reasons.
7. Confirm online: before release run `python3 .claude/skills/dependency-vulnerability-scanner/scripts/check_deps.py scan <lock files>`; after deploy run `python3 .claude/skills/seo-specialist/scripts/check_site.py page <production url>` and `python3 .claude/skills/seo-specialist/scripts/check_site.py links <production url>`. Record the results in the go/no-go.

## Output

Deliver these sections, in this order:

- **Release checklist with status for each item**
- **Risks and mitigations**
- **Rollback plan**
- **Go/No-go decision**

## Quality checks

Before you hand over the work, confirm:

- [ ] Every no-go reason is specific
- [ ] Rollback is tested, not assumed
- [ ] Owners named for each open item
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
