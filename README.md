<p align="center">
  <img src="assets/hero.svg" alt="Skills All You Need: a goal passes from the founder agent through research, product, design, build, test, release and launch, with your approval at the key steps" width="100%">
</p>

<p align="center">
  <img alt="skills: 102" src="https://img.shields.io/badge/skills-102-2F5BEA?style=for-the-badge">
  <img alt="agents: 17" src="https://img.shields.io/badge/agents-17-16233A?style=for-the-badge">
  <img alt="workflows: 8" src="https://img.shields.io/badge/workflows-8-1E8A5A?style=for-the-badge">
  <img alt="built for: Claude Code" src="https://img.shields.io/badge/built%20for-Claude%20Code-D4D9E0?style=for-the-badge">
  <img alt="voice: ElevenLabs" src="https://img.shields.io/badge/voice-ElevenLabs-000000?style=for-the-badge">
  <img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-B4541C?style=for-the-badge">
  <img alt="python: 3.9+ no deps" src="https://img.shields.io/badge/python-3.9+%20no%20deps-5B6B80?style=for-the-badge&logo=python&logoColor=white">
</p>

<p align="center">
  <a href="#-quick-start"><b>Quick start</b></a> &nbsp;|&nbsp;
  <a href="#-how-it-works"><b>How it works</b></a> &nbsp;|&nbsp;
  <a href="#-workflows"><b>Workflows</b></a> &nbsp;|&nbsp;
  <a href="#-skill-catalog"><b>All 102 skills</b></a> &nbsp;|&nbsp;
  <a href="https://ksalokya.github.io/skills-all-you-need/"><b>Landing page</b></a>
</p>

<br>

> **Give the founder agent a goal, a budget and a deadline.** Sixteen specialist agents research, design, build, test, ship and sell it, passing their work hand to hand like a relay. You approve every decision that matters.

<br>

## ⚡ Quick start

```bash
git clone https://github.com/ksalokya/skills-all-you-need
cd skills-all-you-need
claude
```

Then, inside Claude Code:

```text
/orchestrate Launch an invoicing app for freelancers. Budget 2 lakh INR, live by March.
```

The founder agent asks a few questions to fill the shared memory, picks the `product-launch` workflow and runs the team. You only step in to approve.

<table>
<tr><th align="left">You want to...</th><th align="left">Do this</th></tr>
<tr><td>Do one task, like an SEO audit</td><td>Just ask. Claude picks the matching skill, e.g. <code>seo-specialist</code></td></tr>
<tr><td>Ship one feature</td><td><code>/orchestrate Add dark mode</code></td></tr>
<tr><td>Fix a bug on autopilot</td><td><code>/trigger bug.reported Checkout returns 500 for UPI</code></td></tr>
<tr><td>Name your business or app</td><td>Ask for one. <code>brand-name-generator</code> checks SEO, domains, handles and trademarks</td></tr>
<tr><td>Check if domains are free</td><td>Part of <code>brand-name-generator</code>: RDAP, Verisign for .com/.net</td></tr>
<tr><td>Check a site, packages or email setup</td><td>Built into the skills: free checks with each skill's own script</td></tr>
<tr><td>Make a voiceover</td><td>Ask for one. Uses <code>voiceover-generator</code> with ElevenLabs</td></tr>
<tr><td>Launch an AI phone support line</td><td><code>/orchestrate Launch a Hindi + English voice support line</code></td></tr>
<tr><td>Watch the agents work</td><td><code>/dashboard</code>, or <code>python3 orchestration/bin/aos ui --demo</code> to see a sample launch</td></tr>
<tr><td>Usage quota ran out</td><td>The team pauses (<code>aos pause --until 15:00</code>), everyone goes home in the office, and work resumes where it stopped</td></tr>
<tr><td>See progress and approvals</td><td><code>/team-status</code> and <code>/approve</code></td></tr>
<tr><td>Save a fact or decision</td><td><code>/remember We only sell to Indian SMBs</code></td></tr>
<tr><td>Search past PRDs, designs, feedback</td><td><code>/kb onboarding</code></td></tr>
<tr><td>Add the team to another project</td><td><code>./scripts/install.sh --project ~/code/my-app</code></td></tr>
<tr><td>Use the skills in every project</td><td><code>./scripts/install.sh --global</code></td></tr>
</table>

Needs Claude Code and Python 3.9+. Nothing else to install.

<br>

## 🪜 Step by step

**1. Open Claude Code in the repo folder.** The skills, agents, slash commands and hooks are already in `.claude/`, so Claude Code loads them by itself. You don't need to install anything for this folder.

```bash
cd skills-all-you-need
claude
```

**2. Create the workspace (once).** This makes `workspace/`, your business data: shared memory, runs, approvals and the knowledge base. It does not add skills. Running it again never overwrites your files.

```bash
python3 orchestration/bin/aos init
```

**3. Start the office dashboard** in a second terminal and keep it running. The office only shows while this server runs, and stays empty until a run starts.

```bash
python3 orchestration/bin/aos ui          # open http://127.0.0.1:8765/
```

**4. Give the team a goal** inside Claude Code:

```text
/orchestrate Launch an invoicing app for freelancers. Budget 2 lakh INR, live by March.
```

This is what happens next:

1. Claude becomes the founder agent and asks a few questions (customer, tech stack, project name, approvals). It saves your answers to `workspace/context/`.
2. It picks a workflow (here `product-launch`) and starts a run.
3. It sends each ready step to the right agent. Each agent saves its work to `workspace/projects/<name>/` and hands off to the next one.
4. At the approval gates (PRD, design, deploy, anything paid) the run stops and asks you. Answer in the chat or in the dashboard inbox.

**5. Check on it** at any time with `/team-status`, `/approve`, `/kb <search>` or `/remember <fact>`.

**Want the skills somewhere else?** `./scripts/install.sh --global` links the skills and agents into `~/.claude/` so every project can use them. `./scripts/install.sh --project <path>` copies the whole team, engine included, into another project.

<br>

## 👀 Watch them work

```bash
python3 orchestration/bin/aos ui --demo     # or /dashboard inside Claude Code
```

<p align="center"><img src="assets/dashboard.png" alt="The agent office dashboard: a 3D office with agents at desks, a steps board, an approvals inbox and a live activity feed" width="100%"></p>

Every project gets one main folder (`workspace/projects/<name>/`) where each agent saves its output; finished agents get a green ✓ on their desk, and hovering shows what they produced.

A live 3D office: agents type at their desks while they work, take breaks in the kitchen, lounge and restroom, stand up with a green "!" when they need you, and walk over to talk each handoff through with the next agent. Approve or reject from the inbox on the right. It runs on your own computer only and refreshes every 2 seconds.

<br>

## 🧭 How it works

Think of a restaurant. **Skills** are the recipe cards, **agents** are the cooks, and the **engine** is the kitchen manager who passes plates between them and asks you before anything leaves the kitchen.

```mermaid
flowchart TB
    YOU([You]) -->|/orchestrate goal| F[Founder agent<br/>goals, budget, deadline]
    F --> R[Research] --> P[Product] --> D[Design] --> E[Engineering lead]
    E --> BE[Backend] & FE[Frontend]
    BE & FE --> CR[Reviewer]
    CR --> QA[QA] & SEC[Security]
    QA & SEC --> REL[Release]
    P --> G[Growth]
    G & REL --> SM[Social] & S[Sales]
    SM & S --> A[Analytics] --> FIN[Finance]
    CR -. fails back .-> BE
    QA -. fails back .-> FE
    class P,D,REL,SM,S gate
    classDef gate stroke:#1E8A5A,stroke-width:3px
```

<sub>Green outlines are approval gates: nothing there happens without your yes.</sub>

| | Skills | Agents | Engine |
|---|---|---|---|
| **What** | 102 how-to manuals | 17 specialists with job titles | `orchestration/bin/aos` |
| **Job** | How to do one job well | Do their part, then hand off | Memory, handoffs, approvals, knowledge |
| **Example** | `seo-specialist` | `growth-agent` | `aos next`, `aos handoff`, `aos approve` |

### What makes it a team, not a pile of prompts

| | |
|---|---|
| 🧠 **Memory** | Goals, budget, brand, tech stack and every decision live in `workspace/context/`. Every agent reads them first. |
| 🔁 **Workflow automation** | Finishing a step unlocks the next. Review, QA and security failures go back to the developers on their own. |
| ✅ **Human approval** | You sign off the PRD, designs and launch plan. Deploys, posts, outreach, ad spend, AI calls and voice cloning are blocked until you approve. |
| 🔌 **Integrations** | GitHub, Figma, Slack, Notion, Jira, HubSpot and ElevenLabs through MCP, with file fallbacks when a tool is missing. |
| 📚 **Knowledge base** | Every PRD, design, report, transcript and piece of feedback indexed in one place. |
| ⚡ **Events** | Report a bug or drop in feedback and the right workflow starts by itself. |

Full guide: **[ORCHESTRATION.md](ORCHESTRATION.md)** &nbsp;|&nbsp; Team: **[agents/README.md](agents/README.md)** &nbsp;|&nbsp; Connect tools: **[docs/INTEGRATIONS.md](docs/INTEGRATIONS.md)**

<br>

## 🔀 Workflows

| Workflow | Steps |
|---|---|
| `product-launch` | brief → research → PRD → design → tickets → backend + frontend → review → QA + security → release · growth campaign in parallel → social + sales → analytics → finance → retro |
| `feature-build` | PRD → design → tickets → backend + frontend → review → QA + security → release → announce |
| `bug-fix` | triage → fix → review → QA → release → notify customers |
| `marketing-campaign` | insights → plan → content + creative → publish → measure |
| `sales-outreach` | prospects → research → outreach → meetings → pipeline report |
| `feedback-loop` | analyse feedback → update roadmap → reply to customers |
| `voice-agent-launch` | design → build → test calls + privacy review → go live → week-one report |
| `monthly-review` | finance + KPIs + market → founder priorities |

<br>

## 🎙️ Voice with ElevenLabs

Connect ElevenLabs and the team can speak: voiceovers for videos, dubbing into other languages, call transcripts with speaker names, and phone or web voice agents.

```bash
claude mcp add --transport http elevenlabs https://api.elevenlabs.io/v1/mcp   # connector
python3 .claude/skills/voiceover-generator/scripts/voice.py tts --file script.md --voice Rachel --out launch.mp3   # or with an API key (paid: asks you first)
```

Voice cloning and AI phone calls always need your approval. Setup: [docs/INTEGRATIONS.md](docs/INTEGRATIONS.md#elevenlabs-voice).

<br>

## 📦 Skill catalog

102 skills in 11 areas. Click an area to open it. Prefer searching? Open the [landing page](https://ksalokya.github.io/skills-all-you-need/).

<!-- catalog:start -->
<details>
<summary><b>01 &nbsp;Research & Product Strategy</b> &nbsp;<sub>9 skills</sub></summary>

| Skill | Use it when |
|---|---|
| [Market Research](skills/01-research-product-strategy/market-research/SKILL.md) | The user wants to understand a market: its size, trends, customer segments, buying behavior, and key players, before building or launching a product |
| [Competitor Analysis](skills/01-research-product-strategy/competitor-analysis/SKILL.md) | The user wants to compare their product against competitors on features, pricing, positioning, strengths, and weaknesses, or find gaps to exploit |
| [Customer Pain-Point Researcher](skills/01-research-product-strategy/customer-pain-point-research/SKILL.md) | The user wants to discover the real problems, frustrations, and unmet needs of a target customer group from forums, reviews, support tickets, or interviews |
| [Idea Generation](skills/01-research-product-strategy/ideation/SKILL.md) | The user wants fresh product, feature, business, or campaign ideas, or wants to brainstorm solutions to a specific problem |
| [Product Validation](skills/01-research-product-strategy/product-validation/SKILL.md) | The user wants to test whether an idea or product is worth building, using cheap experiments, demand signals, and clear pass/fail criteria |
| [Customer Interview Analyst](skills/01-research-product-strategy/customer-interview-analysis/SKILL.md) | The user has customer interview transcripts or notes and wants themes, insights, jobs-to-be-done, and quotes pulled out, or wants an interview guide written |
| [Market Sizing](skills/01-research-product-strategy/market-sizing/SKILL.md) | The user needs TAM, SAM, and SOM estimates, or wants to know how big an opportunity is for a pitch deck or business plan |
| [Product Roadmap Planner](skills/01-research-product-strategy/product-roadmap/SKILL.md) | The user wants a product roadmap, release plan, or prioritized list of features tied to goals and timelines |
| [Pricing Strategy](skills/01-research-product-strategy/pricing-strategy/SKILL.md) | The user wants to set or change prices, design pricing tiers, choose a pricing model, or test willingness to pay |

</details>
<details>
<summary><b>02 &nbsp;Product & Creative Design</b> &nbsp;<sub>11 skills</sub></summary>

| Skill | Use it when |
|---|---|
| [Product Designer (UI/UX)](skills/02-product-creative-design/product-designer/SKILL.md) | The user wants screens, user flows, or interface designs for an app or website, or wants feedback on an existing UI |
| [UX Research](skills/02-product-creative-design/ux-research/SKILL.md) | The user wants to plan or analyze usability tests, surveys, user personas, journey maps, or other user research |
| [Wireframe Generator](skills/02-product-creative-design/wireframe-generator/SKILL.md) | The user wants low-fidelity wireframes or layout sketches for pages, screens, or flows before visual design |
| [Design System Generator](skills/02-product-creative-design/design-system-generator/SKILL.md) | The user wants a design system or style guide: colors, typography, spacing, components, and usage rules, often as design tokens or code |
| [Landing Page Designer](skills/02-product-creative-design/landing-page-designer/SKILL.md) | The user wants a landing page designed or written to convert visitors into sign-ups, leads, or buyers |
| [Logo & Brand Identity Designer](skills/02-product-creative-design/brand-identity-designer/SKILL.md) | The user wants a logo, color palette, typography, or a brand guide for a new or existing business. For choosing the name itself, use brand-name-generator |
| [Brand Name Generator](skills/02-product-creative-design/brand-name-generator/SKILL.md) | The user wants a name for a business, product, app or brand that is SEO friendly, easy to say and spell, and checked for domain, social handle, trademark and company-registration availability |
| [Social Media Post Designer](skills/02-product-creative-design/social-media-post-designer/SKILL.md) | The user wants graphics or carousels for Instagram, LinkedIn, X, Facebook, or other social platforms |
| [Infographic Designer](skills/02-product-creative-design/infographic-designer/SKILL.md) | The user wants data, a process, a comparison, or a timeline turned into a clear visual infographic |
| [Video Creator & Editor](skills/02-product-creative-design/video-creator/SKILL.md) | The user wants a video made or edited: explainer, product demo, promo, tutorial, or edits like cuts, captions, and music on existing footage |
| [Presentation & Pitch Deck Designer](skills/02-product-creative-design/pitch-deck-designer/SKILL.md) | The user wants a presentation, investor pitch deck, sales deck, or talk slides |

</details>
<details>
<summary><b>03 &nbsp;Engineering & Development</b> &nbsp;<sub>10 skills</sub></summary>

| Skill | Use it when |
|---|---|
| [Technical Architect](skills/03-engineering-development/technical-architect/SKILL.md) | The user wants a system design, architecture decision, tech stack choice, or design doc for a new system or a major change |
| [Engineering Lead & Task Breakdown](skills/03-engineering-development/task-breakdown/SKILL.md) | The user wants a feature, project, or epic broken into engineering tasks with estimates, dependencies, and order of work |
| [Backend Developer](skills/03-engineering-development/backend-developer/SKILL.md) | The user wants server-side code written or changed: APIs, business logic, background jobs, services, or data processing |
| [Frontend Developer](skills/03-engineering-development/frontend-developer/SKILL.md) | The user wants web UI built or changed: components, pages, state management, styling, or browser bugs fixed |
| [Mobile App Developer](skills/03-engineering-development/mobile-app-developer/SKILL.md) | The user wants iOS, Android, or cross-platform (React Native, Flutter) app features built, fixed, or planned |
| [Database Engineer](skills/03-engineering-development/database-engineer/SKILL.md) | The user wants database schemas designed, queries optimized, indexes added, migrations written, or a database chosen |
| [API Integration Specialist](skills/03-engineering-development/api-integration-specialist/SKILL.md) | The user wants to connect to a third-party API (payments, CRM, email, maps, AI, etc.), build webhooks, or debug an integration |
| [DevOps & Cloud Engineer](skills/03-engineering-development/devops-cloud-engineer/SKILL.md) | The user wants CI/CD pipelines, containers, Kubernetes, infrastructure as code, cloud setup, or deployment automation |
| [Infrastructure Optimization](skills/03-engineering-development/infrastructure-optimization/SKILL.md) | The user wants to cut cloud costs, improve performance or reliability, right-size resources, or tune autoscaling |
| [Documentation Generator](skills/03-engineering-development/documentation-generator/SKILL.md) | The user wants README files, API docs, code comments, architecture docs, runbooks, or onboarding guides written from code or notes |

</details>
<details>
<summary><b>04 &nbsp;Code Quality & Security</b> &nbsp;<sub>11 skills</sub></summary>

| Skill | Use it when |
|---|---|
| [Code Reviewer](skills/04-code-quality-security/code-reviewer/SKILL.md) | The user wants a pull request, diff, or file reviewed for bugs, readability, design, performance, and maintainability |
| [SAST & Code Security Scanner](skills/04-code-quality-security/sast-scanner/SKILL.md) | The user wants static analysis of their source code for security flaws like injection, XSS, insecure crypto, or broken auth |
| [Dependency Vulnerability Scanner](skills/04-code-quality-security/dependency-vulnerability-scanner/SKILL.md) | The user wants third-party packages checked for known vulnerabilities (CVEs), outdated versions, or risky licenses |
| [Secrets Scanner](skills/04-code-quality-security/secrets-scanner/SKILL.md) | The user wants code, config, or git history checked for leaked API keys, passwords, tokens, or private keys |
| [Infrastructure Security Reviewer](skills/04-code-quality-security/infrastructure-security-reviewer/SKILL.md) | The user wants cloud, Kubernetes, Terraform, Docker, or network configuration reviewed for security misconfigurations |
| [QA & Test Case Generator](skills/04-code-quality-security/test-case-generator/SKILL.md) | The user wants test cases, test plans, or acceptance criteria written for a feature, story, or API |
| [Automated Testing](skills/04-code-quality-security/automated-testing/SKILL.md) | The user wants unit, integration, or end-to-end tests written, a test framework set up, or flaky tests fixed |
| [Performance Tester](skills/04-code-quality-security/performance-tester/SKILL.md) | The user wants load tests, stress tests, or performance benchmarks, or wants to find bottlenecks before a launch or sale |
| [Bug Detection](skills/04-code-quality-security/bug-detection/SKILL.md) | The user wants code, logs, or behavior analyzed to find hidden bugs, race conditions, memory leaks, or likely failure points |
| [Bug Fixer](skills/04-code-quality-security/bug-fixer/SKILL.md) | The user reports a bug, error, crash, or failing test and wants it diagnosed and fixed |
| [Release Readiness Reviewer](skills/04-code-quality-security/release-readiness-review/SKILL.md) | The user wants a go/no-go check before a release, deploy, or launch |

</details>
<details>
<summary><b>05 &nbsp;Marketing & Growth</b> &nbsp;<sub>11 skills</sub></summary>

| Skill | Use it when |
|---|---|
| [Social Media Manager](skills/05-marketing-growth/social-media-manager/SKILL.md) | The user wants a social media plan, content calendar, posts written, or account performance reviewed |
| [Content Strategist](skills/05-marketing-growth/content-strategist/SKILL.md) | The user wants a content strategy, editorial plan, topic clusters, or a plan to use content for growth |
| [SEO Specialist](skills/05-marketing-growth/seo-specialist/SKILL.md) | The user wants keyword research, on-page SEO, technical SEO audits, or a plan to rank higher in search |
| [Blog & Article Writer](skills/05-marketing-growth/blog-writer/SKILL.md) | The user wants a blog post, article, guide, or thought-leadership piece written or edited |
| [Video Scriptwriter](skills/05-marketing-growth/video-scriptwriter/SKILL.md) | The user wants a script for a YouTube video, explainer, ad, product demo, or tutorial |
| [Short-Form Video Creator](skills/05-marketing-growth/short-form-video-creator/SKILL.md) | The user wants TikTok, Instagram Reels, or YouTube Shorts ideas, scripts, or edits |
| [Email Marketing](skills/05-marketing-growth/email-marketing/SKILL.md) | The user wants email campaigns, newsletters, drip sequences, or automations written and planned |
| [Google Ads Manager](skills/05-marketing-growth/google-ads-manager/SKILL.md) | The user wants Google Ads campaigns planned, written, audited, or optimized (Search, Performance Max, Display, YouTube) |
| [Meta Ads Manager](skills/05-marketing-growth/meta-ads-manager/SKILL.md) | The user wants Facebook or Instagram ad campaigns planned, created, audited, or optimized |
| [Growth Hacking & Experimentation](skills/05-marketing-growth/growth-experimentation/SKILL.md) | The user wants growth ideas, an experiment backlog, A/B tests, or a funnel analysis to find where users drop off |
| [Influencer Outreach](skills/05-marketing-growth/influencer-outreach/SKILL.md) | The user wants to find creators, plan an influencer campaign, or write outreach messages to influencers |

</details>
<details>
<summary><b>06 &nbsp;Sales & Lead Generation</b> &nbsp;<sub>11 skills</sub></summary>

| Skill | Use it when |
|---|---|
| [Lead Researcher](skills/06-sales-lead-generation/lead-researcher/SKILL.md) | The user wants detailed research on a specific company or contact before reaching out: their business, needs, triggers, and decision makers |
| [Prospect Finder](skills/06-sales-lead-generation/prospect-finder/SKILL.md) | The user wants lists of companies or contacts that match their ideal customer profile |
| [Lead Qualification](skills/06-sales-lead-generation/lead-qualification/SKILL.md) | The user wants leads scored or qualified, a qualification framework set up, or discovery questions written |
| [Cold Email Writer](skills/06-sales-lead-generation/cold-email-writer/SKILL.md) | The user wants cold emails or outbound sequences written to start conversations with prospects |
| [LinkedIn Outreach](skills/06-sales-lead-generation/linkedin-outreach/SKILL.md) | The user wants LinkedIn connection requests, DMs, or a social-selling plan written |
| [Proposal Generator](skills/06-sales-lead-generation/proposal-generator/SKILL.md) | The user wants a sales proposal, quote, statement of work, or RFP response written |
| [Sales Pitch Creator](skills/06-sales-lead-generation/sales-pitch-creator/SKILL.md) | The user wants a sales pitch, elevator pitch, demo script, or talk track |
| [Meeting Preparation](skills/06-sales-lead-generation/meeting-prep/SKILL.md) | The user has an upcoming sales or business meeting and wants a briefing, agenda, and talking points |
| [Follow-Up Manager](skills/06-sales-lead-generation/follow-up-manager/SKILL.md) | The user wants follow-up messages written, follow-up cadences planned, or stalled deals re-engaged |
| [CRM Manager](skills/06-sales-lead-generation/crm-manager/SKILL.md) | The user wants a CRM set up, cleaned, structured, or reported on (HubSpot, Salesforce, Pipedrive, Zoho, or sheets) |
| [Negotiation Assistant](skills/06-sales-lead-generation/negotiation-assistant/SKILL.md) | The user is preparing for a business negotiation (deal, contract, pricing, vendor, salary) and wants strategy and talking points |

</details>
<details>
<summary><b>07 &nbsp;Customer Success & Support</b> &nbsp;<sub>9 skills</sub></summary>

| Skill | Use it when |
|---|---|
| [Customer Support Agent](skills/07-customer-success-support/customer-support/SKILL.md) | The user wants customer tickets, emails, or chats answered, support macros written, or a support process set up |
| [AI Chatbot Builder](skills/07-customer-success-support/chatbot-builder/SKILL.md) | The user wants a customer-facing AI chatbot or assistant designed, prompted, connected to a knowledge base, or evaluated |
| [Customer Onboarding Assistant](skills/07-customer-success-support/customer-onboarding/SKILL.md) | The user wants an onboarding flow, welcome sequence, checklist, or guide that gets new customers to value fast |
| [FAQ & Knowledge Base Generator](skills/07-customer-success-support/knowledge-base-generator/SKILL.md) | The user wants FAQ pages, help center articles, or an internal knowledge base created from docs, tickets, or product knowledge |
| [Customer Feedback Analyzer](skills/07-customer-success-support/customer-feedback-analyzer/SKILL.md) | The user wants surveys, NPS comments, reviews, or support tickets analyzed for themes, sentiment, and actions |
| [Churn Prediction](skills/07-customer-success-support/churn-prediction/SKILL.md) | The user wants to find customers at risk of cancelling, build a churn score, or understand why customers leave |
| [Customer Retention Strategist](skills/07-customer-success-support/customer-retention/SKILL.md) | The user wants strategies, programs, or campaigns to keep customers longer and increase renewals and expansion |
| [Review & Testimonial Manager](skills/07-customer-success-support/review-testimonial-manager/SKILL.md) | The user wants to collect, manage, or respond to customer reviews and testimonials, or build case studies |
| [Feature Request Analyzer](skills/07-customer-success-support/feature-request-analyzer/SKILL.md) | The user wants feature requests collected, deduplicated, prioritized, or linked to customers and revenue |

</details>
<details>
<summary><b>08 &nbsp;Business Operations</b> &nbsp;<sub>10 skills</sub></summary>

| Skill | Use it when |
|---|---|
| [Project Manager](skills/08-business-operations/project-manager/SKILL.md) | The user wants a project planned, tracked, or reported: scope, timeline, owners, risks, and status updates |
| [Task Prioritization](skills/08-business-operations/task-prioritization/SKILL.md) | The user has too many tasks and wants them ranked, scheduled, or cut down |
| [Sprint Planner](skills/08-business-operations/sprint-planner/SKILL.md) | The user wants a sprint planned: goal, backlog selection, capacity, and story estimates |
| [Resource Allocation](skills/08-business-operations/resource-allocation/SKILL.md) | The user wants people, budget, or time assigned across projects, or wants to fix over-allocation |
| [Meeting Summarizer](skills/08-business-operations/meeting-summarizer/SKILL.md) | The user shares a meeting transcript, recording notes, or rough notes and wants a summary, decisions, and action items |
| [Workflow Automation Builder](skills/08-business-operations/workflow-automation-builder/SKILL.md) | The user wants a repetitive process automated with tools like Zapier, Make, n8n, scripts, or APIs |
| [SOP Generator](skills/08-business-operations/sop-generator/SKILL.md) | The user wants a standard operating procedure, checklist, or process document written |
| [Contract & Proposal Reviewer](skills/08-business-operations/contract-reviewer/SKILL.md) | The user wants a contract, agreement, NDA, SOW, or proposal reviewed for risks, unclear terms, or missing clauses |
| [Invoice & Billing Assistant](skills/08-business-operations/invoice-billing-assistant/SKILL.md) | The user wants invoices created, billing tracked, payment reminders written, or a billing process set up |
| [Freelancer Time Tracker](skills/08-business-operations/freelancer-time-tracker/SKILL.md) | The user wants time tracked and analyzed across clients and projects, or a timesheet turned into an invoice |

</details>
<details>
<summary><b>09 &nbsp;Finance & Business Intelligence</b> &nbsp;<sub>8 skills</sub></summary>

| Skill | Use it when |
|---|---|
| [Expense Tracker](skills/09-finance-business-intelligence/expense-tracker/SKILL.md) | The user wants business expenses recorded, categorized, analyzed, or cut |
| [Revenue Analytics](skills/09-finance-business-intelligence/revenue-analytics/SKILL.md) | The user wants revenue analyzed: trends, sources, MRR/ARR, cohorts, or revenue by product, customer, or channel |
| [Profitability Analyzer](skills/09-finance-business-intelligence/profitability-analyzer/SKILL.md) | The user wants profit margins analyzed by product, client, project, or channel, or wants to know what makes or loses money |
| [Cash-Flow Forecaster](skills/09-finance-business-intelligence/cash-flow-forecaster/SKILL.md) | The user wants a cash-flow forecast, runway calculation, or scenario plan for the next weeks or months |
| [Subscription Management](skills/09-finance-business-intelligence/subscription-management/SKILL.md) | The user wants to manage subscription business metrics (plans, renewals, failed payments, upgrades) or audit their own software subscriptions |
| [Pricing & Margin Optimizer](skills/09-finance-business-intelligence/pricing-margin-optimizer/SKILL.md) | The user wants to improve margins through pricing, discount policy, or cost changes |
| [Business KPI Dashboard](skills/09-finance-business-intelligence/kpi-dashboard/SKILL.md) | The user wants business KPIs defined and a dashboard built for sales, marketing, product, finance, or the whole company |
| [Financial Report Generator](skills/09-finance-business-intelligence/financial-report-generator/SKILL.md) | The user wants monthly or quarterly financial reports, P&L summaries, investor updates, or board finance packs |

</details>
<details>
<summary><b>10 &nbsp;Scaling & Expansion</b> &nbsp;<sub>8 skills</sub></summary>

| Skill | Use it when |
|---|---|
| [Partnership Discovery](skills/10-scaling-expansion/partnership-discovery/SKILL.md) | The user wants to find, evaluate, or approach potential business partners, integrations, resellers, or co-marketing allies |
| [Affiliate Program Manager](skills/10-scaling-expansion/affiliate-program-manager/SKILL.md) | The user wants an affiliate or referral program designed, launched, or optimized |
| [Hiring & Talent Sourcing](skills/10-scaling-expansion/talent-sourcing/SKILL.md) | The user wants job descriptions, sourcing plans, candidate screening criteria, interview questions, or hiring pipelines |
| [Competitor Monitoring](skills/10-scaling-expansion/competitor-monitoring/SKILL.md) | The user wants ongoing tracking of competitor changes: pricing, features, hiring, funding, messaging, or reviews |
| [New Market Expansion Researcher](skills/10-scaling-expansion/market-expansion-research/SKILL.md) | The user wants to evaluate entering a new country, region, or customer segment |
| [Localization & Translation](skills/10-scaling-expansion/localization-translation/SKILL.md) | The user wants product, website, marketing, or documentation content translated and adapted for another language or culture |
| [Product Expansion Strategist](skills/10-scaling-expansion/product-expansion-strategy/SKILL.md) | The user wants to plan new products, product lines, add-ons, or adjacent markets to grow revenue from existing strengths |
| [Business Automation Architect](skills/10-scaling-expansion/business-automation-architect/SKILL.md) | The user wants an end-to-end view of which business processes to automate, with which tools or AI agents, and in what order |

</details>
<details>
<summary><b>11 &nbsp;Voice & Audio (ElevenLabs)</b> &nbsp;<sub>4 skills</sub></summary>

| Skill | Use it when |
|---|---|
| [Voiceover Generator](skills/11-voice-audio/voiceover-generator/SKILL.md) | The user wants natural AI voiceovers for videos, ads, product demos, explainers, tutorials, podcasts, IVR menus or audiobooks, using ElevenLabs text to speech |
| [Voice Agent Builder](skills/11-voice-audio/voice-agent-builder/SKILL.md) | The user wants an AI phone or web voice agent (support line, receptionist, appointment booking, lead qualification, order status) built on ElevenLabs Agents |
| [AI Dubbing & Voice Localization](skills/11-voice-audio/ai-dubbing/SKILL.md) | The user wants videos, podcasts, courses or ads dubbed or voiced in other languages with ElevenLabs, keeping meaning, timing and tone |
| [Speech Transcription](skills/11-voice-audio/speech-transcription/SKILL.md) | The user wants audio or video (calls, meetings, interviews, podcasts, voice notes) transcribed with speaker labels using ElevenLabs speech to text, as input for summaries, research or subtitles |

</details>
<!-- catalog:end -->

<br>

## 🗂️ Repository layout

```
skills/<area>/<skill>/SKILL.md   102 skills, some with a scripts/ folder for their own checks
agents/*.md                      17 Claude Code subagents
orchestration/                   the engine: aos, dashboard (aos ui), workflows, triggers, guard
tests/                           engine, skill script and repo consistency tests
.claude/                         slash commands, hooks, and links so Claude Code finds everything
docs/                            website: landing page and aos walkthrough (GitHub Pages)
assets/                          README graphics
scripts/install.sh               install globally or into another project
workspace/                       your business data, created by `aos init`, never committed
```

<br>

## 🛡️ Safety

Security skills only scan code and systems you own. Sales and marketing skills follow anti-spam, privacy and ad-platform rules. Finance and contract skills give analysis, not professional advice. Voice skills use only stock, designed or consented voices. When you use the agent team, nothing is deployed, published, sent, called or paid for without your approval.

## 📄 License

[MIT](LICENSE) © 2026 [ksalokya](https://github.com/ksalokya). Use it, change it and ship it, for free or commercially. Just keep the copyright notice and give credit with a link back to [this repo](https://github.com/ksalokya/skills-all-you-need).

<p align="center"><sub>Made by <a href="https://github.com/ksalokya">ksalokya</a> · Built for <a href="https://docs.claude.com/en/docs/claude-code/overview">Claude Code</a></sub></p>
