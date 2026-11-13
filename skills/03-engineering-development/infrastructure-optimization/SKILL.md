---
name: infrastructure-optimization
description: Use when the user wants to cut cloud costs, improve performance or reliability, right-size resources, or tune autoscaling.
---

# Infrastructure Optimization

**Category:** Engineering & Development

Get the same or better reliability for less money and effort.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Current architecture
- Cloud bills or usage data
- Performance and uptime targets

## Steps

1. Break down costs by service, environment, and team.
2. Find waste: idle resources, oversized instances, unattached disks, old snapshots, unused IPs.
3. Right-size based on actual CPU and memory use (look at p95, not averages).
4. Tune autoscaling and use committed-use or spot instances where safe.
5. Optimize storage tiers, data transfer, and logging volume.
6. Rank actions by savings vs. risk and effort.

## Output

Deliver these sections, in this order:

- **Cost breakdown**
- **Findings list**
- **Prioritized action plan with estimated savings**
- **Risks and rollback for each change**

## Quality checks

Before you hand over the work, confirm:

- [ ] Savings estimates show the math
- [ ] No change risks SLOs without a plan
- [ ] Quick wins listed first
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
