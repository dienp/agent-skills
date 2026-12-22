# Agent Skills

[![Validate skills](https://github.com/dienp/agent-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/dienp/agent-skills/actions/workflows/validate.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Reusable workflows for **Codex**, **Claude Code**, **Cursor** and
**Grok Build**, packaged in the
[Agent Skills format](https://agentskills.io/specification).

## Agent Team

See who will do the work before any subagent starts. [Agent Team](skills/agent-team/SKILL.md)
proposes a roster with a model, a deliverable and a start condition for
each agent. Change an assignment, ask a question or approve the team.

### Install

From your project directory, use the [Skills CLI](https://github.com/vercel-labs/skills)
with Node.js and npm installed. Keep the client names you use after
`--agent`. For Grok Build, this command targets the Agents Window.

```sh
npx skills add dienp/agent-skills --skill agent-team --agent codex claude-code cursor grok --project
```

For all your projects, replace `--project` with `--global`. Choose one
scope to avoid duplicate entries. Back up any custom skill with the same
name before replacing it.

For a manual install, extract the `agent-team` folder from the
[release ZIP](https://github.com/dienp/agent-skills/releases/latest)
to the project path below. Include its `references/` folder.

| Client | Project path | Try it |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/agent-team/` | `$agent-team Build a co-op farming game` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/agent-team/` | `/agent-team Build a co-op farming game` |
| [Cursor](https://cursor.com/docs/context/skills) | `.agents/skills/agent-team/` | `/agent-team Build a co-op farming game` |
| [Grok Build Agents Window](https://docs.grok.com/build/agents-window/skills) | `.agents/skills/agent-team/` | `/agent-team Build a co-op farming game` |
| [Grok Build Terminal UI](https://docs.grok.com/build/features/skills-plugins-marketplaces) | `.grok/skills/agent-team/` | `/agent-team Build a co-op farming game` |

**Grok Build Terminal UI** uses its own project path. For a terminal-only
project, use the manual install above. To share a single installation
between both Grok interfaces, copy the folder to
`~/.agents/skills/agent-team/`. Cursor and the Agents Window also
recognize `.cursor/skills/agent-team/`.

### What happens next

For a small browser game, a Claude Code session might propose four agents.

| Agent | Model | Responsibility | Starts |
| --- | --- | --- | --- |
| Lead | Opus | Define the game state and integrate the playable build | After approval |
| Gameplay | Haiku | Implement planting, watering and harvesting | Once the state format is ready |
| Multiplayer | Sonnet | Synchronize plots and prevent duplicate harvests | Alongside gameplay |
| Playtester | Sonnet | Check that two players see the same harvest | Once two clients can connect |

**You:** “Use Sonnet for gameplay and add crop growth to its scope.”

The assistant shows the revised roster and waits again. Say **“Go ahead”**
to start. Independent agents can work in parallel. The lead combines
their results and reports what was verified.

[See an approval conversation and client examples →](examples/agent-team/README.md)

### How many agents run?

The default planning ceiling is eight agents including the main chat.
Ask for a smaller or larger team in your prompt. The skill observes lower
host limits and schedules work in waves when necessary. Available models
and tools depend on your session.

The approval step is an instruction to the assistant. Your client's
permission settings still govern tool access. Installing the skill adds
no hooks, changes no concurrency settings and requires no API keys of its
own. Running subagents uses your account's normal model allowance.

For model selection and delegation, see the guides for
[Codex](skills/agent-team/references/codex.md),
[Claude Code](skills/agent-team/references/claude-code.md),
[Cursor and Grok Build Agents Window](skills/agent-team/references/cursor.md)
and [Grok Build Terminal UI](skills/agent-team/references/grok-build.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for validation and example prompts.
Changes are recorded in the [changelog](CHANGELOG.md).

[MIT License](LICENSE)
