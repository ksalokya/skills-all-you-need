---
description: Review and approve or reject a step that is waiting for a human
argument-hint: [step] [run-id]
---

1. Run `python3 orchestration/bin/aos approvals` and pick the request matching
   "$ARGUMENTS" (or list them all if no argument was given).
2. For the chosen step, read its handoff and deliverables
   (`python3 orchestration/bin/aos status <run> --json` shows the paths) and show the
   human a short summary: what will happen if approved, risks, cost, and what the
   approval also allows (deploy / publish / outreach / spend).
3. Ask: Approve, or Reject with a reason. Only the human decides.
4. Run `python3 orchestration/bin/aos approve <step> --run <run> [--note ...]` or
   `python3 orchestration/bin/aos reject <step> --run <run> --reason "..."`.
5. If a run is in progress, offer to continue it with `/orchestrate`.
