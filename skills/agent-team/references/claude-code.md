# Claude Code

## Before proposing

Use the built-in Agent tool for subagents within the current session.
This workflow does not require the experimental Agent Teams feature.
Check available roles, model choices and tool permissions. If the session
does not expose live capacity, label it unverified. The default planning
ceiling allows a main chat and up to seven subagents.

Identify the main model when known. If a mode such as `opusplan` changes
models between planning and execution, show both when relevant. If the
user wants a different lead, propose a separate lead or let the user
switch the main model with `/model` before approval.

Use aliases supported by the session. Give exact versions only when known.
Compare eligible models using the user's billing basis. On a subscription,
API token rates alone cannot establish the user's cost. Where only aliases
are visible, treat a lightweight choice as estimated. Check whether the
same model can handle more than one role before proposing an upgrade.

| Assignment | Example alias |
| --- | --- |
| Bounded edits, extraction, formatting, simple checks | `haiku` |
| Independent implementation, integrations, debugging, visual QA | `sonnet` |
| Complex decisions that require deeper reasoning | `opus` |

These are examples. Use the cheapest capable alias even for reviews or
synthesis when the requirements are straightforward.

## After approval

Make independent Agent calls together in one response. For a model
override, use the approved alias in the Agent tool's `model` parameter
when supported. Prefer a general-purpose subagent for edits. Use an
inspection role only for work its permissions support. Avoid including
write instructions in a read-only brief.

Keep dispatch in the main conversation. If the requested alias or tool
is blocked, pause that assignment and return to the approval step.
Distinguish the requested alias from any confirmed runtime model when
reporting results.
