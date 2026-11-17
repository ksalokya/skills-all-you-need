---
name: infrastructure-security-reviewer
description: Use when the user wants cloud, Kubernetes, Terraform, Docker, or network configuration reviewed for security misconfigurations.
---

# Infrastructure Security Reviewer

**Category:** Code Quality & Security

Find risky infrastructure settings and fix them with least privilege.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- IaC files or cloud configs
- Cloud provider
- Compliance needs (PCI-DSS, SOC 2, ISO 27001)

## Steps

1. Run tools like Checkov, tfsec, kube-bench, kube-score, Trivy config, or Prowler.
2. Check IAM: no wildcard permissions, no long-lived keys, roles scoped to need.
3. Check network: no open 0.0.0.0/0 on admin ports, private subnets for data stores.
4. Check data: encryption at rest and in transit, public buckets, backups.
5. Check Kubernetes: no privileged pods, run as non-root, network policies, resource limits.
6. Map findings to the compliance framework if required.
7. Confirm online for anything public: run `python3 .claude/skills/seo-specialist/scripts/check_site.py page <public url>` to check HTTPS and security headers (HSTS, Content-Security-Policy, X-Content-Type-Options, clickjacking protection), and `python3 .claude/skills/dependency-vulnerability-scanner/scripts/check_deps.py scan <lock files>` for vulnerable packages.

## Output

Deliver these sections, in this order:

- **Findings table (resource, issue, severity, fix)**
- **Fixed IaC snippets**
- **Compliance mapping**
- **Prioritized remediation plan**

## Quality checks

Before you hand over the work, confirm:

- [ ] Fixes are in code, not console clicks
- [ ] Severity reflects exposure
- [ ] No fix breaks production without a rollout plan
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
