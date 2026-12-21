# The agent team

17 Claude Code subagents that work as one team. The **founder-agent** understands the
goals, budget, deadlines and business context. The specialists do the work. The
**shared context and execution engine** (`orchestration/bin/aos`) passes context and
deliverables between them, so nobody works in isolation.

```mermaid
flowchart TB
    F["Product Owner / AI Founder<br/><small>goals, budget, deadlines, business context</small>"]
    subgraph TEAM[" "]
      direction LR
      R[Research<br/><small>find opportunities</small>] --> P[Product<br/><small>write the PRD</small>]
      P --> D[Design<br/><small>create experiences</small>]
      D --> E[Engineering Lead<br/><small>break down tasks</small>]
      E --> BE[Backend Dev] & FE[Frontend Dev]
      BE & FE --> CR[Reviewer]
      CR --> QA[QA<br/><small>validate output</small>] & SEC[Security<br/><small>check risks</small>]
      QA & SEC --> REL[Release<br/><small>deploy</small>]
      P --> G[Growth<br/><small>acquire customers</small>]
      G & REL --> SM[Social Media] & S[Sales<br/><small>find customers</small>]
      SM & S --> A[Analytics<br/><small>conversion, revenue</small>]
      A --> FIN[Finance<br/><small>track profitability</small>]
      CR -. fail .-> BE
      QA -. fail .-> BE
      SEC -. fail .-> FE
    end
    ENG["Shared Context & Execution Engine<br/><small>memory · tasks · files · GitHub · feedback · approvals · analytics</small>"]
    F --> TEAM --> ENG
    ENG -. context + handoffs .-> TEAM
```

## Members

| Agent | Role | Main deliverable |
|---|---|---|
| `founder-agent` | Leads the team, fills memory, decides trade-offs | brief, retro |
| `research-agent` | Finds and validates opportunities | research report |
| `product-agent` | Writes the PRD and roadmap | PRD |
| `design-agent` | Creates experiences and visuals | design spec, mockups |
| `engineering-lead-agent` | Technical design, tickets, bug triage | tech design, tickets |
| `backend-dev-agent` | Builds backend features, fixes rework | code, PR |
| `frontend-dev-agent` | Builds UI and mobile features | code, PR |
| `reviewer-agent` | Reviews code; fails to send fixes back | code review |
| `qa-agent` | Validates against acceptance criteria | QA report |
| `security-agent` | Scans code, deps, secrets, infra | security report |
| `release-agent` | Deploys after approval, can roll back | release notes |
| `growth-agent` | Launch campaign, content, ads, experiments | launch plan |
| `social-media-agent` | Posts and publishes after approval | social posts |
| `sales-agent` | Prospects, outreach, CRM | prospects, outreach |
| `analytics-agent` | Conversion and revenue tracking | metrics report |
| `finance-agent` | Budget, margins, runway | finance review |
| `customer-success-agent` | Support, voice agents, feedback, retention | feedback analysis, voice agent |

## How they pass work along

Every agent follows the same protocol (written at the bottom of each agent file):

1. `aos context --run <run> --step <step>` loads shared memory, the assignment,
   every earlier agent's handoff, and any rework requests.
2. The agent loads the skills listed in its file and does the work.
3. `aos handoff <step> --artifacts ... --summary-file ...` saves deliverables, adds
   them to the knowledge base and unlocks the next agents. `--status fail` sends a
   report back to the builders automatically (up to the loop limit).

To change an agent, edit its file here. To add one, copy an existing file, then run
`./scripts/install.sh` so Claude Code finds it.
