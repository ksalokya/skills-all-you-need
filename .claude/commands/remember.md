---
description: Save a fact or decision to the team's shared memory
argument-hint: <fact or decision>
---

Save this to the agent team's shared memory: **$ARGUMENTS**

- If it is a **decision** (a choice between options), run
  `python3 orchestration/bin/aos decide "<short title>" --why "<reason>" --by human`.
- Otherwise pick the right memory file (`product`, `client`, `brand`, `tech-stack`,
  `goals`, or a new topic name) and run
  `python3 orchestration/bin/aos remember <file> "<fact>"`.
- If `workspace/` does not exist yet, run `python3 orchestration/bin/aos init` first.

Confirm in one line where it was saved.
