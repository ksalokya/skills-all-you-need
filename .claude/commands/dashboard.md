---
description: Open the live agent office dashboard (3D office, runs, approvals, activity)
argument-hint: [--demo]
---

1. Start the dashboard in the background so this session stays free:
   `python3 orchestration/bin/aos ui $ARGUMENTS` (run it as a background command).
   With `--demo` it plays a sample product launch in a throwaway workspace.
2. Read the first line it prints and give the human the address, for example
   http://127.0.0.1:8765/. It opens in their browser automatically when possible.
3. Tell them in one line what they will see: agents at their desks in a 3D office
   (typing when working, standing with a green "!" when waiting for approval), paper
   flying between desks on each handoff, and the approvals inbox on the right.
4. Approvals clicked in the dashboard are the human's own decisions. Never click or
   call the approve endpoint yourself.
