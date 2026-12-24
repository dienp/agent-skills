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
larger teams. Try different splits at each size. Estimate lead and team input and
output separately through verification. Leader limits count both by
default. Weigh savings against briefing, reports, review and repairs.
Budget for source reads even without edits. Use grounded ranges or
qualitative tradeoffs.

- Prefer solo when handoffs outweigh overlap and independence is optional.
- Group related design decisions and shared evidence. At stable interfaces
  compare delegating a module with parallel independent tests.
  Define a focused acceptance check per handoff.
- Justify each worker against the best smaller feasible plan by a
  requirement or likely net time, cost or leader token savings. Count
  this chat as dispatcher for a separate lead. Never add a lead solely
  to switch models.

**Models.** Choose the cheapest capable model per role. Check routes,
permissions, tools, input formats, context and judgment. Use the lowest
supported effort meeting quality needs. Honor fixed models and overrides.
Justify premiums by need or observed failure.

Minimize cost within quality and timing constraints. Price input, output,
repeated context, tools and retries at plan rates, credits or multipliers.
When estimable, compare worker spend with solo cost minus remaining
lead cost including integration. Vary uncertain rates and volumes.
At similar cost prefer earlier delivery, then fewer leader tokens.

Without comparable prices label lightweight choices **estimated**, fixed
or opaque routes **cost unknown**. Never invent savings. Check the whole
budget. Resolve conflicts or unverifiable hard limits before starting.

**Schedule.** Default ceiling of eight concurrent agents including this
chat. Apply user changes and lower host limits. Count occupied slots once.
Report known free slots. Mark unknown capacity **unverified**. Include
briefing, staggered starts, slot waits, longest parallel branch, handoffs,
integration and final checks. Count only feasible overlap. Flag estimates
and overlapping ranges. Avoid paying for speed off the critical path.

State goal, headcount, capacity and tradeoff. Show calculations only
on request. Use a **Proposed team** table with one row per participant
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

Recheck capacity. Only the main chat dispatches approved workers.
A separate lead returns briefs to it. Give each writable artifact, session
and check one owner. Approval grants no extra permissions.

Prefer fresh contexts. Send goal, constraints, sources, unknowns,
permissions, write scope and checks. Forbid further delegation. Agree on
interfaces, units, state transitions, a shared test and failure cases.
Check a representative sample early if rework is costly.

Workers check locally and report verdict, paths, interface changes,
results and risks. Aim for 120 words unless delivery or evidence needs
more. Preserve caveats. Keep large outputs in artifacts. Share findings
once with sources. Use completion notices or poll only for changes.
Interrupt for blockers, conflicts or decisions.

Launch ready workers within capacity alongside the lead's work.
Start dependent work on verified inputs. Keep partial results on failure.
Send a specific fix back to the same worker once if promising.
For capability gaps propose the cheapest qualified replacement and seek
[approval](#approval) before switching.

**Verify economically.** Reuse valid checks on unchanged inputs. Start
with contract tests, focused edits and targeted reads. Expand review
for risk, gaps or conflicts. Keep independent checks for consequential
claims. Verify integrated user flows against the request. Check that
tests catch targeted failures. If an indirect test fails, verify the
requirement before rework and report both results. Resolve conflicts
from primary evidence.

Separate automated findings from human judgments. Report deliverables,
participants, confirmed models or routes, contributions, skipped work and gaps.
