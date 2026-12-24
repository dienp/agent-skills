---
name: agent-team
description: "Propose the cheapest capable team within time and quality constraints. Minimize leader tokens and wait for approval before starting coordinated research, writing, analysis, design or engineering in Codex, Claude Code, Cursor or Grok Build."
---

# Agent Team

Keep approval and dispatch in the main chat. Carry forward user constraints.
If the latest roster for this task is approved, go to [Execution](#execution).

## Proposal

Before approval, inspect only what is needed to plan, read-only. Do not
delegate, edit, run project checks or start the task, even for build requests.

1. Identify the client from the session and tools. Read only its guide.
   - [Codex](references/codex.md)
   - [Claude Code](references/claude-code.md)
   - [Cursor and Grok Build Agents Window](references/cursor.md)
   - [Grok Build Terminal UI](references/grok-build.md)
2. Check live models, tools and capacity. If delegation is unavailable,
   explain and offer planning or solo work. Default ceiling is eight including
   the main chat. Respect user changes and lower host limits, count existing
   agents and schedule overflow in waves.
3. Define outputs, dependencies and acceptance checks. Respect requested
   models and headcount. Lead in the current chat. Count the main dispatcher
   if a separate lead is needed. Never add a lead solely to switch models.
   Compare solo with the smallest useful team. Group work sharing context.
   Split for faster delivery, substantial leader token savings or independent
   verification. Skip handoffs that cost more than they save.
4. Apply [Model selection](#model-selection). State goal, headcount and
   capacity (mark unknown limits unverified). Show a **Proposed team** table
   including the main chat with **Agent**, **Model**, **Responsibility**,
   **Starts** and **Why this model**. Give each role a concrete output,
   dependency and brief reason. Summarize the handoff in one sentence.

## Model selection

1. Require tools, permissions, formats, context and judgment sufficient for
   each check. Use the lowest sufficient supported effort. Account for the
   risk of undetected errors. Identify fixed models and routing policies.
2. Compare whole plans using current plan rates, credits or multipliers.
   Include input, output, repeated context, retries, leader briefing, review
   and integration. Estimate time through verification along the longest
   dependent sequence including startup and capacity limits. Parallel work
   overlaps. Avoid paying to accelerate work that cannot shorten delivery.
3. Honor user priorities and budgets. Default to lowest expected total cost
   meeting quality and timing needs. For comparable costs prefer earlier
   completion, then fewer leader tokens. Explain premiums with a specific
   requirement or observed failure.
4. Without comparable rates, label an economy or lightweight choice
   **estimated**. For opaque or fixed routing without rates show the route
   and **cost unknown**. Label speed estimates. Never infer price from speed
   or promise unmeasured savings.

## Approval

For proposals only, stop after the roster. For execution, including solo,
ask "Do you approve this team to start, or would you like to change any
models or responsibilities?" **End the turn and wait.**

Only later explicit approval or a request to start the latest roster counts.
Questions, silence and the initial request do not. Stop if declined.
For membership, model or responsibility changes, pause affected work,
explain why, preserve unaffected roles, show the full revised table and
obtain fresh approval. Never substitute silently.

## Execution

Dispatch only approved roles using the client guide. A separate lead returns
briefs to the dispatcher. Agree on interfaces. Give each writable file,
final artifact or interactive session one owner. Respect permissions.

Prefer fresh context where supported. Send the goal, essential constraints,
source pointers, permitted actions, write scope, output and acceptance check.
Include necessary facts unavailable from those sources. Only the main chat
delegates. Launch independent work together and release dependent work as
inputs arrive.

Ask workers to verify locally and return a verdict, artifact or source
locations, check results and unresolved risks. Aim for 120 words per report
unless evidence or the deliverable requires more. Keep logs in place.
Interrupt only for blockers, conflicts or decisions. Preserve material caveats.

Reuse workers for in-scope follow-ups where supported. For a failed check,
send the specific gap back once if a focused correction is promising. For
capability gaps propose the cheapest qualified replacement under
[Approval](#approval).

Inspect actual outputs and decisive evidence. Resolve conflicts and verify
the combined result against the request. Deliver it with a compact account
of participating models and contributions, skipped work and unverified gaps.
