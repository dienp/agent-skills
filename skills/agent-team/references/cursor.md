# Cursor and Grok Build Agents Window

## Before proposing

Check whether the current mode allows the Task tool. Inspect enabled
subagents and their effective models. Project definitions in
`.cursor/agents/` can override user definitions in `~/.cursor/agents/`.
Custom agents can specify `inherit` or a model ID. Plan or admin rules
can override that choice. Quote the available route when the actual
model is hidden.

Explore can use a faster model for searches. Verify pricing separately.
For Browser, confirm the worker has browser tools in its environment.
Cloud workers may lack local integrations. Check write access for edits.

## After approval

Send independent Task calls in one message. Supply the relevant context
because new workers start without the chat history. Track background
tasks to a final result and keep worker IDs for follow-ups. For isolated
checkouts, review and integrate each change before running combined checks.
In Fleet, have one integration owner combine ready changes and send the
reviewer the integrated revision. Recheck tool access when switching
between cloud and local workers.

[Cursor subagents](https://cursor.com/docs/context/subagents) ·
[Agents Window subagents](https://docs.grok.com/build/agents-window/subagents)
