# Grok Build Terminal UI

## Before proposing

Keep the main terminal session as lead. Check whether the task tool and
the requested subagent types are enabled. Use the session's available
agent definitions. Project or user definitions in `.grok/agents/` can
override the built-in roles.

| Built-in type | Suitable assignments | Limits |
| --- | --- | --- |
| `explore` | Locate sources, search notes and trace symbols | Read, list and search only |
| `plan` | Draft a research or implementation plan after approval | No shell commands or edits |
| `general-purpose` | Analyze data, draft content or implement changes | Subject to session permissions |

When exposed, check `[subagents.toggle]` for disabled types and
`[subagents.models]` for model routing by type. Use only relevant settings.
Label an unknown mapping as “host-selected, unverified” in the model
column. A persona describes behavior and does not establish a model ID.
If two workers share one type, verify that different requested models
can actually be selected before promising them.

Compare the cost of the enabled types that can complete the work, using
their actual model mappings and the user's plan when available. A restricted
type such as `explore` may run on the same model as a full worker. Do not
infer a discount from its permissions. If the only capable type has fixed
routing and no visible rates, report its route and mark cost unknown.

## After approval

Use the native task tool to launch the approved child sessions. Group
independent calls when supported. Assign disjoint write scopes and return
summaries to the lead. Check the actual files and results before reporting
completion. If the tool is disabled or cannot honor the approved routing,
offer a revised proposal. Leave model settings and permissions unchanged.

[Skill discovery](https://docs.grok.com/build/features/skills-plugins-marketplaces) ·
[Subagents](https://docs.grok.com/build/features/subagents) ·
[Model routing](https://docs.grok.com/build/settings/reference)
