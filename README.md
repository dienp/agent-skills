# Agent Skills

[![Validate skills](https://github.com/dienp/agent-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/dienp/agent-skills/actions/workflows/validate.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Reusable workflows for **Codex**, **Claude Code**, **Cursor** and
**Grok Build**, packaged in the
[Agent Skills format](https://agentskills.io/specification).

## Agent Team

[Agent Team](skills/agent-team/SKILL.md) proposes a plan and waits for
your approval before anyone starts. Use it to compare research findings,
reconcile a spreadsheet, critique a design or implement a software change.

**New in [v1.3.0](CHANGELOG.md#130--2026-12-24)** · Choose
[Standard or Fleet](#choose-standard-or-fleet) and see
[what the latest benchmark taught us](#lessons-from-mothlight).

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

For a manual install, extract the complete `skills/agent-team/` folder
from the [v1.3.0 ZIP](https://github.com/dienp/agent-skills/archive/refs/tags/v1.3.0.zip)
to the project path below. Keep `references/` with the skill. It contains
the separate Standard, Fleet and client guides.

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

### Choose Standard or Fleet

**Standard** is the default. Choose it when you want the least expensive
plan expected to meet your deadline and quality requirements, or when
you want to approve each change of assignment.

**Fleet** prioritizes the earliest verified finish. Choose it when work
can proceed in parallel and you want the lead to adapt within agreed
limits. Request it explicitly with `$agent-team fleet` in Codex or
`/agent-team fleet` in Claude Code, Cursor and Grok Build.

```text
$agent-team fleet Update the API, client and docs. Check backward compatibility.
```

| Decision | [Standard](skills/agent-team/references/standard.md) | [Fleet](skills/agent-team/references/fleet.md) |
| --- | --- | --- |
| Optimize for | Lowest feasible cost, then earlier verification and fewer leader tokens | Earliest verified finish, then less leader work and lower total cost |
| Concurrent agents | Default ceiling of eight including the leader | Up to 16 workers plus the leader |
| Approve | Exact roster, models and responsibilities | Strategy, worker limit, model pool and other bounds |
| Change the team | Review and approve a revised roster | Resize, reassign or replace workers within approved limits |
| Lead | Can own substantial work | Coordinates workers, delegates integration and reviews exceptions |

Both modes respect host limits, permissions and budgets. Reviewers and
integrators count toward the worker limit. A host with four total slots
including this chat can run at most three workers. Fleet pauses affected
work and asks before exceeding approved limits. Switching modes requires
a new proposal.

**When does Fleet help?** In a [fictional planning exercise](benchmarks/agent-team/fleet/README.md#paired-decision-test),
two modules needed an independent integration check. With a 15-minute
deadline, Standard picked a 13-minute plan for 3 credits. Fleet picked
a 7-minute plan for 9 credits. A 4-credit cap led both to the same
13-minute plan. Paying for a faster worker on the shorter branch would
have made no difference to delivery.

[See a Fleet approval and recovery example](examples/agent-team/README.md#fleet-example).

### Lessons from Mothlight

In one [modified Mothlight trial](benchmarks/agent-team/mothlight/fleet.md),
two workers built the game while a third prepared independent checks.
The first submission was frozen after **8m 54s**. The replacement grader
then recorded 57 passes and zero failures across 58 planned checks.
The silent fixture left sound playback untested. All 12 layout inspections
passed. The original fixture and grader were unavailable, and there was
no matched Standard run. This trial cannot establish a general speedup.

Both modes apply the [lessons](skills/agent-team/references/lessons.md).

- **Prepare checks early.** About 208 seconds of grader preparation
  overlapped development. The grader only saw the game after submission.
- **Inspect the output.** A passing interaction test missed text that
  was absent from a 360-pixel-wide upgrade screen. One screenshot showed
  the owner what to fix.
- **Match evidence to the version.** A late edit left one signoff stale.
  Record the revision or input hashes with each result and repeat affected
  checks before delivery.
- **Look beyond win counts.** All six moving runs won. Both stationary
  controls lost, yet survived about 73 seconds and reached the boss.
  Those milestones reveal more about difficulty than the two losses alone.
- **Keep leader reports short.** Send a verdict, tested version and evidence
  link. Surface problems immediately. When measuring usage, separate new
  input, cached input and output. Historical visible-text counts and session
  counters measure different things.

A handoff can carry a verified observation, supporting evidence and a
suggested check into either mode. Recheck it against the current task.
Past approvals never carry over.

### How Standard selects models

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

### Standard approval example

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

### How Standard sizes a team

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
additional worker needs a reason to join. Each check has an owner.
At a shared coding interface, both sides agree on a small runnable test
before implementation. Workers verify locally. The lead checks integration
early and can return a reproducible issue to its owner while independent
work continues. Required reviews still apply.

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
