# Cursor and Grok Build Agents Window

## Before proposing

Use the active Agent chat as lead. Check the session's Task tool, enabled
subagent types and available models. Keep the proposal in the main chat.
Do not use Explore or another automatic delegation shortcut to prepare it.
If the session only allows discussion, propose the team and explain what
execution would require.

Compare eligible worker configurations using available plan rates or
usage multipliers. Check the actual routing behind each role. A fast
Explore worker, automatic selection or `inherit` alone does not establish
the price. If the host hides model selection, show the configured route
and mark cost unknown. Avoid extra workers solely to obtain a model switch.

| Assignment | Candidate | Selection check |
| --- | --- | --- |
| Find sources in project documents or trace code paths | Explore | Check whether it uses a fast model, inherits the lead or is disabled |
| Inspect a running UI | Browser | Confirm browser tools are available |
| Draft a report, analyze data or implement changes | A worker with the necessary tools | Check file formats, write access and tool permissions |

Custom agent definitions may come from `.cursor/agents/` or
`~/.cursor/agents/`. Use the definition's configured model ID or
`inherit` as appropriate. Identify automatic routing as such when the
underlying model is unknown. Keep read-only workers on inspection tasks.
Do not promise a model override the Task tool cannot apply.

## After approval

Use the native Task tool for the agreed roles. Issue independent calls
together in one message. Give each writer exclusive paths in the shared
checkout. When using isolated copies, have the lead review and integrate
each change before running checks that span assignments.

Track background tasks through completion. A worker starting successfully
does not establish that its deliverable is complete. If an approved role
is unavailable, return to the roster before replacing it.

[Skills and discovery](https://cursor.com/docs/context/skills) ·
[Subagent configuration](https://cursor.com/docs/context/subagents)
