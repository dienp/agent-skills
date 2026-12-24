# Agent Skills

[![Validate skills](https://github.com/dienp/agent-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/dienp/agent-skills/actions/workflows/validate.yml)
[![MIT license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Reusable workflows for **Codex**, **Claude Code**, **Cursor** and
**Grok Build**, packaged in the
[Agent Skills format](https://agentskills.io/specification).

## Agent Team

Give [Agent Team](skills/agent-team/SKILL.md) the task in your own words.

```text
$agent-team Migrate our billing API to v2.
```

Already described the task? Try `$agent-team Use the description above.`
Use `/agent-team` in Claude Code, Cursor and Grok Build.

**v2.0 is in development.** The lead decides how to divide the work,
when to bring in help and how to verify the result. You can give as
much or as little direction as the task needs. The [changelog](CHANGELOG.md)
covers the changes since v1.3.0.

### Planning and execution

In a client's **Plan mode**, the skill stays within the client's planning
permissions and stops after the plan. You can also ask for a plan in the
prompt. A short reply to the billing example might look like this.

> **Billing API migration plan**
>
> I’ll map the existing calls while a reviewer checks payment and refund
> coverage. Before rollout, confirm that the provider supports both
> versions side by side.
>
> 1. Compare request fields, error responses and retry behavior.
> 2. Put the v2 client behind a feature flag if both versions can coexist.
> 3. Verify payments, declines and refunds. A retry must produce one charge.
> 4. Test the rollback path before rolling out gradually.
>
> No implementation changes made.

When execution is allowed and requested, the lead can proceed through
delivery without a separate staffing discussion. To control a specific
decision, just say so.

| If you want… | Add to your task |
| --- | --- |
| A say in team formation | “Propose the team and wait for my approval before delegating.” |
| Independent verification | “Have someone who didn't write the change verify the rollback.” |
| A resource limit | “Use at most two workers at once.” |
| A priority | “Favor a quick verified result.” or “Keep token use low.” |

[More examples](examples/agent-team/README.md) show planning, end-to-end
delivery and handling missing evidence.

### How the team adapts

The lead can work directly, divide independent work or change assignments
as evidence arrives. A tightly coupled fix might stay with one person.
For a migration, one collaborator could prepare tests while another updates
the client. The lead reconciles the findings and checks the integrated result.

The [core skill](skills/agent-team/SKILL.md) points to optional guides on
[formation](skills/agent-team/references/capabilities/formation.md),
[delegation](skills/agent-team/references/capabilities/delegation.md),
[coordination](skills/agent-team/references/capabilities/coordination.md),
[integration](skills/agent-team/references/capabilities/integration.md),
[verification](skills/agent-team/references/capabilities/verification.md)
and [recovery](skills/agent-team/references/capabilities/recovery.md).
The lead can consult a guide when a decision calls for it.

### Which models can the team use?

The client supplies the available tools, models, permissions and worker
capacity. The skill has no built-in model list. A model in a catalog may
be unavailable to a worker under the current session rules. Some clients
choose the model automatically. Where the runtime model is hidden, the
lead can describe the configured route and identify what remains unknown.

See the client guides for [Codex](skills/agent-team/references/clients/codex.md),
[Claude Code](skills/agent-team/references/clients/claude-code.md),
[Cursor and Grok Build Agents Window](skills/agent-team/references/clients/cursor.md)
and [Grok Build Terminal UI](skills/agent-team/references/clients/grok-build.md).

User limits and required approvals still apply. The skill cannot grant
permissions, raise concurrency limits or enforce an account spending cap.
Workers use your account's normal model allowance.

### Install the development version

From your project directory, use the [Skills CLI](https://github.com/vercel-labs/skills)
with Node.js and npm installed. This installs from the repository's default
branch. Keep the clients you use after `--agent`.

```sh
npx skills add dienp/agent-skills --skill agent-team --agent codex claude-code cursor grok --project --copy
```

For a local checkout, replace `dienp/agent-skills` with its path.
For a manual install, copy the complete [agent-team directory](skills/agent-team/)
including `agents/` and `references/` to the appropriate destination.
When upgrading, back up local customizations and replace the old skill
directory so obsolete guides cannot linger.

| Client | Project destination | Invocation |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/agent-team/` | `$agent-team` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/agent-team/` | `/agent-team` |
| [Cursor](https://cursor.com/docs/context/skills) | `.agents/skills/agent-team/` | `/agent-team` |
| [Grok Build Agents Window](https://docs.grok.com/build/agents-window/skills) | `.agents/skills/agent-team/` | `/agent-team` |
| [Grok Build Terminal UI](https://docs.grok.com/build/features/skills-plugins-marketplaces) | `.grok/skills/agent-team/` | `/agent-team` |

The CLI example targets the Agents Window for Grok Build. For a
terminal-only project use the manual destination above.

### Lessons from Mothlight

The [verified lessons](skills/agent-team/references/lessons.md) describe
earlier work. They can suggest a check or a different division of labor.
They carry no authority over a new task.

In one modified Mothlight trial, two authors worked while an independent
grader prepared checks for about 208 seconds. The team froze the game
after **8m 54s**. The replacement grader recorded 57 passes and zero
failures across 58 planned checks. The silent fixture left sound playback
untested. All 12 layout inspections passed.

A 360-pixel-wide screenshot revealed missing text after the interaction
test passed. A late edit invalidated one signoff. All six moving runs won,
yet both stationary controls survived about 73 seconds and reached the
boss before losing. These findings suggest inspecting actual output,
matching evidence to the delivered version and tracking intermediate
outcomes. The trial had no matched comparison. The speed of the
unreleased skill remains unmeasured.

## Contributing and historical evidence

See [CONTRIBUTING.md](CONTRIBUTING.md) for package validation and
[CHANGELOG.md](CHANGELOG.md) for version history.

The following studies document earlier versions. Their prompts, results
and scoring methods belong to those versions.

- [Skill revision comparison](benchmarks/agent-team/README.md) and
  [team size experiment](benchmarks/agent-team/implementation/README.md)
- Mothlight [original study](benchmarks/agent-team/mothlight/README.md),
  [three-way comparison](benchmarks/agent-team/mothlight/duo/README.md),
  [handoff and repair trials](benchmarks/agent-team/mothlight/handoffs/README.md)
  and [Claude Code comparison](benchmarks/agent-team/mothlight/claude/README.md)

[MIT License](LICENSE)
