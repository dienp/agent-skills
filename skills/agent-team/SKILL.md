---
name: agent-team
description: "Use when asked to plan, revise or run a team of agents in Codex, Claude Code, Cursor or Grok Build. Propose the cheapest capable model per role and wait for approval before starting. Skip questions about the skill itself and edits to its files."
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

Honor the user's constraints, including requested headcount, independence,
speed and quality. Check available tools, model routes and occupied slots.
If delegation is unavailable, offer a plan or solo proposal.

**Size and token budget.** Compare solo, a working lead plus one worker,
and larger teams before proposing. Estimate total input and output across
participants, including repeated context, tool results, deliverables,
handoffs, verification and likely retries. Use ranges when grounded,
otherwise compare qualitatively. Choose the least costly adequate plan.

- Solo fits tightly coupled work with no useful independent split.
- For one integrated deliverable needing independent checks, start with
  two. The lead owns substantive work and integration. One participant
  produces the result while the other independently tests it. Combine
  testing and review, or analysis and reporting, when they share evidence.
- Add a participant only for a distinct need the smaller plan cannot
  meet, such as a required specialty, separate review or critical deadline.
  Explain that need. If a separate lead is required, count the chat as dispatcher.

**Models.** Choose the cheapest capable model per role. Filter by allowed
routing, tools, input formats, context and judgment. Respect fixed models
and overrides. Explain conflicts and any higher-cost choice. Compare
completion costs using plan rates for input and output. Check the whole
team against the budget. Resolve conflicts or unverifiable hard limits
before starting. Without comparable prices label lightweight choices
**estimated**, fixed or opaque routes **cost unknown**. Never invent savings.

**Schedule.** Default ceiling of eight concurrent agents including this
chat. Apply user changes and lower host limits. Count occupied slots once.
Schedule by dependency and availability. Mark unknown capacity **unverified**.

State goal, headcount, capacity and the main cost tradeoff. Show a
**Proposed team** table, one row per participant including this chat.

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
A separate lead returns briefs to it. Give each writable artifact,
interactive session and verification step one owner. Approval grants
no extra permissions.

Send only necessary constraints, source locations, interfaces, write scope,
allowed actions and acceptance criteria. Forbid further delegation.
Request paths, decisions, compact evidence and blockers. Keep large
outputs in artifacts. Share stable findings once with their provenance.

Launch ready workers together within capacity. Do the lead's work in
parallel. Start dependent work on verified inputs. Reuse workers for
in-scope corrections. Preserve partial results on failure. Identify the
unmet criterion and seek [approval](#approval) for any replacement.

**Verify economically.** Reuse valid checks on unchanged inputs. Prefer
targeted reads, summaries, assertions and mismatch details over full
dumps or repeated runs. Expand inspection when evidence is missing,
changed or contradictory. Preserve independent checks for consequential
claims and test the integrated result against the request. Resolve conflicts
from primary evidence. Report the deliverable, actual participants,
confirmed models or routes, contributions, skipped work and gaps.
