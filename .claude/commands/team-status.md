---
description: Show the agent team's runs, pending approvals and next steps
argument-hint: [run-id]
---

Run these and summarise the result for the human in plain words (what is done,
what is running, what is waiting for them):

1. `python3 orchestration/bin/aos status --all`
2. `python3 orchestration/bin/aos status $ARGUMENTS`
3. `python3 orchestration/bin/aos approvals`

If something waits for approval, offer to walk them through it with `/approve`.
