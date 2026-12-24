# Agent Skills

[![Validate skills](https://github.com/dienp/agent-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/dienp/agent-skills/actions/workflows/validate.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Reusable workflows for **Codex**, **Claude Code**, **Cursor** and
**Grok Build**, packaged in the
[Agent Skills format](https://agentskills.io/specification).

## Agent Team

See who will do the work before any subagent starts. [Agent Team](skills/agent-team/SKILL.md)
proposes the **lowest-cost team expected to meet your quality and timing needs**
and explains each choice. Change an assignment, ask a question or approve the team.
Use it to compare research findings, reconcile a spreadsheet, critique a
design, plan a launch or implement a software change.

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
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/agent-team/` | `$agent-team Draft release notes from merged PRs` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/agent-team/` | `/agent-team Review a proposal for unsupported claims` |
| [Cursor](https://cursor.com/docs/context/skills) | `.agents/skills/agent-team/` | `/agent-team Audit the checkout flow for accessibility` |
| [Grok Build Agents Window](https://docs.grok.com/build/agents-window/skills) | `.agents/skills/agent-team/` | `/agent-team Compare the two API designs` |
| [Grok Build Terminal UI](https://docs.grok.com/build/features/skills-plugins-marketplaces) | `.grok/skills/agent-team/` | `/agent-team Reconcile the two sales reports` |

**Grok Build Terminal UI** uses its own project path. For a terminal-only
project, use the manual install above. To share a single installation
between both Grok interfaces, copy the folder to
`~/.agents/skills/agent-team/`. Cursor and the Agents Window also
recognize `.cursor/skills/agent-team/`.

### How model selection works

The skill first checks which models can meet each assignment's requirements
for tools, context and reasoning. It compares the whole job, including
briefing, repeated context, retries, review and integration. A quick task
can stay with the lead. Independent work can run in parallel. At comparable
cost it favors earlier delivery, then fewer leader tokens.

For example, assume two independent checks take six and seven minutes,
with two minutes for final review. The work takes nine minutes after
dispatch. Speeding up the six-minute check alone saves no delivery time.

Workers get focused briefs and verify their work locally. Reports aim for
120 words with evidence locations, check results and unresolved risks.
Longer reports are welcome when the evidence or deliverable requires them.
The lead checks the actual outputs before delivery.

When comparable rates are hidden, the assistant labels a lightweight choice
**estimated** or marks opaque routing **cost unknown**. It cannot guarantee
the lowest bill. You can specify a model, budget or quality requirement.
The current chat keeps its model. Changes to approved assignments, including
upgrades after a failed attempt, require your approval.

### What happens next

For a release brief based on merged pull requests, a Claude Code session
might propose four agents. This example assumes an existing Opus chat and
no visible plan rates. The worker choices are estimates.

| Agent | Model | Responsibility | Starts | Why this model |
| --- | --- | --- | --- | --- |
| Editor | Opus | Define scope and assemble the brief | After approval | Current chat, fixed |
| Researcher | Haiku | List changes and link PRs | After scope is set | Bounded extraction |
| Compatibility reviewer | Sonnet | Identify breaking changes | Alongside the researcher | Trace changes across dependent APIs |
| Fact checker | Haiku | Match claims to linked PRs | After the draft | Direct source comparison |

**You:** “Use Sonnet for the fact check and ask the editor to include a migration checklist.”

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
