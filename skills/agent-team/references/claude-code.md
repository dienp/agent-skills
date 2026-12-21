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

| Assignment | Example alias |
| --- | --- |
| Architecture, ambiguous decisions, synthesis | `opus` |
| Independent implementation, integrations, debugging, visual QA | `sonnet` |
| Bounded edits, extraction, formatting, simple checks | `haiku` |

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
