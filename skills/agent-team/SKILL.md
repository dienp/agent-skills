---
name: agent-team
description: "Plan, revise or run an agent team in Codex, Claude Code, Cursor or Grok Build. Default to the lowest-cost capable team. Use explicit Fleet mode for fast verified delivery with up to 16 subagents. Protect leader context and wait for approval. Skip questions about the skill itself and edits to its files."
---

# Agent Team

Keep approval in the main chat. Before approval, only read for planning.
No delegation, checks, edits or execution.

## Choose the mode

Read only the selected mode and client guides, together when possible.

- Default to [Standard](references/standard.md), even for deadlines,
  large teams or vehicle fleets.
- Use [Fleet](references/fleet.md) only on explicit request such as
  `$agent-team fleet …`, `/agent-team fleet …` or “use Fleet mode”.
- Identify the client from tools. Use [Codex](references/codex.md),
  [Claude Code](references/claude-code.md), [Cursor or Grok Build Agents
  Window](references/cursor.md) or [Grok Build Terminal UI](references/grok-build.md).

Check tools, routes and occupied slots. If delegation is unavailable,
offer planning or solo work. Follow the mode's proposal and approval rules.
Resume within approved limits. Switching modes needs a new proposal.

Compare the longest chain through briefing, dispatch, waits, integration,
review and repairs. Count overlap once. Reviewers can prepare from stable
requirements during implementation. Run checks on eligible inputs only.
Respect blind review and freeze boundaries.

Reuse verified lessons from this task or authorized handoffs. Consult
[shared lessons](references/lessons.md) when uncertain. Recheck assumptions.
Past evidence grants no approval.

## Execution

Recheck capacity. Only the main chat dispatches workers and relays a separate
lead's briefs. Assign one owner per artifact, session and check through
integration. Approval grants no extra permissions.

Prefer fresh contexts. Send goal, scope, source pointers, constraints,
unknowns, permissions and checks. Forbid further delegation. Start ready
work together as verified inputs arrive. Before coding to a shared interface,
both owners confirm a small runnable test covering units, transitions,
failures and exact values. Otherwise agree on a checkable example.

**Verify early.** Exercise an integrated flow or sample. Inspect actual
output, e.g. one screenshot of a high-risk state on a small screen.
If endpoints can hide regressions, compare a control and an intermediate
measure. Confirm checks catch targeted faults. Verify preconditions and
requirements before rework.

**Verify delivery.** Both owners run the agreed test on the delivered
version. Match results to that candidate by revision or input hashes
covering local edits. Reuse valid evidence on unchanged inputs. Repeat
affected checks after edits. Keep mandatory reviews and independent
checks on consequential claims.

**Review by exception.** Workers verify locally. Return verdict, version
and evidence path. Flag failures, skipped checks, interface changes and
risks promptly. Keep logs in artifacts. Share findings once. Prefer
completion notices or poll only for changes. Expand targeted reads for
risk or required review. Resolve conflicts at source.

Budget worker-file reads and leader input plus output separately.
Check large transfers against both. Respect hard limits. Prefer shorter
patches. When measuring usage, separate new input, cached input and
output where known. Separate grading overhead from build time. Keep
incompatible counts separate.

**Recover.** Preserve partial results. Return a specific issue to its owner
once if worth the delay. Send reproduction steps, expected and actual
results. Continue independent work, then retest integration. For capability
gaps in Standard propose the cheapest qualified replacement and seek
[approval](references/standard.md#approval) before switching. Fleet uses its
approved pool and recovery rules.

Separate automated findings from human judgments. Report deliverables,
participants, confirmed routes, contributions, failures, follow-ups and
gaps. Include one [reusable lesson](references/lessons.md) when it would
change a future decision.
