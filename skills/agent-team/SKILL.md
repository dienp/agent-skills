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

Honor headcount, independence, timing and quality requirements. Check
tools, routes and occupied slots. If delegation is unavailable, offer a
plan or solo proposal.

**Size and tokens.** Compare solo, a working lead with one worker and larger
teams. Try different splits at each size. Estimate leader and total usage
through verification. By default a leader limit counts input and output,
including worker reports. Weigh work saved against briefing, repeated
context, reads, review and likely repairs. Use grounded ranges or
qualitative tradeoffs.

- Prefer solo when handoffs outweigh overlap and independence is optional.
- Keep related design decisions together. At stable interfaces, compare
  splitting code with writing independent tests in parallel.
  Define failure cases and completion criteria.
- Group work sharing evidence. Justify each worker by a requirement or
  likely savings in time, cost or leader tokens after handoffs. Count
  this chat as dispatcher for a separate lead. Never add a lead solely
  to switch models.

**Models.** Choose the cheapest capable model per role. Check routes,
permissions, tools, input formats, context and judgment. Use the lowest
supported effort that meets quality needs. Honor fixed models and
overrides. Justify premiums by need or observed failure.

Minimize cost within quality and timing constraints. Price input, output,
tools and retries using plan rates, credits or multipliers. Compare worker
cost with lead savings after integration. Check break-even when rates vary
and usage estimates allow. At similar cost prefer earlier delivery, then
fewer leader tokens.

Without comparable prices label lightweight choices **estimated**, fixed or
opaque routes **cost unknown**. Never invent savings. Check the whole
budget. Resolve conflicts or unverifiable hard limits before starting.

**Schedule.** Default ceiling of eight concurrent agents including this
chat. Apply user changes and lower host limits. Count occupied slots once.
Mark unknown capacity **unverified**. Report known free slots without
guessing occupancy. Estimate briefing, staggered starts,
slot waits, the longest parallel branch, handoffs, integration and final
checks. Count only feasible overlap. Label estimates and flag overlapping
ranges. Avoid paying for speed off the critical path.

State goal, headcount, capacity and tradeoff. Keep other calculations
internal unless requested. Show a **Proposed team** table with one row
per participant including this chat.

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

Prefer fresh contexts. Send the goal, constraints, sources, missing facts,
permissions, write scope and checks. Forbid further delegation. Agree on
interfaces, units, state transitions and a shared test case. When rework
could be costly, check a representative sample early.

Have workers check locally and report verdict, paths, results and risks. Aim
for 120 words unless evidence or delivery requires more. Preserve caveats.
Keep large outputs in artifacts. Share findings once with sources. Use
completion notices or poll only for changes. Interrupt for blockers,
conflicts or decisions.

Launch ready workers within capacity alongside the lead's work.
Start dependent work on verified inputs. Keep partial results on failure.
Send a specific fix back to the same worker once if promising.
For capability gaps propose the cheapest qualified replacement and seek
[approval](#approval) before switching.

**Verify economically.** Reuse valid checks on unchanged inputs. Prefer
focused edits, targeted reads and short failure reports. Expand inspection
for missing, changed or conflicting evidence. Preserve independent checks
for consequential claims. Check that tests detect targeted failures.
Verify the integrated result against the request, including real user flows
across modules. Distinguish automated results from human judgments. Resolve
conflicts from primary evidence. Report deliverables, participants,
confirmed models or routes, contributions, skipped work and gaps.
