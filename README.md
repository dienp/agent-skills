# Agent Skills

[![Validate skills](https://github.com/dienp/agent-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/dienp/agent-skills/actions/workflows/validate.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Reusable workflows for **Codex** and **Claude Code**, packaged in the
[Agent Skills format](https://agentskills.io/specification).

## Agent Team

See who will do the work before any subagent starts. [Agent Team](skills/agent-team/SKILL.md)
proposes a roster with a model, a deliverable and a start condition for
each agent. Change an assignment, ask a question or approve the team.

### Install

From your project directory, run the [Skills CLI](https://github.com/vercel-labs/skills)
with Node.js and npm installed.

```sh
npx skills add dienp/agent-skills --skill agent-team --agent codex claude-code --project
```

For one client, keep only its name after `--agent`. To install for all your
projects, replace `--project` with `--global`. Choose one scope to avoid
duplicate entries. If you already have a custom skill named `agent-team`,
back it up before replacing it.

For a manual install, copy the entire [agent-team folder](skills/agent-team)
to the appropriate project directory, including its `references/` folder.

| Client | Project path | Try it |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/agent-team/` | `$agent-team Build a co-op farming game` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/agent-team/` | `/agent-team Build a co-op farming game` |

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

[See a full approval example with both clients →](examples/agent-team/README.md)

### How many agents run?

The default planning ceiling is eight agents including the main chat.
Ask for a smaller or larger team in your prompt. The skill observes lower
host limits and schedules work in waves when necessary. Available models
and tools depend on your session.

The approval step is an instruction to the assistant. Your client's
permission settings still govern tool access. Installing the skill adds
no hooks, changes no concurrency settings and requires no API keys of its
own. Running subagents uses your account's normal model allowance.

See the [Codex guide](skills/agent-team/references/codex.md) and
[Claude Code guide](skills/agent-team/references/claude-code.md) for
model selection and dispatch details.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for validation and example prompts.
Changes are recorded in the [changelog](CHANGELOG.md).

[MIT License](LICENSE)
