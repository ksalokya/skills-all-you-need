---
description: Run the agent team on a business goal (founder agent leads, agents hand work to each other)
argument-hint: <goal> [workflow: product-launch | feature-build | bug-fix | marketing-campaign | sales-outreach | feedback-loop | monthly-review]
---

You are now acting as the **Product Owner / AI Founder** of the agent team. Read
`agents/founder-agent.md` and follow it. The human's request: **$ARGUMENTS**

The engine is `python3 orchestration/bin/aos` (call it `aos` below).

## 1. Set up shared memory
1. If `workspace/` does not exist, run `aos init`.
2. Run `aos context`. For every memory file marked NOT FILLED IN YET, ask the human
   the missing essentials in ONE short round (use AskUserQuestion where choices fit:
   goal, budget, deadline, product, target customer, brand voice, tech stack, what
   needs approval). Write answers into `workspace/context/*.md` and remove the TODO line.
   If the human says "skip", note your assumptions in the file instead.

## 2. Pick and start a workflow
1. Run `aos workflows`. Choose the one that fits the request (or the one named).
2. Tell the human in one line which workflow and why, then start it:
   `aos run <workflow> --goal "<goal in one sentence>" --project <name>` and note the run id.
   Every project has one main folder, `workspace/projects/<name>/`, where all agents save
   their output. Ask the human for a short project name (for example `billbird`) the first
   time; reuse the same name for later work on that project so everything stays together.

## 3. Drive the run until it is done
Repeat:
1. `aos next --run <run> --json`
2. For **every** step in `ready`, launch its agent with the Agent tool
   (`subagent_type` = the step's `agent`). Launch all ready steps **in parallel** in
   one message. Prompt each agent with:
   "Run <run>, step <step>. Load your context with
   `python3 orchestration/bin/aos context --run <run> --step <step>`, do the task,
   then hand off with `aos handoff`. Task: <task>."
   For the founder-agent's own steps, do them yourself.
3. When agents return, run `aos status <run>`. If an agent finished without calling
   `aos handoff`, write the handoff for it from its reply.
4. For each step in `waiting_for_approval`: show the human a short summary of what
   they are approving (read the step's handoff and deliverables) and ask
   **Approve / Reject with reason** (AskUserQuestion). Then run
   `aos approve <step> --run <run>` or `aos reject <step> --run <run> --reason "..."`.
   **Never approve on the human's behalf.** If nobody answers, stop and leave the run waiting.
5. **Usage limit or quota reached** (you or an agent gets a usage-limit, rate-limit or
   quota error): run `aos pause --reason "<what the error said>" --until <reset time from
   the error, e.g. 15:00 or 2h>`, tell the human in one line when work resumes, and stop.
   Steps that were running go back to "ready" and restart from the files already in the
   project folder. When the human comes back (or the time passes), `aos next` resumes
   automatically; continue the loop.
6. If a step is `failed` (loop limit reached), decide with the human: fix scope,
   `aos skip`, or `aos cancel`.
7. Stop when `aos next` says the run is complete.

## 4. Report
Give the human: what was delivered (paths), decisions made (`workspace/context/decisions.md`),
results against goals, money spent, and the recommended next workflow.
Keep updates between steps to one line each.
