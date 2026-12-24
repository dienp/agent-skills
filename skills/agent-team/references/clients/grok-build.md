# Grok Build Terminal UI

Check the native task tool and the enabled child types. Built-in roles
can differ from similarly named workers in the Agents Window.

| Built-in | Available work |
| --- | --- |
| `explore` | Inspect files and search without running shell commands or editing |
| `plan` | Draft a plan without running shell commands or editing |
| `general-purpose` | Use tools, including edits and shell checks, as session permissions allow |

Project and user definitions under `.grok/agents/` and `~/.grok/agents/`
can change the available roles. When visible, the subagent settings show
which types and model assignments are enabled. A persona alone establishes
neither the runtime model nor its cost.

If verification needs a shell, assign it to a permitted worker or perform
it directly where authorized. Leave client permissions and settings intact.

[Terminal UI subagents](https://docs.grok.com/build/features/subagents) ·
[Model routing](https://docs.grok.com/build/settings/reference)
