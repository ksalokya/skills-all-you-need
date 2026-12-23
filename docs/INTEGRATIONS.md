# Connecting your tools

Agents talk to outside tools through **MCP servers** (MCP = Model Context Protocol, a
standard way for AI tools to call other apps). When a tool is connected, an agent
uses it (for example, the backend agent opens a GitHub pull request). When it is not,
the agent writes the result to a file for you instead, so nothing breaks.

## Quick start

```bash
cp .mcp.json.example .mcp.json      # .mcp.json is git-ignored
export GITHUB_PAT=ghp_...           # GitHub personal access token
claude                              # then type /mcp to sign in to each server
python3 orchestration/bin/aos integrations
```

You can also add servers with `claude mcp add` (add `--scope user` to use them in
every project). Servers added at user level work too; `aos integrations` only lists
the ones in the project's `.mcp.json`.

## Servers

| Tool | How to connect | Used by |
|---|---|---|
| GitHub | `https://api.githubcopilot.com/mcp/` with a token (in the example file) | engineering, developers, reviewer, security, release |
| Figma | `claude mcp add --transport http figma https://mcp.figma.com/mcp`, then sign in via `/mcp` | design, frontend |
| Slack | Easiest: `/plugin install slack` (official plugin, handles sign-in). Server: `https://mcp.slack.com/mcp`. Your Slack admin must allow it | founder, release, social media, customer success |
| Notion | `https://mcp.notion.com/mcp`, sign in via `/mcp` | founder, product, research |
| HubSpot (CRM) | `https://mcp.hubspot.com`. Create an MCP auth app in HubSpot first (Development → MCP auth apps) | sales, customer success, analytics |
| Jira / Confluence | Atlassian's remote MCP server; get the current URL from Atlassian's docs | engineering lead, QA |
| Linear | Linear's remote MCP server; see Linear's docs | engineering lead, QA |
| Gmail | No official server from Google at the time of writing. Use a trusted community or gateway server, or let agents write drafts for you | sales, growth, customer success |
| LinkedIn | No official server. Agents write posts and messages for you to send | sales, social media |
| Analytics / payments | Use your provider's MCP server (for example PostHog or Stripe), or give agents a CSV export | analytics, finance |
| ElevenLabs (voice) | `https://api.elevenlabs.io/v1/mcp`, sign in via `/mcp`. Fallback: the voiceover skill's `scripts/voice.py` with an API key. See below | design, growth, social media, sales, research, customer success |

Always check the provider's own documentation for the current address. Only install
servers you trust: a server can read and change data in that tool.

## ElevenLabs (voice)

ElevenLabs turns text into lifelike speech, speech into text, and runs AI voice
agents for phone and web. Real-world example: the growth agent writes a 60-second
product video script, and the voiceover-generator skill turns it into an MP3 in your
brand voice in under a minute.

There are two ways to connect. You can use either or both.

**1. Connector (recommended).** ElevenLabs hosts the server, you sign in with your
ElevenLabs account, and there is nothing to install. It covers speech, voices and
creating and managing voice agents.

```bash
claude mcp add --transport http elevenlabs https://api.elevenlabs.io/v1/mcp
# then inside Claude Code: /mcp -> elevenlabs -> Authenticate
```

If your ElevenLabs workspace stores data in a specific region, use that region's
address instead: EU `https://api.eu.residency.elevenlabs.io/v1/mcp`, India
`https://api.in.residency.elevenlabs.io/v1/mcp`, Singapore
`https://api.sg.residency.elevenlabs.io/v1/mcp`. The older local server
(`uvx elevenlabs-mcp`) is deprecated; do not use it for new setups.

**2. Voice tool (works without the connector, and in scripts).** Create an API key
in ElevenLabs (Developers → API keys), then:

```bash
export ELEVENLABS_API_KEY=sk_...
python3 .claude/skills/voiceover-generator/scripts/voice.py voices                               # pick a voice
python3 .claude/skills/voiceover-generator/scripts/voice.py tts --file script.md --voice Rachel --out voiceover.mp3
python3 .claude/skills/voiceover-generator/scripts/voice.py tts "Namaste! Welcome." --language hi --model eleven_v3 --out hi.mp3
python3 .claude/skills/voiceover-generator/scripts/voice.py stt sales-call.mp3 --diarize --out sales-call.json
python3 .claude/skills/voiceover-generator/scripts/voice.py tts --file long.md --out x.mp3 --dry-run   # see size before paying
```

Optional settings: `ELEVENLABS_VOICE` (default voice), `ELEVENLABS_MODEL` (default
`eleven_multilingual_v2`; `eleven_v3` is the most expressive), and
`ELEVENLABS_BASE_URL` (regional API, for example `https://api.eu.residency.elevenlabs.io`).
Long scripts are split into chunks automatically. Every generation uses paid ElevenLabs
credits, so agents show you the `--dry-run` estimate and wait for your OK; the guard blocks
paid calls until you approve.

**Rules the team follows:** only stock, designed or consented voices (never imitate a
real person); disclose AI voices where required; AI outbound calls need the `outreach`
permission and voice cloning needs the `voice-clone` permission, so the guard blocks
them until you approve.

## Naming

The engine recognises a tool by its server name in `.mcp.json` (see `match` in
`orchestration/integrations.json`). If you name a server differently, add the name
there. Agents look for tools named `mcp__<server-name>__*`.

## Safety

Sending, posting, merging and spending through these tools is blocked by the approval
guard until you approve the related step (see `orchestration/guard.json`).
