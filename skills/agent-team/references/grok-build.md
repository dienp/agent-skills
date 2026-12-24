# Grok Build Terminal UI

## Before proposing

Check the native task tool and enabled types. If visible, inspect
`[subagents]` for availability, `[subagents.toggle]` for disabled types
and `[subagents.models]` for per-type routing. Project or user definitions
in `.grok/agents/` or `~/.grok/agents/` can override built-ins.

| Built-in | Scope |
| --- | --- |
| `explore` | Read, list and search only |
| `plan` | Draft a plan without shell commands or edits |
| `general-purpose` | Full tools subject to session permissions |

A persona changes behavior. It cannot establish a model or price.
Restricted types may cost the same as full workers. Check whether two
workers of one type can actually use different models. Label hidden
routing “host-selected, cost unknown”.

## After approval

Use the task tool for approved child sessions. Group independent calls
when supported. Leave model settings and permissions unchanged. If the
tool cannot honor the approved routing, return to the proposal. In Fleet,
first check for another approved route with the required tools. Reserve
shell checks for a permitted worker that can actually run them.

[Subagents](https://docs.grok.com/build/features/subagents) ·
[Model routing](https://docs.grok.com/build/settings/reference)
