---
description: Fire a business event that starts a workflow automatically (bug.reported, feedback.received, ...)
argument-hint: <event> <details>
---

1. Read `orchestration/triggers.json` and match the first word of "$ARGUMENTS" to an
   event (or infer the closest one from the details, e.g. a bug report means `bug.reported`).
2. If the event carries customer feedback, save the raw text to
   `workspace/knowledge/feedback/` and register it with `aos kb add <file> --type feedback`.
3. Run `python3 orchestration/bin/aos trigger <event> --detail "<details>"`.
4. Tell the human which workflow started, then offer to drive it with `/orchestrate`.
