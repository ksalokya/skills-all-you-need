---
name: growth-experimentation
description: Use when the user wants growth ideas, an experiment backlog, A/B tests, or a funnel analysis to find where users drop off.
---

# Growth Hacking & Experimentation

**Category:** Marketing & Growth

Find and test the highest-leverage ways to grow, one experiment at a time.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Product and funnel stages
- Current metrics
- Growth goal
- Team capacity

## Steps

1. Map the funnel (for example AARRR: Acquisition, Activation, Retention, Referral, Revenue) with current numbers.
2. Find the biggest drop-off or opportunity.
3. Generate experiment ideas and score them with ICE (Impact, Confidence, Ease).
4. Write each test: hypothesis, change, metric, sample size, duration, success threshold.
5. Run, analyze for statistical significance, and log learnings.

## Output

Deliver these sections, in this order:

- **Funnel with metrics**
- **Experiment backlog with ICE scores**
- **Test plan for top experiments**
- **Results log**

## Quality checks

Before you hand over the work, confirm:

- [ ] Hypothesis written before testing
- [ ] Sample size enough to detect the effect
- [ ] One main change per test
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
