---
name: performance-tester
description: Use when the user wants load tests, stress tests, or performance benchmarks, or wants to find bottlenecks before a launch or sale.
---

# Performance Tester

**Category:** Code Quality & Security

Prove the system meets its speed and capacity targets, and find what breaks first.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- System and key user journeys
- Targets (requests per second, p95/p99 latency, error rate)
- Expected peak traffic
- Test environment

## Steps

1. Define targets and a realistic traffic model (mix of journeys, ramp-up, peak).
2. Write scripts with k6, Locust, JMeter, or Gatling.
3. Run tests: baseline, load (expected peak), stress (beyond peak), soak (long duration).
4. Watch the system while testing: CPU, memory, DB connections, queues, GC, error logs.
5. Find the bottleneck and suggest fixes; rerun to confirm.

## Output

Deliver these sections, in this order:

- **Test plan**
- **Scripts**
- **Results (throughput, p50/p95/p99 latency, error rate per stage)**
- **Bottlenecks and fixes**
- **Capacity estimate**

## Quality checks

Before you hand over the work, confirm:

- [ ] Test data and environment resemble production
- [ ] Percentiles reported, not just averages
- [ ] Never load-test systems you do not own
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
