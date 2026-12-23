# How the agent team works

Think of it like a small company. The **founder agent** is the boss who knows the
goals and budget. The **specialist agents** each do one job. The **shared context and
execution engine** is the office: a shared notebook (memory), a task board
(workflows), an approval desk, a filing cabinet (knowledge base) and the phone
lines to outside tools (integrations).

Real-world example: you say *"Launch an invoicing app for freelancers in India,
budget 2 lakh, live by March."* The founder writes the brief and asks you to OK it.
Research checks the market, product writes the PRD, design draws the screens, the
engineering lead makes tickets, two developers build in parallel, the reviewer finds
a bug and sends it back, QA and security pass, you approve the deploy, growth's
campaign (prepared during the build) goes out after you approve it, sales contacts
the first prospects after you approve, and analytics and finance report back.

## One main folder per project

Every project starts with a main folder: `workspace/projects/<project>/`. The name comes from
`aos run ... --project <name>` (or from the goal). Each agent saves its output in its own
subfolder and the engine adds the agent's handoff note beside it:

```
workspace/projects/billbird/
├── README.md            ✓ brief  ✓ research  ✓ prd  … design  (updated automatically)
├── brief/               brief.md, HANDOFF.md
├── research/            research-report.md, HANDOFF.md
├── prd/                 prd.md, HANDOFF.md
└── design/ …
```

Later work on the same project (a new feature, a campaign) uses the same `--project` name,
so everything about one product stays in one place. In the dashboard, a finished agent gets
a green ✓ on their desk, and hovering over them lists what they finished and the files.

## When the usage quota runs out

Claude has usage limits. When one is reached mid-run, the founder runs:

```bash
aos pause --reason "Claude usage limit" --until 15:00     # or --until 2h
```

Nothing is lost: steps that were running go back to "ready", with a note to continue from
the files already in the project folder. `aos next` reports the pause, and the session-start
hook reminds every new session. Once the time passes, the next `aos next` resumes by itself,
or run `aos resume` (or press **Resume team** in the dashboard). In the office, everyone
says "bye!", walks out the front door and the lights go down until the quota is back.

## The five capabilities

### 1. Memory: every agent knows the business
`workspace/context/` holds `goals.md`, `product.md`, `client.md`, `brand.md`,
`tech-stack.md` and `decisions.md`. Every agent starts by running
`aos context`, which prints this memory plus the agent's assignment and all
earlier handoffs. A SessionStart hook reminds every new Claude Code session too.

```bash
aos remember brand "Tone: friendly, short sentences, no jargon"
aos decide "Use Postgres" --why "team knows it" --by engineering-lead-agent
```

### 2. Workflow automation: agents trigger other agents
Workflows (`orchestration/workflows/*.json`) list steps, the agent for each, and
which steps must finish first (`after`). The engine works out what is ready, so
independent steps run in parallel (backend + frontend, QA + security).

* **Handoffs:** when an agent finishes it runs `aos handoff`, which saves its
  summary and deliverables and unlocks the next agents. The next agent's context
  includes every upstream handoff.
* **Rework loops:** a reviewer, QA or security agent hands off with `--status fail`.
  The engine reopens the steps in `on_fail` (the builders), attaches the report as
  REWORK REQUESTED, and reruns everything after them. After `max_loops` tries it
  stops and asks a human.
* **Events:** `aos trigger bug.reported --detail "..."` starts the bug-fix workflow.
  Agents can fire events too (`aos handoff ... --emit feedback.received`).
  Mapping lives in `orchestration/triggers.json`.

Shipped workflows: `product-launch`, `feature-build`, `bug-fix`,
`marketing-campaign`, `sales-outreach`, `feedback-loop`, `monthly-review`,
`voice-agent-launch`.

### 3. Human approval: you approve important decisions
Two kinds of gate, set per step:

| Gate | Meaning | Examples |
|---|---|---|
| `"approval": "after"` | You review the deliverable before anyone builds on it | brief, PRD, designs, launch plan |
| `"approval": "before"` | You allow the step before it runs | deploy, publish posts, send outreach, spend |

Approving a "before" step also grants a time-limited permission (`deploy`,
`publish`, `outreach`, `spend`, `paid`, `voice-clone`). The **guard hook** checks every Bash and MCP tool
call against `orchestration/guard.json` and blocks matching actions (for example
`kubectl apply`, `git push origin main`, `mcp__gmail__send_email`) until that
permission exists. Rejecting an "after" step sends it back with your reason.

```bash
aos approvals                       # what is waiting for you
aos approve prd --note "looks good"
aos reject design --reason "add a mobile layout"
aos grant deploy --hours 1 --reason "hotfix"     # manual permission
```

The guard is only active after `aos init`. Turn it off for one session with
`AOS_GUARD=off`.

### 4. Integrations: GitHub, Figma, Slack, Gmail, Notion, Jira, LinkedIn, CRM, ElevenLabs
Agents use MCP tools when they are connected and fall back to files when they are
not (so a missing tool never blocks the team). `aos integrations` shows what is
connected. Setup: [docs/INTEGRATIONS.md](docs/INTEGRATIONS.md).

For voice, agents use the ElevenLabs connector, or the voiceover skill's `scripts/voice.py` (text to
speech, transcription, voice list) when only an API key is set.

### 5. Knowledge management: one place for everything
Every deliverable passed to `aos handoff --artifacts` is added to
`workspace/knowledge/index.json` and `workspace/knowledge/INDEX.md`. Put your own
material (call notes, feedback exports, brand files) in `workspace/knowledge/` and
register it:

```bash
aos kb add workspace/knowledge/feedback/nov-survey.csv --type feedback --title "Nov NPS survey"
aos kb search "export"
```

## Watching the team: the agent office

```bash
python3 orchestration/bin/aos ui          # opens http://127.0.0.1:8765/
python3 orchestration/bin/aos ui --demo   # plays a sample launch in a throwaway workspace
```

Or type `/dashboard` in Claude Code. The dashboard reads the same `workspace/` files the
agents write, refreshing every 2 seconds:

* **Office (3D):** every agent at a desk. Working agents type at a lit monitor, agents
  waiting for you stand with a green "!", idle ones wander to the coffee machine. Each
  handoff flies as a sheet of paper to the next desk (red when work is sent back);
  approvals land on your desk. The server rack is the engine; the whiteboard shows
  progress. Drag to move, scroll to zoom, click an agent to see its step.
* **Steps board:** the selected run, with steps that can run in parallel side by side.
  Click a step to read its task, handoff and deliverables.
* **Waiting for you:** approve or reject with a note. Rejecting needs a reason, so the
  agent knows what to change.
* **Activity, memory, knowledge:** the live log, the shared memory files and every
  indexed document.

It listens on your own computer only (127.0.0.1), and each page load gets a one-time
key, so other websites cannot approve anything. Respects reduced motion.

## Checking facts online

Skills check anything that can change against a live, official source before handing
work over, and write down when they checked. The engine stays generic: each check is a
small script inside the skill that owns it (standard library only), so a skill copied
into another project brings its check along.

| Script | Checks | Source | Also used by |
|---|---|---|---|
| `brand-name-generator/scripts/check_domains.py billbird --variants` | Is the domain registered? | RDAP (Verisign for .com/.net, IANA bootstrap for others) | |
| `dependency-vulnerability-scanner/scripts/check_deps.py scan requirements.txt` | Known vulnerabilities in packages | OSV.dev | infra security, release |
| `email-marketing/scripts/check_email_dns.py check example.com` | MX, SPF, DMARC, DKIM | Google Public DNS | cold email |
| `seo-specialist/scripts/check_site.py page https://example.com` | SEO basics and security headers | the live page | landing page, infra security, release |
| `seo-specialist/scripts/check_site.py links README.md` | Broken links | each link | blog, docs, knowledge base, release |

All of these are free. Run them as `python3 .claude/skills/<skill>/scripts/<script>`.
Every result is PASS, WARN, FAIL, INFO or UNKNOWN, with a timestamp and its source.
UNKNOWN means the source could not be reached: the result is never guessed. Add
`--json` for machine-readable output. A failed check exits with 1, so it can gate a release.

**Paid services ask first.** Anything that costs money (ElevenLabs credits, paid APIs,
ad spend) is announced with an estimated cost and waits for your yes. The guard blocks
paid ElevenLabs calls until you approve a step that grants `paid` or run
`aos grant paid --hours 1 --reason "..."`.

## Folder map

```
workspace/                    created by `aos init` (git-ignored: your business data)
  context/                    memory files + decision log
  knowledge/                  central storage + INDEX.md
  runs/<run-id>/run.json      workflow state
  runs/<run-id>/handoffs/     one handoff per step (old attempts kept)
  projects/<project>/         the project's main folder: one subfolder per step with the
                              agent's output and its HANDOFF.md, plus a README with ✓ per step
  approvals/                  requests.json, grants.json
  activity.log                everything that happened
orchestration/
  bin/aos                     the engine (Python 3, no dependencies)
  ui/index.html               the dashboard served by `aos ui`
  workflows/*.json            team processes
  triggers.json               event -> workflow
  guard.json                  actions that need approval
  integrations.json           tools and fallbacks
  templates/workspace/        starting memory files
```

## Command reference

| Command | What it does |
|---|---|
| `aos init` | Create the workspace |
| `aos workflows` | List workflows |
| `aos run <workflow> --goal "..."` | Start a run |
| `aos status [run] [--all] [--json]` | Show progress |
| `aos next [--json]` | Steps ready now, and steps waiting for you |
| `aos context [--run R --step S]` | What an agent reads first |
| `aos start <step>` | Mark a step in progress |
| `aos handoff <step> --artifacts a,b --summary-file f [--status fail] [--emit event]` | Finish a step |
| `aos approve / reject / skip <step>` | Human decisions |
| `aos cancel [run]` | Stop a run |
| `aos approvals` / `aos grant <scope>` | Approval desk |
| `aos remember <file> "fact"` / `aos decide "title"` | Memory |
| `aos kb add / list / search` | Knowledge base |
| `aos integrations` | Connected tools |
| `aos trigger <event> --detail "..."` | Start workflows from events |
| `aos ui [--demo] [--port N]` | Open the live agent office dashboard |
| `aos pause --until 15:00` / `aos resume` | Pause the team when a usage quota runs out |

All commands act on the latest open run unless you pass `--run`.

## Make it yours

* **New workflow:** copy a JSON file in `orchestration/workflows/`, change the steps.
  Run the tests to check every agent and skill name exists.
* **New agent:** copy a file in `agents/`, change it, then run `./scripts/install.sh`.
* **New skill:** copy a folder in `skills/`, change its `SKILL.md`, add it to
  `skills/catalog.json`, then run `./scripts/install.sh`.
* **Stricter or looser approvals:** edit `approval` on steps and rules in `guard.json`.
* **Tests:** `python3 -m unittest discover tests`
