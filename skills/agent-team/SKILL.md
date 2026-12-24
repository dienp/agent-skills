---
name: agent-team
description: "Use when asked to plan, revise or run a team of agents in Codex, Claude Code, Cursor or Grok Build. Propose the lowest-cost capable team within timing and quality constraints, minimize leader tokens and wait for approval before starting. Skip questions about the skill itself and edits to its files."
---

# Agent Team

Keep approval in the main chat. Until approved, inspect only what planning
requires, read-only. No delegation (including exploration), edits, checks
or task execution. Identify the client from session tools and read only
its guide. If the latest roster for this task is approved, resume
[Execution](#execution).

- [Codex](references/codex.md)
- [Claude Code](references/claude-code.md)
- [Cursor and Grok Build Agents Window](references/cursor.md)
- [Grok Build Terminal UI](references/grok-build.md)

## Proposal

Honor headcount, independence, timing and quality. Check tools, routes
and occupancy. If delegation is unavailable, offer planning or solo work.

**Size and tokens.** Compare solo, a working lead plus one worker and
larger teams. Vary the split at each size. Estimate lead and team input
and output separately through verification. Leader limits include both by
default. Count briefs, reports, reads of unchanged work, rewrites and
repairs. Use grounded ranges or qualitative tradeoffs.

- Prefer solo when handoffs outweigh overlap and independence is optional.
- Group related decisions and evidence. At stable interfaces compare
  delegating a module with parallel independent tests. Identify each
  handoff's acceptance check and repair owner.
- Justify each worker over the best smaller feasible plan by a requirement
  or net time, cost or leader token savings. Count this chat as dispatcher
  for a separate lead. Never add a lead solely to switch models.

**Models.** Honor fixed models and overrides. Choose the cheapest capable
model per role. Choose the lowest supported effort that meets quality
needs. Check permissions, tools, formats, context and judgment. Justify
premiums by need or observed failure.

Minimize cost within constraints. Price input, output, repeated context,
tools and retries at plan rates, credits or multipliers. When possible,
compare worker spend with solo cost minus remaining lead cost including
integration. Vary uncertain rates and volumes. At similar cost prefer
earlier delivery, then fewer leader tokens.

Without comparable prices mark lightweight choices **estimated**, fixed
or opaque routes **cost unknown**. Never invent savings. Check the whole
budget. Resolve conflicts or unverifiable hard limits before starting.

**Schedule.** Default ceiling of eight concurrent agents including this
chat. Honor user changes and lower host limits. Count occupied slots once.
Report free slots or mark capacity **unverified**. Include briefing,
staggered starts, slot waits, longest parallel branch, handoffs, repair
round trips, integration and checks. Count feasible overlap once. Flag
estimates and overlapping ranges. Pay for speed only on the critical path.

State goal, headcount, capacity and tradeoff. Show calculations only on
request. Use a **Proposed team** table with one row per participant
including this chat.

| Agent | Model | Responsibility | Starts | Why this model |
| --- | --- | --- | --- | --- |
| Role | Model or route | Concrete output | Approval or prerequisite | Reason and cost basis |

Summarize the key handoff in one sentence.

## Approval

For a proposal alone, stop. Otherwise ask “Do you approve this team to
start, or would you like to change any models or responsibilities?”
**End the turn and wait**, even for solo work.

Only later explicit approval of the latest roster authorizes execution.
Initial requests, questions, silence and elapsed time never count. Stop
on refusal. An edit supersedes approval, even in “go ahead, but change …”.
For any membership, model, routing or responsibility change, pause affected
work, explain why, preserve unaffected rows, show the full revision and
wait for fresh approval. Never substitute silently.

## Execution

Recheck capacity. Only the main chat dispatches approved workers and
relays a separate lead's briefs. Give each writable artifact, session and
check one owner through integration. Approval grants no extra permissions.

Prefer fresh contexts. Send goal, write scope, constraints, sources,
unknowns, permissions and checks. Forbid further delegation. Before coding
against a shared interface, both owners confirm a small runnable test.
Cover units, transitions, failures and exact values to preserve. Otherwise
agree on a checkable example. Launch ready workers alongside the lead
within capacity. Start dependent work on verified inputs.

Workers verify locally and report verdict, paths, interface changes,
results and risks. Aim for 120 words unless delivery or evidence needs
more. Preserve caveats. Keep large outputs in artifacts. Share sourced
findings once. Use completion notices or poll only for changes. Interrupt
for blockers, conflicts or decisions.

**Review by exception.** Track soft budgets for reading worker files and
total leader input and output. Estimate the next large transfer against
both. Respect hard limits. Prefer patches when changes plus matching
context are shorter than a rewrite.

Both owners run the agreed test on the delivered version. Check an
integrated user flow or representative sample early. Reuse valid checks on
unchanged inputs. Read relevant sections for failures, risks or open
questions. Expand as needed. Keep mandatory reviews and independent checks
on consequential claims. Confirm tests catch targeted faults. Before
rework verify test conditions and requirements. Report failures and
follow-ups. Resolve conflicts from primary evidence.

Keep partial results. Return a specific issue to the same worker once if
worth the delay. Send reproduction steps, expected and actual results.
Continue independent work, then retest integration. For capability gaps
propose the cheapest qualified replacement and seek [approval](#approval)
before switching.

Separate automated findings from human judgments. Report deliverables,
participants, confirmed models or routes, contributions, skipped work and
gaps.
