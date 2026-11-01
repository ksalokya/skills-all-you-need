# skills-all-you-need

A library of 102 business skills (including ElevenLabs voice), a 17-agent team, and an orchestration engine
(`orchestration/bin/aos`) that gives the team shared memory, workflows, human
approvals, integrations, a knowledge base and a live dashboard (`aos ui`, or `/dashboard`). Skill-specific tools live in each skill's `scripts/`
folder (for example `brand-name-generator/scripts/check_domains.py`). Read `ORCHESTRATION.md` for details.

## When the user asks for business work
- For a single task, use the matching skill in `.claude/skills/`.
- For multi-step work (launch, feature, campaign, outreach, bug fix), use
  `/orchestrate <goal>`: you act as the founder agent and dispatch the specialist
  agents in `.claude/agents/`.
- Before product work, run `python3 orchestration/bin/aos context` and respect the
  memory and decision log in `workspace/context/`.

## Rules
- Never approve a step for the human. Ask, then run `aos approve` / `aos reject`.
- If the approval guard blocks a command, stop and ask. Do not work around it.
- Never invent results from integrations or analytics. Use the fallbacks.
- Check anything that can change online (the skill's own `scripts/`, or web search) and
  date it. If a source cannot be reached, report it as unknown; never guess.
- Free checks run freely. Before anything paid (paid APIs, credits such as ElevenLabs,
  ad spend), tell the user the estimated cost and ask. The guard blocks paid calls until
  they approve (`aos grant paid`).
- `workspace/` is the user's business data and is git-ignored. Do not commit it.

## Changing this repo
- Skills: edit or add `skills/<category>/<skill>/SKILL.md` directly (put any helper
  script in that skill's `scripts/` folder, standard library only), keep the same
  sections (What to ask for first, Steps, Output, Quality checks), and add the skill
  to `skills/catalog.json` and the README catalog (inside `<details>` blocks).
- Agents: edit or add `agents/<name>-agent.md` directly (frontmatter `name` and
  `description`, then the shared "How you work in the team" section).
- After adding or renaming a skill or agent, run `./scripts/install.sh` to refresh
  the `.claude/` links.
- After changing skills or workflows, run `python3 scripts/build_site.py` to refresh
  the landing page (`docs/index.html`).
- Run `python3 -m unittest discover tests` after any change. The tests
  also check that every workflow refers to real agents and skills.
