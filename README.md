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

The skill checks which models the session can actually assign. A client
may list several models while requiring workers to inherit the main chat's
model. Among eligible options with the right tools, context and reasoning,
it compares expected completion costs using your plan rates or credits.
For a long report, output costs may matter more than input costs.
The comparison includes briefing, retries, review and integration.
At comparable cost it favors earlier delivery, then fewer leader tokens.

A worker can have a lower rate while increasing the final cost. The skill
compares worker spend with the leader work the assignment saves after
briefing, review and repairs. If the lead would need to rewrite the work,
keeping related decisions with one owner may be cheaper.

For example, assume two independent checks take six and seven minutes,
with two minutes for final review. The work takes nine minutes after
dispatch. Speeding up the six-minute check alone saves no delivery time.

When comparable rates are hidden, the assistant labels a lightweight choice
**estimated** or marks opaque routing **cost unknown**. It cannot guarantee
the lowest bill. You can specify a model, budget or quality requirement.
The assistant checks the whole proposal against your budget. The skill
cannot enforce a spending limit on your account.
The current chat keeps its model. Changes to approved assignments, including
upgrades after a failed attempt, require your approval.

### What happens next

For a release brief based on merged pull requests, suppose you need
parallel research and compatibility checks before a deadline, followed by
a separate fact check. A Claude Code session might propose four agents.
This example assumes an existing Opus chat and no visible plan rates.
The worker choices are estimates.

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

The lead compares working alone, pairing with one worker and using a
larger team. It also considers different ways to divide the same work.
It estimates input and output for the lead and whole team separately.
A leader token limit includes both by default. When volumes are unknown,
the lead explains the tradeoff qualitatively. Even a worker's unchanged
code can take time and tokens to review. The lead budgets for those reads
and identifies a check for each handoff. When prices are available, the
difference between solo cost and the lead's remaining cost is the budget
for delegation to break even.

For a single integrated change, the lead can build the feature while one
worker writes independent tests against a stable interface. The plan
allows time for the slower branch, handoffs and final checks. Each
additional worker needs a reason to join. Each check has an owner. Workers verify
locally and report paths, evidence and unresolved risks in about 120 words.
Longer reports are welcome when the evidence or deliverable requires them.
At a shared coding interface, both sides agree on a small runnable test
before implementation. The lead checks the integrated result early and
opens relevant source for failures, risks or unresolved questions. Required
reviews still apply. The original owner can take a reproducible issue while
the lead continues independent work.

Track total leader input and output alongside the amount of worker code
read. A full-file replacement can use up the savings from several avoided
reads. A focused patch helps when the change and its matching context are
shorter than the whole file. Internal review targets stay flexible so the
lead can investigate a risk. User-specified limits still apply.

You can request a specific size. The default ceiling is eight
concurrent agents including the main chat, subject to lower host limits.
For example, a lead and four reviewers can work with two free worker slots
by running the reviews in pairs.

Each worker uses its own context and can repeat some of the setup work.
An independent review or a faster turnaround can justify that expense.
For more on these tradeoffs, see [OpenAI's subagent guide](https://developers.openai.com/codex/subagents/)
and [Anthropic's research workflow](https://www.anthropic.com/research/multi-agent-research-system).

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
The [skill revision benchmark](benchmarks/agent-team/README.md),
[team size experiment](benchmarks/agent-team/implementation/README.md)
and [three-way Mothlight game comparison](benchmarks/agent-team/mothlight/duo/README.md)
include results and local scoring scripts. The [Mothlight handoff study](benchmarks/agent-team/mothlight/handoffs/README.md)
tests four workflow changes and compares repairs on identical copies.
The [Claude Code comparison](benchmarks/agent-team/mothlight/claude/README.md)
builds the same game with Opus alone and with one Sonnet worker.
Changes are recorded in the [changelog](CHANGELOG.md).

[MIT License](LICENSE)
